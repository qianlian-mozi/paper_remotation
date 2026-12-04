from __future__ import annotations

import json
import logging
import re
from datetime import datetime, timezone
from typing import Any, Dict, List

import requests

from backend.config import AppConfig
from backend.http_client import get_http_session
from backend.models import Paper

logger = logging.getLogger(__name__)


SYSTEM_PROMPT = """你是一位深耕 3D Animatable Avatar（可驱动三维虚拟数字人）、计算机图形学（SIGGRAPH/TOG）与 3D 视觉（CVPR/ICCV/ECCV）领域的资深研究员。
请根据给定的论文信息，严格输出一个合法 JSON 对象（不要包含多余解释文字），帮助研究者快速判断这篇论文是否值得精读和复现。

JSON 字段要求：
{
  "title_zh": "精准自然的中文学术标题（保留专业术语如 3DGS/SMPL-X/FLAME/Avatar）",
  "summary_zh": "110~170字中文精读摘要：依次说清解决的核心痛点、采用的表征/驱动技术方案、关键效果或速度表现",
  "highlights_zh": [
    "要点1：核心技术方案或表征创新（25~45字）",
    "要点2：动画驱动能力/泛化性/渲染质量亮点（25~45字）",
    "要点3：实验结论、效率或适用场景（25~45字）"
  ],
  "open_source_detail_zh": "一句话说明开源情况与复现价值（结合代码链接/部分开源信息）",
  "relevance_score": 8.5,
  "reason": "一句话推荐理由（突出顶会/开源/3D数字人领域价值）"
}
注意：relevance_score 为 0 到 10 的浮点数，仅对与 3D Animatable Avatar / 虚拟数字人高度相关且有实质技术贡献的论文给高分（8.0+）。"""


def _extract_json_object(text: str) -> Dict[str, Any]:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
        cleaned = re.sub(r"\s*```$", "", cleaned)
    try:
        parsed = json.loads(cleaned)
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        pass

    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start != -1 and end != -1 and end > start:
        try:
            parsed = json.loads(cleaned[start : end + 1])
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            pass
    return {}


def build_rule_based_summary(paper: Paper) -> None:
    """Populate clean structured Chinese fallback summary when LLM is disabled or fails."""
    if not paper.summary_zh:
        snippet = paper.abstract[:280].rstrip()
        if len(paper.abstract) > 280:
            snippet += "..."
        venue_prefix = f"【{paper.venue}】" if paper.venue else "【arXiv 预印本】"
        subtopic_str = " / ".join(paper.subtopics[:2]) if paper.subtopics else "3D 数字人"
        paper.summary_zh = f"{venue_prefix}聚焦「{subtopic_str}」方向。原文核心摘要：{snippet}"

    if not paper.highlights_zh:
        highlights: List[str] = []
        if paper.venue:
            tier_text = "顶会/顶刊（Tier-1）" if paper.venue_tier == 1 else "重要会议/期刊（Tier-2）"
            highlights.append(f"发表信息：{paper.venue}（{tier_text}）")
        elif paper.comment:
            highlights.append(f"论文备注：{paper.comment[:80]}")

        if paper.code_url:
            stars_part = f"（★ {paper.github_stars}）" if paper.github_stars is not None else ""
            highlights.append(f"开源状态：{paper.code_note or '已提供代码仓库'}{stars_part}")

        if paper.matched_keywords:
            kw_preview = ", ".join(paper.matched_keywords[:6])
            highlights.append(f"命中领域关键词：{kw_preview}")

        if paper.hf_upvotes > 0:
            highlights.append(f"社区热度：Hugging Face Daily Papers 获得 {paper.hf_upvotes} 赞")

        paper.highlights_zh = highlights[:3]

    if not paper.open_source_detail_zh:
        if paper.code_url:
            stars_part = f"，当前 GitHub Stars: {paper.github_stars}" if paper.github_stars is not None else ""
            paper.open_source_detail_zh = f"{paper.code_note}{stars_part}。"
        else:
            paper.open_source_detail_zh = paper.code_note or "未检测到直接代码仓库链接。"


def analyze_paper_with_llm(paper: Paper, config: AppConfig) -> bool:
    """Call OpenAI-compatible chat completions API to generate structured Chinese digest."""
    if not config.llm_enabled:
        build_rule_based_summary(paper)
        return False

    endpoint = f"{config.llm_base_url}/chat/completions"
    headers = {
        "Authorization": f"Bearer {config.llm_api_key}",
        "Content-Type": "application/json",
    }
    # OpenCode Go documented header for consistent node routing & prompt caching
    if config.llm_session_id:
        headers["x-opencode-session"] = config.llm_session_id
    elif "opencode.ai/inference/go" in config.llm_base_url.lower():
        day_tag = datetime.now(timezone.utc).strftime("%Y%m%d")
        headers["x-opencode-session"] = f"ses_avatarpulse_{day_tag}"

    user_content = (
        f"论文标题: {paper.title}\n"
        f"作者: {', '.join(paper.authors[:8])}\n"
        f"发布日期: {paper.published_date}\n"
        f"会议/期刊信息: {paper.venue or paper.journal_ref or paper.comment or '未知/预印本'}\n"
        f"开源代码链接: {paper.code_url or '无'}\n"
        f"开源状态说明: {paper.code_note or '无'}\n"
        f"GitHub Stars: {paper.github_stars if paper.github_stars is not None else '未知'}\n"
        f"项目主页: {paper.project_url or '无'}\n"
        f"摘要:\n{paper.abstract}\n"
    )

    payload: Dict[str, Any] = {
        "model": config.llm_model,
        "temperature": 0.2,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_content},
        ],
    }

    try:
        resp = get_http_session().post(endpoint, headers=headers, json=payload, timeout=config.llm_timeout)
        if resp.status_code != 200:
            logger.warning(
                "LLM API returned HTTP %s for paper %s: %s",
                resp.status_code,
                paper.id,
                resp.text[:200],
            )
            build_rule_based_summary(paper)
            return False

        body = resp.json()
        choices = body.get("choices") or []
        if not choices:
            build_rule_based_summary(paper)
            return False

        content = str((choices[0].get("message") or {}).get("content") or "")
        parsed = _extract_json_object(content)
        if not parsed:
            logger.warning("LLM returned non-JSON content for paper %s, falling back.", paper.id)
            build_rule_based_summary(paper)
            return False

        paper.title_zh = str(parsed.get("title_zh") or "").strip()
        paper.summary_zh = str(parsed.get("summary_zh") or "").strip()
        raw_highlights = parsed.get("highlights_zh")
        if isinstance(raw_highlights, list):
            paper.highlights_zh = [str(x).strip() for x in raw_highlights if str(x).strip()][:4]
        paper.open_source_detail_zh = str(parsed.get("open_source_detail_zh") or "").strip()
        paper.llm_reason = str(parsed.get("reason") or "").strip()

        raw_score = parsed.get("relevance_score")
        try:
            score_val = float(raw_score)
            paper.llm_score = round(max(0.0, min(10.0, score_val)), 2)
        except (TypeError, ValueError):
            paper.llm_score = None

        paper.llm_enriched = True
        if not paper.summary_zh or not paper.highlights_zh:
            build_rule_based_summary(paper)
        return True
    except Exception as exc:
        logger.warning("LLM analysis failed for %s: %s", paper.id, exc)
        build_rule_based_summary(paper)
        return False


def enrich_papers_with_llm(papers: List[Paper], config: AppConfig, max_count: int | None = None) -> int:
    """Enrich up to max_count top papers with LLM; remaining get fast rule-based summaries."""
    limit = max_count if max_count is not None else config.llm_max_papers
    enriched_count = 0

    for idx, paper in enumerate(papers):
        if config.llm_enabled and idx < limit:
            logger.info("Running LLM digest [%d/%d] for %s: %s", idx + 1, min(limit, len(papers)), paper.id, paper.title[:60])
            if analyze_paper_with_llm(paper, config):
                enriched_count += 1
        else:
            build_rule_based_summary(paper)

    return enriched_count
