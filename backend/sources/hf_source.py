from __future__ import annotations

import logging
import re
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional

import requests

from backend.http_client import get_http_session
from backend.models import Paper
from backend.sources.arxiv_source import normalize_arxiv_id

logger = logging.getLogger(__name__)

HF_DAILY_PAPERS_API = "https://huggingface.co/api/daily_papers"
HF_PAPER_DETAIL_API = "https://huggingface.co/api/papers"
USER_AGENT = "AvatarPulse/1.0 (+https://github.com/avatarpulse)"


def _clean_text(text: str | None) -> str:
    if not text:
        return ""
    return re.sub(r"\s+", " ", text).strip()


def _extract_authors(raw_authors: Any) -> List[str]:
    names: List[str] = []
    if not isinstance(raw_authors, list):
        return names
    for item in raw_authors:
        if isinstance(item, str) and item.strip():
            names.append(item.strip())
        elif isinstance(item, dict):
            name = (
                item.get("name")
                or (item.get("user") or {}).get("fullname")
                or (item.get("user") or {}).get("user")
                or ""
            )
            if isinstance(name, str) and name.strip():
                names.append(name.strip())
    return names


def _parse_hf_item(item: Dict[str, Any]) -> Optional[Paper]:
    paper_obj = item.get("paper") if isinstance(item.get("paper"), dict) else item
    if not isinstance(paper_obj, dict):
        return None

    raw_id = str(paper_obj.get("id") or "").strip()
    if not raw_id:
        return None
    arxiv_id = normalize_arxiv_id(raw_id)

    title = _clean_text(paper_obj.get("title") or item.get("title"))
    abstract = _clean_text(paper_obj.get("summary") or item.get("summary"))
    if not title or not abstract:
        return None

    authors = _extract_authors(paper_obj.get("authors"))
    pub_raw = str(paper_obj.get("publishedAt") or item.get("publishedAt") or "")
    published_date = pub_raw[:10] if len(pub_raw) >= 10 else datetime.now(timezone.utc).strftime("%Y-%m-%d")

    upvotes = int(paper_obj.get("upvotes") or 0)
    github_repo = str(paper_obj.get("githubRepo") or "").strip()
    github_stars = paper_obj.get("githubStars")
    if isinstance(github_stars, str) and github_stars.isdigit():
        github_stars = int(github_stars)
    elif not isinstance(github_stars, int):
        github_stars = None

    project_page = str(paper_obj.get("projectPage") or "").strip()
    thumbnail = str(item.get("thumbnail") or "").strip()

    code_urls: List[str] = [github_repo] if github_repo else []
    code_status = "verified_repo" if github_repo else "none"
    code_note = "来自 Hugging Face 关联开源仓库" if github_repo else ""

    return Paper(
        id=arxiv_id,
        title=title,
        authors=authors,
        published_date=published_date,
        updated_date=published_date,
        abstract=abstract,
        url=f"https://arxiv.org/abs/{arxiv_id}",
        pdf_url=f"https://arxiv.org/pdf/{arxiv_id}.pdf",
        sources=["huggingface"],
        code_url=github_repo,
        code_urls=code_urls,
        code_status=code_status,
        code_note=code_note,
        github_stars=github_stars,
        project_url=project_page,
        hf_url=f"https://huggingface.co/papers/{arxiv_id}",
        hf_upvotes=upvotes,
        thumbnail_url=thumbnail,
    )


def fetch_hf_daily_papers(recent_days: int = 5, limit_per_day: int = 60, timeout: int = 18) -> List[Paper]:
    """Fetch Hugging Face Daily Papers across recent days and deduplicate by arXiv ID."""
    dedup: Dict[str, Paper] = {}
    headers = {"User-Agent": USER_AGENT}

    urls: List[str] = [f"{HF_DAILY_PAPERS_API}?limit={limit_per_day}"]
    today = datetime.now(timezone.utc).date()
    for offset in range(1, max(1, recent_days)):
        date_str = (today - timedelta(days=offset)).strftime("%Y-%m-%d")
        urls.append(f"{HF_DAILY_PAPERS_API}?date={date_str}&limit={limit_per_day}")

    for url in urls:
        try:
            resp = get_http_session().get(url, headers=headers, timeout=timeout)
            if resp.status_code != 200:
                logger.warning("HF Daily Papers returned HTTP %s for %s", resp.status_code, url)
                continue
            payload = resp.json()
            if not isinstance(payload, list):
                continue
            for item in payload:
                paper = _parse_hf_item(item)
                if not paper:
                    continue
                existing = dedup.get(paper.id)
                if existing is None:
                    dedup[paper.id] = paper
                else:
                    existing.hf_upvotes = max(existing.hf_upvotes, paper.hf_upvotes)
                    if not existing.code_url and paper.code_url:
                        existing.code_url = paper.code_url
                        existing.code_urls = paper.code_urls
                        existing.code_status = paper.code_status
                        existing.code_note = paper.code_note
                    if existing.github_stars is None and paper.github_stars is not None:
                        existing.github_stars = paper.github_stars
                    if not existing.project_url and paper.project_url:
                        existing.project_url = paper.project_url
                    if not existing.thumbnail_url and paper.thumbnail_url:
                        existing.thumbnail_url = paper.thumbnail_url
        except requests.RequestException as exc:
            logger.warning("Failed to fetch HF Daily Papers from %s: %s", url, exc)
        except ValueError as exc:
            logger.warning("Invalid JSON from HF Daily Papers (%s): %s", url, exc)

    logger.info("Fetched %d unique papers from Hugging Face Daily Papers.", len(dedup))
    return list(dedup.values())


def enrich_paper_from_hf_detail(paper: Paper, timeout: int = 8) -> None:
    """Query Hugging Face paper detail endpoint to recover githubRepo / stars / upvotes."""
    if not re.match(r"^\d{4}\.\d{4,5}$", paper.id):
        return
    url = f"{HF_PAPER_DETAIL_API}/{paper.id}"
    try:
        resp = get_http_session().get(url, headers={"User-Agent": USER_AGENT}, timeout=timeout)
        if resp.status_code != 200:
            return
        data = resp.json()
        if not isinstance(data, dict):
            return
        upvotes = int(data.get("upvotes") or 0)
        if upvotes > paper.hf_upvotes:
            paper.hf_upvotes = upvotes
        if not paper.hf_url:
            paper.hf_url = f"https://huggingface.co/papers/{paper.id}"
        gh = str(data.get("githubRepo") or "").strip()
        if gh and not paper.code_url:
            paper.code_url = gh
            if gh not in paper.code_urls:
                paper.code_urls.append(gh)
            paper.code_status = "verified_repo"
            paper.code_note = "通过 Hugging Face Papers 关联仓库验证"
        stars = data.get("githubStars")
        if isinstance(stars, int) and (paper.github_stars is None or stars > paper.github_stars):
            paper.github_stars = stars
        proj = str(data.get("projectPage") or "").strip()
        if proj and not paper.project_url:
            paper.project_url = proj
        if "huggingface" not in paper.sources and (upvotes > 0 or gh):
            paper.sources.append("huggingface")
    except Exception:
        return
