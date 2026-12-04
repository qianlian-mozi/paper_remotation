from __future__ import annotations

import logging
import re
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional
from urllib.parse import quote_plus

import requests

from backend.http_client import get_http_session
from backend.models import Paper

logger = logging.getLogger(__name__)

ARXIV_API_URL = "https://export.arxiv.org/api/query"
ATOM_NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}
USER_AGENT = "AvatarPulse/1.0 (+https://github.com/avatarpulse; 3D-Avatar-Research-Digest)"


def normalize_arxiv_id(raw_id: str) -> str:
    """Extract canonical arXiv identifier without version suffix (e.g. 2611.12345)."""
    text = raw_id.strip()
    if "/abs/" in text:
        text = text.split("/abs/", 1)[1]
    elif "/pdf/" in text:
        text = text.split("/pdf/", 1)[1]
    text = text.replace(".pdf", "").strip("/")
    text = re.sub(r"v\d+$", "", text)
    return text


def _clean_whitespace(text: str | None) -> str:
    if not text:
        return ""
    return re.sub(r"\s+", " ", text).strip()


def _build_query_string(categories: List[str], expr: str) -> str:
    expr = expr.strip()
    if categories:
        cat_clause = " OR ".join(f"cat:{c}" for c in categories)
        if expr:
            return f"({cat_clause}) AND ({expr})"
        return f"({cat_clause})"
    return expr


def _parse_atom_feed(xml_text: str) -> List[Paper]:
    papers: List[Paper] = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        logger.warning("Failed to parse arXiv XML response: %s", exc)
        return papers

    for entry in root.findall("atom:entry", ATOM_NS):
        raw_id = entry.findtext("atom:id", default="", namespaces=ATOM_NS)
        arxiv_id = normalize_arxiv_id(raw_id)
        if not arxiv_id:
            continue

        title = _clean_whitespace(entry.findtext("atom:title", default="", namespaces=ATOM_NS))
        abstract = _clean_whitespace(entry.findtext("atom:summary", default="", namespaces=ATOM_NS))
        if not title or not abstract:
            continue

        authors = [
            _clean_whitespace(a.findtext("atom:name", default="", namespaces=ATOM_NS))
            for a in entry.findall("atom:author", ATOM_NS)
        ]
        authors = [a for a in authors if a]

        published_raw = entry.findtext("atom:published", default="", namespaces=ATOM_NS)
        updated_raw = entry.findtext("atom:updated", default="", namespaces=ATOM_NS)
        published_date = published_raw[:10] if len(published_raw) >= 10 else ""
        updated_date = updated_raw[:10] if len(updated_raw) >= 10 else published_date

        categories: List[str] = []
        for cat in entry.findall("atom:category", ATOM_NS):
            term = (cat.attrib.get("term") or "").strip()
            if term and term not in categories:
                categories.append(term)

        comment = _clean_whitespace(entry.findtext("arxiv:comment", default="", namespaces=ATOM_NS))
        journal_ref = _clean_whitespace(entry.findtext("arxiv:journal_ref", default="", namespaces=ATOM_NS))

        abs_url = f"https://arxiv.org/abs/{arxiv_id}"
        pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"

        papers.append(
            Paper(
                id=arxiv_id,
                title=title,
                authors=authors,
                published_date=published_date,
                updated_date=updated_date,
                abstract=abstract,
                url=abs_url,
                pdf_url=pdf_url,
                sources=["arxiv"],
                categories=categories,
                comment=comment,
                journal_ref=journal_ref,
            )
        )
    return papers


def _request_arxiv(
    search_query: str,
    max_results: int = 30,
    start: int = 0,
    sort_by: str = "submittedDate",
    timeout: int = 25,
) -> List[Paper]:
    params = (
        f"search_query={quote_plus(search_query)}"
        f"&start={start}"
        f"&max_results={max_results}"
        f"&sortBy={sort_by}"
        f"&sortOrder=descending"
    )
    url = f"{ARXIV_API_URL}?{params}"
    headers = {"User-Agent": USER_AGENT}

    last_error: Optional[Exception] = None
    for attempt in range(3):
        try:
            resp = get_http_session().get(url, headers=headers, timeout=timeout)
            if resp.status_code == 200:
                return _parse_atom_feed(resp.text)
            if resp.status_code in {429, 500, 502, 503, 504}:
                wait_sec = 2.0 * (attempt + 1)
                logger.warning("arXiv returned HTTP %s, retrying in %.1fs...", resp.status_code, wait_sec)
                time.sleep(wait_sec)
                continue
            logger.warning("arXiv request failed with HTTP %s for query: %s", resp.status_code, search_query)
            return []
        except requests.RequestException as exc:
            last_error = exc
            time.sleep(1.5 * (attempt + 1))

    if last_error:
        logger.warning("arXiv request failed after retries: %s", last_error)
    return []


def fetch_arxiv_papers(
    categories: List[str],
    queries: List[str],
    max_results_per_query: int = 35,
    lookback_days: Optional[int] = None,
    start: int = 0,
) -> List[Paper]:
    """Fetch papers across multiple arXiv search queries and deduplicate by normalized ID."""
    dedup: Dict[str, Paper] = {}
    cutoff_date: Optional[str] = None
    if lookback_days and lookback_days > 0:
        cutoff = datetime.now(timezone.utc) - timedelta(days=lookback_days)
        cutoff_date = cutoff.strftime("%Y-%m-%d")

    for idx, expr in enumerate(queries):
        full_query = _build_query_string(categories, expr)
        logger.info("Querying arXiv [%d/%d]: %s", idx + 1, len(queries), expr)
        batch = _request_arxiv(full_query, max_results=max_results_per_query, start=start)
        for paper in batch:
            effective_date = max(paper.published_date, paper.updated_date)
            if cutoff_date and effective_date and effective_date < cutoff_date:
                continue
            if paper.id not in dedup:
                dedup[paper.id] = paper
        if idx < len(queries) - 1:
            time.sleep(0.8)

    logger.info("Fetched %d unique papers from arXiv.", len(dedup))
    return list(dedup.values())


def fetch_arxiv_by_ids(arxiv_ids: List[str], timeout: int = 25) -> Dict[str, Paper]:
    """Fetch detailed arXiv metadata (comment, journal_ref, categories) for a batch of IDs."""
    cleaned_ids = [normalize_arxiv_id(pid) for pid in arxiv_ids if pid]
    cleaned_ids = list(dict.fromkeys(cleaned_ids))
    if not cleaned_ids:
        return {}

    result: Dict[str, Paper] = {}
    batch_size = 25
    headers = {"User-Agent": USER_AGENT}
    for i in range(0, len(cleaned_ids), batch_size):
        chunk = cleaned_ids[i : i + batch_size]
        id_list = ",".join(chunk)
        url = f"{ARXIV_API_URL}?id_list={id_list}&max_results={len(chunk)}"
        try:
            resp = get_http_session().get(url, headers=headers, timeout=timeout)
            if resp.status_code == 200:
                for p in _parse_atom_feed(resp.text):
                    result[p.id] = p
        except requests.RequestException as exc:
            logger.warning("Failed to hydrate arXiv IDs batch: %s", exc)
        if i + batch_size < len(cleaned_ids):
            time.sleep(0.6)
    return result
