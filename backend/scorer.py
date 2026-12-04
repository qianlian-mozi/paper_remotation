from __future__ import annotations

import math
import re
from datetime import datetime, timezone
from typing import Any, Dict, List

from backend.models import Paper


def _contains_term(text_lower: str, term: str) -> bool:
    term_l = term.lower().strip()
    if not term_l:
        return False
    if " " in term_l or "-" in term_l:
        return term_l in text_lower
    return bool(re.search(rf"\b{re.escape(term_l)}\b", text_lower))


def evaluate_domain_relevance(paper: Paper, topics_cfg: Dict[str, Any]) -> float:
    """Compute domain relevance for 3D Animatable Avatar and assign subtopics."""
    kw_cfg = topics_cfg.get("domain_keywords") or {}
    subtopics_cfg = topics_cfg.get("subtopics") or {}

    title_l = paper.title.lower()
    abstract_l = paper.abstract.lower()
    full_l = f"{title_l} {abstract_l}"

    matched: List[str] = []
    score = 0.0
    core_or_strong_hits = 0

    for group_key in ("core_phrases", "strong_terms", "support_terms"):
        group = kw_cfg.get(group_key) or {}
        weight = float(group.get("weight", 5.0))
        terms = group.get("terms") or []
        group_hits = 0
        for term in terms:
            in_title = _contains_term(title_l, term)
            in_abs = _contains_term(abstract_l, term) if not in_title else True
            if in_title or in_abs:
                matched.append(term)
                group_hits += 1
                if group_key in {"core_phrases", "strong_terms"}:
                    core_or_strong_hits += 1
                # Diminishing return after 3 hits per tier; title match gets 1.5x
                multiplier = 1.5 if in_title else 1.0
                decay = 1.0 if group_hits <= 3 else 0.35
                score += weight * multiplier * decay

    # Guardrail: papers that ONLY hit generic support terms (e.g. "diffusion" + "mesh")
    # without any core/strong 3D Avatar signal should not pass as 3D Avatar papers.
    if core_or_strong_hits == 0:
        score = min(score, 10.0)

    # Small boost for graphics/vision categories
    if any(cat in {"cs.GR", "cs.CV"} for cat in paper.categories):
        score += 4.0

    # Assign subtopic badges
    subtopics: List[str] = []
    for label, terms in subtopics_cfg.items():
        if any(_contains_term(full_l, t) for t in (terms or [])):
            subtopics.append(label)
    if not subtopics and core_or_strong_hits > 0:
        subtopics.append("3D 数字人综合")

    paper.matched_keywords = list(dict.fromkeys(matched))[:12]
    paper.subtopics = subtopics
    paper.domain_score = round(min(score, 52.0), 2)
    return paper.domain_score


def compute_total_score(paper: Paper, topics_cfg: Dict[str, Any]) -> float:
    """Compute transparent composite score prioritizing Top Venues + Open-Source Code + 3D Avatar."""
    venues_cfg = topics_cfg.get("venues") or {}
    tier1_pts = float(venues_cfg.get("tier1_score", 36.0))
    tier2_pts = float(venues_cfg.get("tier2_score", 24.0))

    # 1. Venue score (Top conferences & journals strongly prioritized)
    if paper.venue_tier == 1:
        paper.venue_score = tier1_pts
    elif paper.venue_tier == 2:
        paper.venue_score = tier2_pts
    else:
        paper.venue_score = 0.0

    # 2. Open-source code score (verified / partial / HF repo)
    code_pts = 0.0
    if paper.code_status == "verified_repo":
        code_pts = 16.0
    elif paper.code_status == "partial_repo":
        code_pts = 13.0
    elif paper.code_status == "hf_repo":
        code_pts = 12.0
    elif paper.code_status == "coming_soon":
        code_pts = 1.0
    if paper.project_url and code_pts >= 12.0:
        code_pts += 2.0
    paper.code_score = round(code_pts, 2)

    # 3. Popularity & multi-source consensus score
    pop_pts = 0.0
    if paper.hf_upvotes > 0:
        pop_pts += min(8.0, math.log1p(paper.hf_upvotes) * 2.2)
    if paper.github_stars is not None and paper.github_stars > 0:
        pop_pts += min(8.0, math.log1p(paper.github_stars) * 1.5)
    if "arxiv" in paper.sources and "huggingface" in paper.sources:
        pop_pts += 3.0
    paper.popularity_score = round(min(pop_pts, 16.0), 2)

    # 4. Recency score (smooth decay over 90 days)
    recency_pts = 2.0
    date_str = max(paper.published_date or "", paper.updated_date or "")
    if len(date_str) >= 10:
        try:
            dt = datetime.strptime(date_str[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
            age_days = max(0, (datetime.now(timezone.utc) - dt).days)
            recency_pts = max(0.0, 12.0 * math.exp(-age_days / 30.0))
        except ValueError:
            recency_pts = 2.0
    paper.recency_score = round(recency_pts, 2)

    # 5. Optional LLM quality boost (up to +25)
    llm_pts = (paper.llm_score * 2.5) if paper.llm_score is not None else 0.0

    paper.total_score = round(
        paper.domain_score
        + paper.venue_score
        + paper.code_score
        + paper.popularity_score
        + paper.recency_score
        + llm_pts,
        2,
    )
    return paper.total_score
