from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, Set, Tuple

from backend.config import AppConfig
from backend.enrichment.code_detector import detect_and_verify_code
from backend.enrichment.llm_analyzer import build_rule_based_summary, enrich_papers_with_llm
from backend.enrichment.venue_detector import detect_venue_from_metadata, enrich_venue_from_openalex
from backend.models import Paper
from backend.scorer import compute_total_score, evaluate_domain_relevance
from backend.sources.arxiv_source import fetch_arxiv_by_ids, fetch_arxiv_papers
from backend.sources.hf_source import enrich_paper_from_hf_detail, fetch_hf_daily_papers
from backend.storage import get_pushed_paper_ids, save_daily_dataset

logger = logging.getLogger(__name__)


def _merge_papers(arxiv_papers: List[Paper], hf_papers: List[Paper]) -> List[Paper]:
    merged: Dict[str, Paper] = {}
    for p in arxiv_papers:
        merged[p.id] = p

    hf_only_ids: List[str] = []
    for hp in hf_papers:
        existing = merged.get(hp.id)
        if existing is None:
            merged[hp.id] = hp
            hf_only_ids.append(hp.id)
        else:
            if "huggingface" not in existing.sources:
                existing.sources.append("huggingface")
            existing.hf_upvotes = max(existing.hf_upvotes, hp.hf_upvotes)
            if not existing.hf_url:
                existing.hf_url = hp.hf_url
            if not existing.thumbnail_url and hp.thumbnail_url:
                existing.thumbnail_url = hp.thumbnail_url
            if not existing.project_url and hp.project_url:
                existing.project_url = hp.project_url
            if not existing.code_url and hp.code_url:
                existing.code_url = hp.code_url
                existing.code_urls = list(dict.fromkeys(existing.code_urls + hp.code_urls))
                existing.code_status = hp.code_status
                existing.code_note = hp.code_note
            if existing.github_stars is None and hp.github_stars is not None:
                existing.github_stars = hp.github_stars

    # Hydrate HF-only papers with arXiv metadata (comment / journal_ref / categories)
    # so we accurately detect top venues like SIGGRAPH / CVPR / ICCV / ECCV / TOG.
    if hf_only_ids:
        logger.info("Hydrating %d Hugging Face papers with arXiv metadata...", len(hf_only_ids))
        hydrated = fetch_arxiv_by_ids(hf_only_ids)
        for pid, ap in hydrated.items():
            target = merged.get(pid)
            if not target:
                continue
            if not target.comment and ap.comment:
                target.comment = ap.comment
            if not target.journal_ref and ap.journal_ref:
                target.journal_ref = ap.journal_ref
            if not target.categories and ap.categories:
                target.categories = ap.categories
            if not target.updated_date and ap.updated_date:
                target.updated_date = ap.updated_date
            if "arxiv" not in target.sources:
                target.sources.append("arxiv")

    return list(merged.values())


def _enrich_candidates(
    candidates: List[Paper],
    config: AppConfig,
    verify_github_top_n: int = 16,
    openalex_top_n: int = 14,
) -> None:
    venues_cfg = config.topics.get("venues") or {}

    # 1. Local metadata venue & code detection first (zero network latency)
    for p in candidates:
        detect_venue_from_metadata(p, venues_cfg)
        detect_and_verify_code(p, probe_project_pages=False, verify_github=False)

    # 2. Concurrent network enrichment for top domain candidates:
    #    - HF Paper detail API (finds community-linked githubRepo & upvotes)
    #    - Project page HTML scraping (extracts GitHub link when abstract only gave project URL)
    def _network_enrich(paper: Paper, idx: int) -> None:
        if not paper.code_url or paper.hf_upvotes == 0:
            enrich_paper_from_hf_detail(paper)
        if not paper.code_url and config.probe_project_pages and paper.project_url:
            detect_and_verify_code(paper, probe_project_pages=True, verify_github=False)
        if paper.code_url and idx < verify_github_top_n:
            detect_and_verify_code(
                paper,
                probe_project_pages=False,
                verify_github=True,
                github_token=config.github_token,
            )
        if paper.venue_tier == 0 and idx < openalex_top_n:
            enrich_venue_from_openalex(paper, venues_cfg, mailto=config.openalex_email)

    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = [pool.submit(_network_enrich, p, i) for i, p in enumerate(candidates[:40])]
        for fut in as_completed(futures):
            try:
                fut.result()
            except Exception as exc:
                logger.debug("Candidate enrichment worker warning: %s", exc)


def _filter_by_lookback(papers: List[Paper], lookback_days: int) -> List[Paper]:
    cutoff = (datetime.now(timezone.utc) - timedelta(days=lookback_days)).strftime("%Y-%m-%d")
    return [p for p in papers if max(p.published_date or "", p.updated_date or "") >= cutoff]


def run_fetch_pipeline(
    config: AppConfig,
    save: bool = True,
    date_str: Optional[str] = None,
) -> Dict[str, Any]:
    """Run full daily fetch -> enrich -> filter -> rank -> LLM digest -> persist pipeline."""
    sources_cfg = config.topics.get("sources") or {}
    arxiv_cfg = sources_cfg.get("arxiv") or {}
    hf_cfg = sources_cfg.get("huggingface") or {}
    filtering_cfg = config.topics.get("filtering") or {}

    min_domain_score = float(filtering_cfg.get("min_domain_score", 22.0))
    fallback_windows: List[int] = [int(d) for d in (filtering_cfg.get("fallback_lookback_days") or [14, 30, 60, 120])]
    max_window = max([config.fetch_lookback_days] + fallback_windows)

    # 1. Fetch raw candidates from enabled sources
    arxiv_papers: List[Paper] = []
    if arxiv_cfg.get("enabled", True):
        arxiv_papers = fetch_arxiv_papers(
            categories=list(arxiv_cfg.get("categories") or ["cs.CV", "cs.GR"]),
            queries=list(arxiv_cfg.get("queries") or ['"3D avatar" OR "animatable avatar"']),
            max_results_per_query=int(arxiv_cfg.get("max_results_per_query", 35)),
            lookback_days=max_window,
        )

    hf_papers: List[Paper] = []
    if hf_cfg.get("enabled", True):
        hf_papers = fetch_hf_daily_papers(
            recent_days=int(hf_cfg.get("recent_days", 5)),
            limit_per_day=int(hf_cfg.get("limit_per_day", 60)),
        )

    merged = _merge_papers(arxiv_papers, hf_papers)
    logger.info("Merged total unique raw papers: %d", len(merged))

    # 2. Score domain relevance (3D Animatable Avatar) and keep relevant candidates
    domain_candidates: List[Paper] = []
    for p in merged:
        score = evaluate_domain_relevance(p, config.topics)
        if score >= min_domain_score:
            domain_candidates.append(p)

    # Sort domain candidates by preliminary domain score + recency so network enrichment prioritizes best matches
    domain_candidates.sort(
        key=lambda p: (p.domain_score, max(p.published_date, p.updated_date)),
        reverse=True,
    )
    logger.info("Domain-relevant 3D Avatar candidates (>= %.1f): %d", min_domain_score, len(domain_candidates))

    # 3. Enrich with venue detection + strict open-source verification
    _enrich_candidates(domain_candidates, config)

    # 4. Apply open-source filter & progressive lookback window selection
    if config.require_open_source:
        eligible_all = [p for p in domain_candidates if p.has_open_source_code()]
    else:
        eligible_all = list(domain_candidates)

    logger.info(
        "Eligible papers after open-source filter (require_open_source=%s): %d",
        config.require_open_source,
        len(eligible_all),
    )

    # Try preferred lookback window first for fresh daily picks; keep remaining open-source
    # papers in the broader web pool so the user has plenty to browse when clicking "Explore More".
    windows_to_try = [config.fetch_lookback_days] + [w for w in fallback_windows if w > config.fetch_lookback_days]
    selected_window = windows_to_try[-1]
    primary_windowed: List[Paper] = eligible_all
    target_fresh_min = max(config.daily_push_limit, 4)

    for w in windows_to_try:
        subset = _filter_by_lookback(eligible_all, w)
        if len(subset) >= target_fresh_min:
            primary_windowed = subset
            selected_window = w
            break

    # 5. Compute composite scores across all eligible open-source candidates
    for p in eligible_all:
        compute_total_score(p, config.topics)

    primary_ids = {p.id for p in primary_windowed}
    primary_sorted = sorted(
        primary_windowed,
        key=lambda p: (p.total_score, p.venue_tier == 1, p.venue_tier == 2, p.published_date),
        reverse=True,
    )
    extended_sorted = sorted(
        [p for p in eligible_all if p.id not in primary_ids],
        key=lambda p: (p.total_score, p.venue_tier == 1, p.venue_tier == 2, p.published_date),
        reverse=True,
    )

    # Cap to web pool limit before LLM enrichment
    pool_papers = (primary_sorted + extended_sorted)[: config.daily_web_pool_limit]

    # 6. Prefer fresh (not-yet-pushed) papers for daily Top N picks
    pushed_ids: Set[str] = get_pushed_paper_ids(config)
    fresh_papers = [p for p in pool_papers if p.id not in pushed_ids]
    already_pushed_papers = [p for p in pool_papers if p.id in pushed_ids]
    ordered_pool = fresh_papers + already_pushed_papers

    # 7. Run LLM structured Chinese digest on Top N (graceful fallback if no API key)
    llm_count = enrich_papers_with_llm(ordered_pool, config)

    # Recompute composite score incorporating LLM relevance_score if LLM ran
    if llm_count > 0:
        for p in ordered_pool:
            compute_total_score(p, config.topics)
        fresh_papers.sort(key=lambda p: p.total_score, reverse=True)
        already_pushed_papers.sort(key=lambda p: p.total_score, reverse=True)
        ordered_pool = fresh_papers + already_pushed_papers

    daily_picks = ordered_pool[: config.daily_push_limit]
    more_papers = ordered_pool[config.daily_push_limit :]

    top_venue_count = sum(1 for p in ordered_pool if p.venue_tier > 0)
    stats: Dict[str, Any] = {
        "raw_arxiv_count": len(arxiv_papers),
        "raw_hf_count": len(hf_papers),
        "merged_raw_count": len(merged),
        "domain_matched_count": len(domain_candidates),
        "open_source_eligible_count": len(eligible_all),
        "selected_pool_count": len(ordered_pool),
        "daily_picks_count": len(daily_picks),
        "more_papers_count": len(more_papers),
        "top_venue_count": top_venue_count,
        "lookback_days_used": selected_window,
        "llm_enriched_count": llm_count,
    }

    if save:
        return save_daily_dataset(
            config=config,
            daily_picks=daily_picks,
            more_papers=more_papers,
            stats=stats,
            date_str=date_str,
        )

    return {
        "stats": stats,
        "daily_picks": [p.to_dict() for p in daily_picks],
        "more_papers": [p.to_dict() for p in more_papers],
    }


def fetch_more_papers_on_demand(
    config: AppConfig,
    keyword: str = "",
    venue_only: bool = False,
    lookback_days: int = 180,
    limit: int = 8,
    offset: int = 0,
    exclude_ids: Optional[List[str]] = None,
    use_llm: bool = False,
) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """On-demand fetcher invoked by local web server's /api/fetch-more endpoint."""
    sources_cfg = config.topics.get("sources") or {}
    arxiv_cfg = sources_cfg.get("arxiv") or {}
    categories = list(arxiv_cfg.get("categories") or ["cs.CV", "cs.GR"])

    clean_kw = keyword.strip()
    if clean_kw:
        queries = [
            f'("{clean_kw}") AND ("avatar" OR "human" OR "head" OR "SMPL" OR "FLAME" OR "3D")',
            f'"{clean_kw}"',
        ]
    else:
        queries = list(arxiv_cfg.get("queries") or ['"animatable avatar" OR "3D avatar"'])[:3]

    raw_papers = fetch_arxiv_papers(
        categories=categories,
        queries=queries,
        max_results_per_query=max(25, limit * 4),
        lookback_days=max(14, lookback_days),
        start=max(0, offset),
    )

    excluded = set(exclude_ids or [])
    candidates: List[Paper] = []
    for p in raw_papers:
        if p.id in excluded:
            continue
        score = evaluate_domain_relevance(p, config.topics)
        min_score = 12.0 if clean_kw else 20.0
        if score >= min_score:
            candidates.append(p)

    candidates.sort(key=lambda p: (p.domain_score, p.published_date), reverse=True)
    _enrich_candidates(candidates[:24], config, verify_github_top_n=10, openalex_top_n=8)

    filtered: List[Paper] = []
    for p in candidates:
        if config.require_open_source and not p.has_open_source_code():
            continue
        if venue_only and p.venue_tier == 0:
            continue
        compute_total_score(p, config.topics)
        filtered.append(p)

    filtered.sort(key=lambda p: (p.total_score, p.published_date), reverse=True)
    chosen = filtered[: max(1, min(limit, 20))]

    if use_llm and config.llm_enabled:
        enrich_papers_with_llm(chosen, config, max_count=min(4, len(chosen)))
        for p in chosen:
            compute_total_score(p, config.topics)
        chosen.sort(key=lambda p: p.total_score, reverse=True)
    else:
        for p in chosen:
            build_rule_based_summary(p)

    meta = {
        "mode": "local_python_engine",
        "raw_fetched": len(raw_papers),
        "matched_count": len(filtered),
        "returned_count": len(chosen),
        "keyword": clean_kw,
        "venue_only": venue_only,
        "lookback_days": lookback_days,
        "next_offset": offset + max(15, limit * 2),
    }
    return [p.to_dict() for p in chosen], meta
