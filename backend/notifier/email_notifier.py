from __future__ import annotations

import html
import logging
import smtplib
from email.header import Header
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr
from typing import List, Tuple

from backend.config import AppConfig
from backend.models import Paper

logger = logging.getLogger(__name__)


def _validate_email_config(config: AppConfig) -> List[str]:
    missing: List[str] = []
    if not config.smtp_host:
        missing.append("SMTP_HOST")
    if not config.smtp_user:
        missing.append("SMTP_USER")
    if not config.smtp_pass:
        missing.append("SMTP_PASS")
    if not config.email_to:
        missing.append("EMAIL_TO")
    return missing


def build_email_content(
    papers: List[Paper],
    date_str: str,
    site_url: str = "",
) -> Tuple[str, str, str]:
    """Return (subject, plain_text, html_body) for daily Top N 3D Avatar papers."""
    venue_tags = [p.venue for p in papers if p.venue]
    venue_hint = f"（含 {' / '.join(dict.fromkeys(venue_tags))}）" if venue_tags else ""
    subject = f"[AvatarPulse] {date_str} 3D数字人开源精选 {len(papers)} 篇{venue_hint}"

    # Plain-text version
    text_lines = [
        f"AvatarPulse · 3D Animatable Avatar 每日开源论文精选 ({date_str})",
        "=" * 56,
        "",
    ]
    for idx, p in enumerate(papers, start=1):
        venue_str = p.venue or "arXiv 预印本"
        stars_str = f" (★ {p.github_stars})" if p.github_stars is not None else ""
        text_lines.append(f"{idx}. {p.title_zh or p.title}")
        if p.title_zh:
            text_lines.append(f"   原标题: {p.title}")
        text_lines.append(f"   发表/状态: {venue_str} | 发布日期: {p.published_date}")
        if p.authors:
            authors_str = ", ".join(p.authors[:5]) + (" et al." if len(p.authors) > 5 else "")
            text_lines.append(f"   作者: {authors_str}")
        text_lines.append(f"   核心摘要: {p.summary_zh or p.abstract[:260]}")
        for hl in p.highlights_zh[:3]:
            text_lines.append(f"   - {hl}")
        text_lines.append(f"   开源代码: {p.code_url or '无'}{stars_str}")
        text_lines.append(f"   论文原文: {p.url}")
        if p.project_url:
            text_lines.append(f"   项目主页: {p.project_url}")
        text_lines.append("")

    if site_url and "<your-github-username>" not in site_url:
        text_lines.append(f"浏览完整页面与主动探索更多论文: {site_url}")

    plain_text = "\n".join(text_lines)

    # Rich HTML version
    cards_html: List[str] = []
    for idx, p in enumerate(papers, start=1):
        esc_title = html.escape(p.title)
        esc_title_zh = html.escape(p.title_zh) if p.title_zh else ""
        esc_summary = html.escape(p.summary_zh or p.abstract[:320])
        esc_authors = html.escape(
            ", ".join(p.authors[:5]) + (" et al." if len(p.authors) > 5 else "")
        )

        badges: List[str] = []
        if p.venue:
            bg = "#fef3c7" if p.venue_tier == 1 else "#e0e7ff"
            fg = "#92400e" if p.venue_tier == 1 else "#3730a3"
            badges.append(
                f'<span style="display:inline-block;padding:3px 9px;border-radius:999px;'
                f'background:{bg};color:{fg};font-size:12px;font-weight:600;margin-right:6px;">'
                f'🏆 {html.escape(p.venue)}</span>'
            )
        if p.code_url:
            code_label = "部分开源" if p.code_status == "partial_repo" else "开源代码"
            stars_txt = f" ★ {p.github_stars}" if p.github_stars is not None else ""
            badges.append(
                f'<span style="display:inline-block;padding:3px 9px;border-radius:999px;'
                f'background:#dcfce7;color:#166534;font-size:12px;font-weight:600;margin-right:6px;">'
                f'💻 {code_label}{html.escape(stars_txt)}</span>'
            )
        for tag in p.subtopics[:2]:
            badges.append(
                f'<span style="display:inline-block;padding:3px 9px;border-radius:999px;'
                f'background:#f1f5f9;color:#334155;font-size:12px;margin-right:6px;">'
                f'{html.escape(tag)}</span>'
            )

        highlights_html = ""
        if p.highlights_zh:
            items = "".join(
                f'<li style="margin:4px 0;color:#334155;font-size:13.5px;line-height:1.55;">{html.escape(item)}</li>'
                for item in p.highlights_zh[:3]
            )
            highlights_html = f'<ul style="margin:10px 0 12px 18px;padding:0;">{items}</ul>'

        reason_html = ""
        if p.llm_reason:
            reason_html = (
                f'<div style="background:#f8fafc;border-left:3px solid #6366f1;padding:8px 12px;'
                f'margin:10px 0;border-radius:4px;font-size:13px;color:#334155;">'
                f'<strong>推荐理由：</strong>{html.escape(p.llm_reason)}</div>'
            )

        links: List[str] = []
        if p.code_url:
            links.append(
                f'<a href="{html.escape(p.code_url)}" style="display:inline-block;padding:7px 14px;'
                f'background:#0f172a;color:#ffffff;text-decoration:none;border-radius:6px;'
                f'font-size:13px;font-weight:600;margin-right:8px;margin-top:6px;">查看开源代码 →</a>'
            )
        links.append(
            f'<a href="{html.escape(p.url)}" style="display:inline-block;padding:7px 14px;'
            f'background:#eef2ff;color:#3730a3;text-decoration:none;border-radius:6px;'
            f'font-size:13px;font-weight:600;margin-right:8px;margin-top:6px;">arXiv 原文</a>'
        )
        if p.project_url:
            links.append(
                f'<a href="{html.escape(p.project_url)}" style="display:inline-block;padding:7px 14px;'
                f'background:#f1f5f9;color:#0f172a;text-decoration:none;border-radius:6px;'
                f'font-size:13px;font-weight:600;margin-right:8px;margin-top:6px;">项目主页</a>'
            )

        title_block = (
            f'<h2 style="margin:8px 0 4px;font-size:18px;line-height:1.4;color:#0f172a;">'
            f'{idx}. {esc_title_zh}</h2>'
            f'<div style="font-size:13px;color:#64748b;margin-bottom:8px;">{esc_title}</div>'
            if esc_title_zh
            else f'<h2 style="margin:8px 0 8px;font-size:18px;line-height:1.4;color:#0f172a;">{idx}. {esc_title}</h2>'
        )

        cards_html.append(
            f"""
            <div style="background:#ffffff;border:1px solid #e2e8f0;border-radius:12px;padding:20px;margin-bottom:16px;">
              <div style="margin-bottom:8px;">{"".join(badges)}</div>
              {title_block}
              <div style="font-size:12.5px;color:#64748b;margin-bottom:12px;">
                作者：{esc_authors} &nbsp;·&nbsp; 发布：{html.escape(p.published_date)} &nbsp;·&nbsp; 综合评分：{p.total_score:.1f}
              </div>
              <p style="margin:0 0 10px;font-size:14px;line-height:1.68;color:#1e293b;">{esc_summary}</p>
              {highlights_html}
              {reason_html}
              <div style="margin-top:12px;">{"".join(links)}</div>
            </div>
            """
        )

    cta_html = ""
    if site_url and "<your-github-username>" not in site_url:
        esc_site = html.escape(site_url)
        cta_html = f"""
        <div style="text-align:center;margin:24px 0 8px;">
          <a href="{esc_site}" style="display:inline-block;padding:12px 24px;background:#4f46e5;
             color:#ffffff;text-decoration:none;border-radius:8px;font-size:14px;font-weight:600;">
            打开 Web 页面 · 探索更多 3D 数字人开源论文 →
          </a>
        </div>
        """

    html_body = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="utf-8"><title>{html.escape(subject)}</title></head>
<body style="margin:0;padding:20px;background:#f8fafc;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'PingFang SC','Microsoft YaHei',sans-serif;">
  <div style="max-width:680px;margin:0 auto;">
    <div style="background:linear-gradient(135deg,#0f172a 0%,#312e81 100%);color:#ffffff;border-radius:14px;padding:22px 24px;margin-bottom:18px;">
      <div style="font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#a5b4fc;font-weight:600;">
        AvatarPulse · Daily 3D Animatable Avatar Digest
      </div>
      <h1 style="margin:6px 0 6px;font-size:22px;line-height:1.3;">今日开源精选 · {html.escape(date_str)}</h1>
      <div style="font-size:13px;color:#cbd5e1;">
        专注 3D Animatable Avatar / 虚拟数字人领域 · 顶会顶刊优先 · 严选可复现开源代码
      </div>
    </div>
    {"".join(cards_html)}
    {cta_html}
    <div style="text-align:center;color:#94a3b8;font-size:12px;margin-top:18px;">
      由 AvatarPulse 自动抓取与筛选生成 · 数据源：Hugging Face Daily Papers & arXiv
    </div>
  </div>
</body>
</html>"""

    return subject, plain_text, html_body


def send_email_notification(
    config: AppConfig,
    papers: List[Paper],
    date_str: str,
    dry_run: bool = False,
) -> Tuple[bool, str]:
    """Send daily digest via SMTP. Returns (success, detail_message)."""
    missing = _validate_email_config(config)
    if missing:
        msg = f"邮件配置缺失必填项: {', '.join(missing)}"
        logger.error(msg)
        return False, msg

    subject, plain_text, html_body = build_email_content(
        papers=papers,
        date_str=date_str,
        site_url=config.site_url,
    )

    if dry_run:
        logger.info("[DRY-RUN][Email] Subject: %s | Recipients: %s", subject, ", ".join(config.email_to))
        return True, f"dry-run ok ({len(papers)} papers -> {', '.join(config.email_to)})"

    msg_root = MIMEMultipart("alternative")
    msg_root["Subject"] = Header(subject, "utf-8")
    msg_root["From"] = formataddr(("AvatarPulse", config.email_from))
    msg_root["To"] = ", ".join(config.email_to)

    msg_root.attach(MIMEText(plain_text, "plain", "utf-8"))
    msg_root.attach(MIMEText(html_body, "html", "utf-8"))

    try:
        if config.smtp_use_ssl:
            with smtplib.SMTP_SSL(config.smtp_host, config.smtp_port, timeout=25) as server:
                server.login(config.smtp_user, config.smtp_pass)
                server.sendmail(config.email_from, config.email_to, msg_root.as_string())
        else:
            with smtplib.SMTP(config.smtp_host, config.smtp_port, timeout=25) as server:
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(config.smtp_user, config.smtp_pass)
                server.sendmail(config.email_from, config.email_to, msg_root.as_string())

        detail = f"已发送邮件至 {len(config.email_to)} 位收件人（{len(papers)} 篇论文）"
        logger.info(detail)
        return True, detail
    except smtplib.SMTPAuthenticationError as exc:
        err = f"SMTP 认证失败，请检查 SMTP_USER 与邮箱授权码 SMTP_PASS: {exc}"
        logger.error(err)
        return False, err
    except Exception as exc:
        err = f"SMTP 邮件发送失败: {exc}"
        logger.error(err)
        return False, err
