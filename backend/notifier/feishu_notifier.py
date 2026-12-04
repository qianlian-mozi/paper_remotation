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


def _get_tenant_access_token(config: AppConfig) -> Tuple[str, str]:
    """Fetch Feishu self-built app tenant_access_token. Returns (token, error_msg)."""
    url = f"{config.feishu_open_base_url}/open-apis/auth/v3/tenant_access_token/internal"
    try:
        resp = get_http_session().post(
            url,
            headers={"Content-Type": "application/json; charset=utf-8"},
            json={"app_id": config.feishu_app_id, "app_secret": config.feishu_app_secret},
            timeout=15,
        )
        body = resp.json() if resp.text else {}
        if resp.status_code != 200 or body.get("code") != 0:
            return "", f"获取飞书 tenant_access_token 失败 (HTTP {resp.status_code}): {body}"
        token = str(body.get("tenant_access_token") or "").strip()
        if not token:
            return "", f"飞书接口未返回 tenant_access_token: {body}"
        return token, ""
    except Exception as exc:
        return "", f"请求飞书 tenant_access_token 异常: {exc}"


def list_feishu_bot_chats(config: AppConfig) -> Tuple[List[Dict[str, str]], str]:
    """List group chats that the Feishu self-built app bot has joined."""
    if not config.feishu_app_id or not config.feishu_app_secret:
        return [], "缺少 FEISHU_APP_ID 或 FEISHU_APP_SECRET"
    token, err = _get_tenant_access_token(config)
    if err:
        return [], err

    url = f"{config.feishu_open_base_url}/open-apis/im/v1/chats?page_size=50"
    try:
        resp = get_http_session().get(
            url,
            headers={"Authorization": f"Bearer {token}"},
            timeout=15,
        )
        body = resp.json() if resp.text else {}
        if resp.status_code != 200 or body.get("code") != 0:
            return [], f"查询飞书群列表失败 (HTTP {resp.status_code}): {body}"
        items = (body.get("data") or {}).get("items") or []
        chats: List[Dict[str, str]] = []
        for item in items:
            chats.append(
                {
                    "chat_id": str(item.get("chat_id") or ""),
                    "name": str(item.get("name") or "(未命名群)"),
                    "description": str(item.get("description") or ""),
                }
            )
        return chats, ""
    except Exception as exc:
        return [], f"查询飞书群列表异常: {exc}"


def _send_via_app_bot(
    config: AppConfig,
    card_obj: Dict[str, Any],
    papers_count: int,
    dry_run: bool = False,
) -> Tuple[bool, str]:
    """Send interactive card to a group chat using Feishu Self-Built App Bot (App ID + App Secret)."""
    if dry_run:
        target = config.feishu_chat_id or config.feishu_chat_name or "auto-discover"
        logger.info("[DRY-RUN][Feishu AppBot] Target chat: %s (%d papers)", target, papers_count)
        return True, f"dry-run ok via AppBot (target={target}, {papers_count} papers)"

    token, err = _get_tenant_access_token(config)
    if err:
        logger.error(err)
        return False, err

    chat_id = config.feishu_chat_id.strip()
    resolved_name = ""
    if not chat_id:
        chats, list_err = list_feishu_bot_chats(config)
        if list_err:
            logger.error(list_err)
            return False, list_err
        if not chats:
            msg = "飞书应用机器人当前未加入任何群聊，请先将机器人拉入目标群或显式配置 FEISHU_CHAT_ID。"
            logger.error(msg)
            return False, msg
        if config.feishu_chat_name:
            target_name = config.feishu_chat_name.strip().lower()
            matched = [c for c in chats if target_name in c["name"].lower()]
            if not matched:
                names = ", ".join(f"{c['name']}({c['chat_id']})" for c in chats)
                msg = f"未找到名称包含「{config.feishu_chat_name}」的飞书群。机器人所在群：{names}"
                logger.error(msg)
                return False, msg
            chat_id = matched[0]["chat_id"]
            resolved_name = matched[0]["name"]
        else:
            chat_id = chats[0]["chat_id"]
            resolved_name = chats[0]["name"]
            if len(chats) > 1:
                logger.info(
                    "飞书机器人共在 %d 个群中，未指定 FEISHU_CHAT_ID，默认推送至第一个群「%s」(%s)。",
                    len(chats),
                    resolved_name,
                    chat_id,
                )

    send_url = f"{config.feishu_open_base_url}/open-apis/im/v1/messages?receive_id_type=chat_id"
    req_body = {
        "receive_id": chat_id,
        "msg_type": "interactive",
        "content": json.dumps(card_obj, ensure_ascii=False),
    }
    try:
        resp = get_http_session().post(
            send_url,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json; charset=utf-8",
            },
            json=req_body,
            timeout=20,
        )
        body = resp.json() if resp.text else {}
        if resp.status_code != 200 or body.get("code") != 0:
            err_msg = f"飞书应用机器人发消息失败 (HTTP {resp.status_code}): {body}"
            logger.error(err_msg)
            return False, err_msg
        chat_label = f"「{resolved_name}」({chat_id})" if resolved_name else chat_id
        detail = f"已通过飞书自建应用机器人推送交互卡片至群 {chat_label}（{papers_count} 篇论文）"
        logger.info(detail)
        return True, detail
    except Exception as exc:
        err_msg = f"飞书应用机器人发消息异常: {exc}"
        logger.error(err_msg)
        return False, err_msg


def send_feishu_notification(
    config: AppConfig,
    papers: List[Paper],
    date_str: str,
    dry_run: bool = False,
) -> Tuple[bool, str]:
    """Send Feishu interactive card via Custom Webhook OR Self-Built App Bot."""
    webhook_url = config.feishu_webhook_url.strip()
    has_app_bot = bool(config.feishu_app_id and config.feishu_app_secret)

    if not webhook_url and not has_app_bot:
        msg = "飞书推送配置缺失：请配置 FEISHU_WEBHOOK_URL（群自定义机器人）或 FEISHU_APP_ID + FEISHU_APP_SECRET（飞书自建应用机器人）"
        logger.error(msg)
        return False, msg

    payload = build_feishu_card_payload(
        papers=papers,
        date_str=date_str,
        site_url=config.site_url,
        secret=config.feishu_webhook_secret,
    )

    # Prefer Self-Built App Bot when App ID + App Secret are configured and Webhook URL is empty
    if has_app_bot and not webhook_url:
        return _send_via_app_bot(config, payload["card"], len(papers), dry_run=dry_run)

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
