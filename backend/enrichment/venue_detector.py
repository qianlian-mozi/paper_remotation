from __future__ import annotations

import logging
import re
from typing import Any, Dict, List, Tuple

import requests

from backend.http_client import get_http_session
from backend.models import Paper

logger = logging.getLogger(__name__)

OPENALEX_API = "https://api.openalex.org/works"
ACCEPTANCE_CUE_RE = re.compile(
    r"(accepted\s+(to|by|at|for|in)|to\s+appear\s+in|published\s+(in|at)|presented\s+at|proceedings\s+of|in\s+cvpr|in\s+iccv|in\s+eccv|in\s+siggraph|in\s+neurips|in\s+iclr|in\s+icml|acm\s+transactions\s+on\s+graphics|ieee\s+transactions)",
    re.IGNORECASE,
)
YEAR_RE = re.compile(r"\b(202\d)\b")


def _match_venue_in_text(
    text: str,
    tier1_cfg: List[Dict[str, Any]],
    tier2_cfg: List[Dict[str, Any]],
) -> Tuple[str, int]:
    if not text:
        return "", 0

    for tier_level, entries in ((1, tier1_cfg), (2, tier2_cfg)):
        for entry in entries:
            name = str(entry.get("name") or "").strip()
            patterns = entry.get("patterns") or []
            for pat in patterns:
                match = re.search(pat, text, re.IGNORECASE)
                if match:
                    # Try to find a nearby year around the match
                    window_start = max(0, match.start() - 12)
                    window_end = min(len(text), match.end() + 18)
                    year_match = YEAR_RE.search(text[window_start:window_end])
                    label = f"{name} {year_match.group(1)}" if year_match else name
                    return label, tier_level
    return "", 0


def detect_venue_from_metadata(paper: Paper, venues_cfg: Dict[str, Any]) -> None:
    """Detect top conference/journal venue from arXiv comment, journal_ref, and acceptance lines."""
    tier1_cfg = venues_cfg.get("tier1") or []
    tier2_cfg = venues_cfg.get("tier2") or []

    # 1. Highest confidence: journal_ref and comment
    for field_text in (paper.journal_ref, paper.comment):
        venue, tier = _match_venue_in_text(field_text, tier1_cfg, tier2_cfg)
        if venue:
            paper.venue = venue
            paper.venue_tier = tier
            return

    # 2. Check abstract ONLY around explicit acceptance cues (avoid citing past CVPR baselines)
    if paper.abstract and ACCEPTANCE_CUE_RE.search(paper.abstract):
        for sentence in re.split(r"(?<=[.!?])\s+", paper.abstract):
            if ACCEPTANCE_CUE_RE.search(sentence):
                venue, tier = _match_venue_in_text(sentence, tier1_cfg, tier2_cfg)
                if venue:
                    paper.venue = venue
                    paper.venue_tier = tier
                    return


def enrich_venue_from_openalex(
    paper: Paper,
    venues_cfg: Dict[str, Any],
    mailto: str = "",
    timeout: int = 6,
) -> None:
    """Optional OpenAlex lookup for papers whose arXiv metadata did not list their venue."""
    if paper.venue_tier > 0:
        return
    if not re.match(r"^\d{4}\.\d{4,5}$", paper.id):
        return

    tier1_cfg = venues_cfg.get("tier1") or []
    tier2_cfg = venues_cfg.get("tier2") or []
    doi_url = f"https://doi.org/10.48550/arXiv.{paper.id}"
    params: Dict[str, str] = {}
    if mailto:
        params["mailto"] = mailto

    try:
        resp = get_http_session().get(
            f"{OPENALEX_API}/{doi_url}",
            params=params,
            headers={"User-Agent": "AvatarPulse/1.0"},
            timeout=timeout,
        )
        if resp.status_code != 200:
            return
        data = resp.json()
        locations = [data.get("primary_location")] + list(data.get("locations") or [])
        for loc in locations:
            if not isinstance(loc, dict):
                continue
            src = loc.get("source")
            if not isinstance(src, dict):
                continue
            display_name = str(src.get("display_name") or "").strip()
            if not display_name:
                continue
            venue, tier = _match_venue_in_text(display_name, tier1_cfg, tier2_cfg)
            if venue:
                pub_year = data.get("publication_year")
                if pub_year and str(pub_year) not in venue:
                    venue = f"{venue} {pub_year}"
                paper.venue = venue
                paper.venue_tier = tier
                return
    except Exception:
        return
