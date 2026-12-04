from __future__ import annotations

import json
import logging
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Set

from backend.config import AppConfig
from backend.models import Paper

logger = logging.getLogger(__name__)


def get_local_now(tz_name: str = "Asia/Shanghai") -> datetime:
    """Return timezone-aware datetime compatible with Python 3.9+ on Windows."""
    try:
        from zoneinfo import ZoneInfo  # Python 3.9+

        return datetime.now(ZoneInfo(tz_name))
    except Exception:
        # Windows without tzdata package: fallback for Asia/Shanghai (+08:00) or UTC
        if tz_name in {"Asia/Shanghai", "Asia/Chongqing", "Asia/Hong_Kong", "CST"}:
            return datetime.now(timezone(timedelta(hours=8)))
        return datetime.now(timezone.utc)


def _write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)


def _read_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as exc:
        logger.warning("Failed to read JSON file %s: %s", path, exc)
        return default


def load_push_history(config: AppConfig) -> Dict[str, Any]:
    path = config.data_dir / "push_history.json"
    data = _read_json(
        path,
        {
            "pushed_paper_ids": [],
            "records": [],
        },
    )
    if not isinstance(data, dict):
        data = {"pushed_paper_ids": [], "records": []}
    data.setdefault("pushed_paper_ids", [])
    data.setdefault("records", [])
    return data


def save_push_history(config: AppConfig, history: Dict[str, Any]) -> None:
    path = config.data_dir / "push_history.json"
    _write_json(path, history)


def get_pushed_paper_ids(config: AppConfig, channel: str | None = None) -> Set[str]:
    history = load_push_history(config)
    if channel is None:
        return set(str(pid) for pid in history.get("pushed_paper_ids", []))

    ids: Set[str] = set()
    for rec in history.get("records", []):
        if rec.get("channel") == channel and rec.get("status") == "success":
            for pid in rec.get("paper_ids") or []:
                ids.add(str(pid))
    return ids


def has_channel_pushed_on_date(config: AppConfig, date_str: str, channel: str) -> bool:
    history = load_push_history(config)
    for rec in history.get("records", []):
        if rec.get("date") == date_str and rec.get("channel") == channel and rec.get("status") == "success":
            return True
    return False


def record_push_event(
    config: AppConfig,
    date_str: str,
    channel: str,
    paper_ids: List[str],
    status: str,
    detail: str = "",
) -> None:
    history = load_push_history(config)
    now_iso = get_local_now(config.timezone).isoformat(timespec="seconds")
    history["records"].append(
        {
            "timestamp": now_iso,
            "date": date_str,
            "channel": channel,
            "paper_ids": paper_ids,
            "status": status,
            "detail": detail,
        }
    )
    # Keep last 200 delivery records
    history["records"] = history["records"][-200:]

    if status == "success":
        existing = list(dict.fromkeys(str(x) for x in history.get("pushed_paper_ids", [])))
        for pid in paper_ids:
            if pid not in existing:
                existing.append(pid)
        history["pushed_paper_ids"] = existing[-500:]

    save_push_history(config, history)


def load_latest_dataset(config: AppConfig) -> Dict[str, Any]:
    return _read_json(config.data_dir / "latest.json", {})


def _render_daily_brief_markdown(dataset: Dict[str, Any]) -> str:
    """Render concise Markdown brief optimized for ChatGPT Dot & quick reading."""
    date_str = str(dataset.get("date") or "")
    site_url = str((dataset.get("site") or {}).get("site_url") or "")
    stats = dataset.get("stats") or {}
    picks = dataset.get("daily_picks") or []
    more = dataset.get("more_papers") or []

    lines: List[str] = [
        f"# AvatarPulse · 3D 数字人每日开源顶会论文简报（{date_str}）",
        "",
        f"- 领域：3D Animatable Avatar / 虚拟数字人",
        f"- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）",
        f"- 当日扫描：{stats.get('merged_raw_count', 0)} 篇 → 领域命中 {stats.get('domain_matched_count', 0)} 篇 → 开源合规 {stats.get('open_source_eligible_count', 0)} 篇（顶会/顶刊 {stats.get('top_venue_count', 0)} 篇）",
    ]
    if site_url and "<your-github-username>" not in site_url:
        lines.append(f"- 交互式展示页（支持闲暇探索更多论文）：{site_url}")
    lines.append("")
    lines.append(f"## 今日精选 Top {len(picks)}")
    lines.append("")

    for idx, p in enumerate(picks, start=1):
        title_zh = p.get("title_zh") or ""
        title_en = p.get("title") or ""
        venue = p.get("venue") or "arXiv 预印本"
        stars = p.get("github_stars")
        stars_str = f" (★ {stars})" if stars is not None else ""
        authors = ", ".join((p.get("authors") or [])[:6])
        if len(p.get("authors") or []) > 6:
            authors += " et al."

        lines.append(f"### {idx}. {title_zh or title_en}")
        if title_zh:
            lines.append(f"> 原标题：{title_en}")
        lines.append(
            f"- **发表/状态**：{venue} | **发布日期**：{p.get('published_date', '')} | **综合分**：{p.get('total_score', 0)}"
        )
        lines.append(f"- **作者**：{authors}")
        lines.append(f"- **开源代码**：{p.get('code_url', '无')}{stars_str}（{p.get('code_note', '')}）")
        lines.append(f"- **论文链接**：{p.get('url', '')}" + (f" | **项目主页**：{p.get('project_url')}" if p.get("project_url") else ""))
        lines.append(f"- **核心摘要**：{p.get('summary_zh') or (p.get('abstract') or '')[:300]}")
        for hl in (p.get("highlights_zh") or [])[:3]:
            lines.append(f"  - {hl}")
        if p.get("llm_reason"):
            lines.append(f"- **推荐理由**：{p.get('llm_reason')}")
        lines.append("")

    if more:
        lines.append(f"## 今日开源候补精选池（共 {len(more)} 篇，前 8 篇速览）")
        lines.append("")
        for idx, p in enumerate(more[:8], start=1):
            venue = p.get("venue") or "arXiv"
            stars = p.get("github_stars")
            stars_str = f" ★{stars}" if stars is not None else ""
            t = p.get("title_zh") or p.get("title") or ""
            lines.append(
                f"{idx}. **[{venue}]** {t} — [代码]({p.get('code_url', '')}){stars_str} | [原文]({p.get('url', '')})"
            )
        lines.append("")

    return "\n".join(lines)


def save_daily_dataset(
    config: AppConfig,
    daily_picks: List[Paper],
    more_papers: List[Paper],
    stats: Dict[str, Any],
    date_str: str | None = None,
) -> Dict[str, Any]:
    """Save latest.json, archive/YYYY-MM-DD.json, archive_index.json and sync to web/public/data."""
    now_local = get_local_now(config.timezone)
    target_date = date_str or now_local.strftime("%Y-%m-%d")
    site_cfg = config.topics.get("site") or {}

    dataset: Dict[str, Any] = {
        "date": target_date,
        "generated_at": now_local.isoformat(timespec="seconds"),
        "timezone": config.timezone,
        "site": {
            "title": site_cfg.get("title", "AvatarPulse · 3D 数字人每日开源顶会论文"),
            "subtitle": site_cfg.get("subtitle", "专注 3D Animatable Avatar / 虚拟数字人 · 顶会顶刊优先 · 严选开源代码"),
            "domain_label": site_cfg.get("domain_label", "3D Animatable Avatar & Digital Human"),
            "site_url": config.site_url,
        },
        "config": {
            "daily_push_limit": config.daily_push_limit,
            "require_open_source": config.require_open_source,
            "llm_enabled": config.llm_enabled,
        },
        "stats": stats,
        "daily_picks": [p.to_dict() for p in daily_picks],
        "more_papers": [p.to_dict() for p in more_papers],
    }

    latest_path = config.data_dir / "latest.json"
    archive_path = config.data_dir / "archive" / f"{target_date}.json"
    brief_path = config.data_dir / "daily_brief.md"
    _write_json(latest_path, dataset)
    _write_json(archive_path, dataset)
    brief_path.parent.mkdir(parents=True, exist_ok=True)
    brief_path.write_text(_render_daily_brief_markdown(dataset), encoding="utf-8")

    # Update archive_index.json
    index_path = config.data_dir / "archive_index.json"
    existing_index: List[Dict[str, Any]] = _read_json(index_path, [])
    if not isinstance(existing_index, list):
        existing_index = []

    top_venues = list(dict.fromkeys(p.venue for p in daily_picks if p.venue))[:3]
    entry = {
        "date": target_date,
        "generated_at": dataset["generated_at"],
        "picks_count": len(daily_picks),
        "pool_count": len(daily_picks) + len(more_papers),
        "top_venues": top_venues,
        "top_titles": [p.title_zh or p.title for p in daily_picks[:2]],
        "file": f"archive/{target_date}.json",
    }

    existing_index = [item for item in existing_index if item.get("date") != target_date]
    existing_index.append(entry)
    existing_index.sort(key=lambda item: str(item.get("date", "")), reverse=True)
    _write_json(index_path, existing_index[:90])

    sync_data_to_web(config)
    logger.info(
        "Saved daily dataset (%s): %d daily picks + %d more papers.",
        target_date,
        len(daily_picks),
        len(more_papers),
    )
    return dataset


def sync_data_to_web(config: AppConfig) -> None:
    """Copy public paper datasets (excluding push_history) into web/public/data/."""
    dst_root = config.web_public_data_dir
    dst_root.mkdir(parents=True, exist_ok=True)

    for filename in ("latest.json", "archive_index.json", "daily_brief.md"):
        src = config.data_dir / filename
        if src.exists():
            shutil.copy2(src, dst_root / filename)

    src_archive = config.data_dir / "archive"
    dst_archive = dst_root / "archive"
    if src_archive.exists():
        dst_archive.mkdir(parents=True, exist_ok=True)
        for item in src_archive.glob("*.json"):
            shutil.copy2(item, dst_archive / item.name)
