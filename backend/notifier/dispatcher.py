from __future__ import annotations

import logging
from typing import Any, Dict, List

from backend.config import AppConfig
from backend.models import Paper
from backend.notifier.email_notifier import send_email_notification
from backend.notifier.feishu_notifier import send_feishu_notification
from backend.storage import (
    get_local_now,
    get_pushed_paper_ids,
    has_channel_pushed_on_date,
    load_latest_dataset,
    record_push_event,
)

logger = logging.getLogger(__name__)


def dispatch_notifications(
    config: AppConfig,
    dataset: Dict[str, Any] | None = None,
    channels: str = "all",
    force: bool = False,
    dry_run: bool = False,
) -> Dict[str, Dict[str, Any]]:
    """
    Dispatch notifications with per-channel idempotency and fault isolation.
    channels: 'all' | 'email' | 'feishu'
    """
    data = dataset or load_latest_dataset(config)
    if not data:
        logger.error("未找到 data/latest.json，请先执行抓取命令 (fetch) 生成当日论文数据。")
        return {"error": {"status": "failed", "detail": "missing latest.json"}}

    date_str = str(data.get("date") or get_local_now(config.timezone).strftime("%Y-%m-%d"))
    raw_picks = list(data.get("daily_picks") or [])
    raw_more = list(data.get("more_papers") or [])
    all_candidates = [Paper.from_dict(item) for item in (raw_picks + raw_more)]

    if not all_candidates:
        logger.warning("当日无可推送的论文（daily_picks 与 more_papers 均为空），跳过推送。")
        return {"skipped": {"status": "skipped", "detail": "no papers available"}}

    target_channels: List[str] = []
    if channels in {"all", "email"} and (config.enable_email_notify or channels == "email"):
        target_channels.append("email")
    if channels in {"all", "feishu"} and (config.enable_feishu_notify or channels == "feishu"):
        target_channels.append("feishu")

    if not target_channels:
        logger.info(
            "未启用任何推送渠道（ENABLE_EMAIL_NOTIFY=false 且 ENABLE_FEISHU_NOTIFY=false）。"
            "如需推送，请在 .env 或 GitHub Secrets 中开启对应渠道。"
        )
        return {"none": {"status": "skipped", "detail": "no notification channel enabled"}}

    results: Dict[str, Dict[str, Any]] = {}

    for ch in target_channels:
        # 1. Per-date idempotency check
        if not force and not dry_run and has_channel_pushed_on_date(config, date_str, ch):
            msg = f"渠道 [{ch}] 在 {date_str} 已完成推送，跳过重复发送（使用 --force 可强制重推）。"
            logger.info(msg)
            results[ch] = {"status": "skipped", "detail": msg, "paper_ids": []}
            continue

        # 2. Paper-level deduplication for this channel
        if force:
            selected = all_candidates[: config.daily_push_limit]
        else:
            already_sent = get_pushed_paper_ids(config, channel=ch)
            unpushed = [p for p in all_candidates if p.id not in already_sent]
            if not unpushed:
                msg = f"渠道 [{ch}] 当前候选池中的论文均已推送过，避免重复推送（使用 --force 可覆盖）。"
                logger.info(msg)
                results[ch] = {"status": "skipped", "detail": msg, "paper_ids": []}
                continue
            selected = unpushed[: config.daily_push_limit]

        paper_ids = [p.id for p in selected]

        # 3. Execute channel delivery independently (one failure never blocks the other)
        if ch == "email":
            ok, detail = send_email_notification(config, selected, date_str, dry_run=dry_run)
        else:
            ok, detail = send_feishu_notification(config, selected, date_str, dry_run=dry_run)

        status = "success" if ok else "failed"
        results[ch] = {"status": status, "detail": detail, "paper_ids": paper_ids}

        if not dry_run:
            record_push_event(
                config=config,
                date_str=date_str,
                channel=ch,
                paper_ids=paper_ids,
                status=status,
                detail=detail,
            )

    return results
