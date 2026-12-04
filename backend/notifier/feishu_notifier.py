from __future__ import annotations

import base64
import hashlib
import hmac
import json
import logging
import time
from typing import Any, Dict, List, Tuple

import requests

from backend.config import AppConfig
from backend.http_client import get_http_session
from backend.models import Paper

logger = logging.getLogger(__name__)


def _gen_feishu_sign(timestamp: str, secret: str) -> str:
    string_to_sign = f"{timestamp}\n{secret}"
    hmac_code = hmac.new(string_to_sign.encode("utf-8"), digestmod=hashlib.sha256).digest()
    return base64.b64encode(hmac_code).decode("utf-8")


def build_feishu_card_payload(
    papers: List[Paper],
    date_str: str,
    site_url: str = "",
    secret: str = "",
) -> Dict[str, Any]:
    """Build Feishu interactive card message payload."""
    elements: List[Dict[str, Any]] = [
        {
            "tag": "div",
            "text": {
                "tag": "lark_md",
                "content": (
                    f"**📅 {date_str} · 今日精选 {len(papers)} 篇开源 3D 数字人论文**\n"
                    f"<font color='grey'>筛选标准：3D Animatable Avatar 领域 · 顶会/顶刊优先 · 必须包含可用开源代码</font>"
                ),
            },
        },
        {"tag": "hr"},
    ]

    for idx, p in enumerate(papers, start=1):
        venue_badge = f"🏆 **{p.venue}**" if p.venue else "📄 arXiv 预印本"
        code_badge = "💻 部分开源" if p.code_status == "partial_repo" else "💻 开源代码"
        stars_txt = f" (★ {p.github_stars})" if p.github_stars is not None else ""
        tags_txt = " · ".join(p.subtopics[:2]) if p.subtopics else "3D 数字人"

        title_line = f"**{idx}. {p.title_zh}**\n*{p.title}*" if p.title_zh else f"**{idx}. {p.title}**"
        summary_txt = (p.summary_zh or p.abstract[:240]).replace("\n", " ")
        if len(summary_txt) > 320:
            summary_txt = summary_txt[:317] + "..."

        md_parts = [
            title_line,
            f"{venue_badge}  |  {code_badge}{stars_txt}  |  🏷️ {tags_txt}  |  📅 {p.published_date}",
            f"**核心摘要**：{summary_txt}",
        ]
        if p.highlights_zh:
            hl_lines = "\n".join(f"• {item}" for item in p.highlights_zh[:3])
            md_parts.append(hl_lines)
        if p.llm_reason:
            md_parts.append(f"**推荐理由**：{p.llm_reason}")

        elements.append(
            {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": "\n".join(md_parts),
                },
            }
        )

        actions: List[Dict[str, Any]] = []
        if p.code_url:
            actions.append(
                {
                    "tag": "button",
                    "text": {"tag": "plain_text", "content": "查看开源代码"},
                    "type": "primary",
                    "url": p.code_url,
                }
            )
        actions.append(
            {
                "tag": "button",
                "text": {"tag": "plain_text", "content": "arXiv 原文"},
                "type": "default",
                "url": p.url,
            }
        )
        if p.project_url:
            actions.append(
                {
                    "tag": "button",
                    "text": {"tag": "plain_text", "content": "项目主页"},
                    "type": "default",
                    "url": p.project_url,
                }
            )

        elements.append({"tag": "action", "actions": actions})
        if idx < len(papers):
            elements.append({"tag": "hr"})

    if site_url and "<your-github-username>" not in site_url:
        elements.append({"tag": "hr"})
        elements.append(
            {
                "tag": "action",
                "actions": [
                    {
                        "tag": "button",
                        "text": {"tag": "plain_text", "content": "🌐 打开 Web 页 · 闲暇时主动获取更多论文"},
                        "type": "primary",
                        "url": site_url,
                    }
                ],
            }
        )

    elements.append(
        {
            "tag": "note",
            "elements": [
                {
                    "tag": "plain_text",
                    "content": "AvatarPulse · 数据源：Hugging Face Daily Papers & arXiv",
                }
            ],
        }
    )

    payload: Dict[str, Any] = {
        "msg_type": "interactive",
        "card": {
            "config": {"wide_screen_mode": True},
            "header": {
                "template": "indigo",
                "title": {
                    "tag": "plain_text",
                    "content": f"🚀 AvatarPulse · 3D 数字人开源论文速递 ({date_str})",
                },
            },
            "elements": elements,
        },
    }

    if secret:
        ts = str(int(time.time()))
        payload["timestamp"] = ts
        payload["sign"] = _gen_feishu_sign(ts, secret)

    return payload


def send_feishu_notification(
    config: AppConfig,
    papers: List[Paper],
    date_str: str,
    dry_run: bool = False,
) -> Tuple[bool, str]:
    """Send Feishu Webhook interactive card. Returns (success, detail_message)."""
    webhook_url = config.feishu_webhook_url.strip()
    if not webhook_url:
        msg = "飞书推送配置缺失必填项: FEISHU_WEBHOOK_URL"
        logger.error(msg)
        return False, msg

    payload = build_feishu_card_payload(
        papers=papers,
        date_str=date_str,
        site_url=config.site_url,
        secret=config.feishu_webhook_secret,
    )

    if dry_run:
        logger.info(
            "[DRY-RUN][Feishu] Card payload generated (%d bytes, %d papers).",
            len(json.dumps(payload, ensure_ascii=False)),
            len(papers),
        )
        return True, f"dry-run ok ({len(papers)} papers)"

    try:
        resp = get_http_session().post(
            webhook_url,
            headers={"Content-Type": "application/json; charset=utf-8"},
            json=payload,
            timeout=20,
        )
        if resp.status_code != 200:
            err = f"飞书 Webhook 返回 HTTP {resp.status_code}: {resp.text[:200]}"
            logger.error(err)
            return False, err

        body = resp.json() if resp.text else {}
        code = body.get("code")
        status_code = body.get("StatusCode")
        if (code is not None and code != 0) or (status_code is not None and status_code != 0):
            err = f"飞书机器人接口返回错误: {body}"
            logger.error(err)
            return False, err

        detail = f"已推送飞书交互卡片（{len(papers)} 篇论文）"
        logger.info(detail)
        return True, detail
    except Exception as exc:
        err = f"飞书消息发送异常: {exc}"
        logger.error(err)
        return False, err
