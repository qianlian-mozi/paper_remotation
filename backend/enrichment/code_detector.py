from __future__ import annotations

import logging
import re
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse

import requests

from backend.http_client import get_http_session
from backend.models import Paper

logger = logging.getLogger(__name__)

URL_RE = re.compile(r"https?://[^\s<>\"'\)\]\},;]+", re.IGNORECASE)
GITHUB_REPO_RE = re.compile(
    r"^https?://(?:www\.)?github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)(?:/.*)?$",
    re.IGNORECASE,
)
GITLAB_REPO_RE = re.compile(
    r"^https?://(?:www\.)?gitlab\.com/([A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+)(?:/.*)?$",
    re.IGNORECASE,
)
HF_REPO_RE = re.compile(
    r"^https?://(?:www\.)?huggingface\.co/(?:spaces/)?([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)(?:/.*)?$",
    re.IGNORECASE,
)
HREF_RE = re.compile(r"""href\s*=\s*["'](https?://[^"']+)["']""", re.IGNORECASE)

# Exclude academic webpage template repositories frequently linked in project-page footers
IGNORED_GITHUB_REPOS = {
    "nerfies/nerfies.github.io",
    "keunhong/nerfies",
    "eliahuhorwitz/academic-project-page-template",
    "google/nerfies",
    "vinthony/project-page-template",
    "twbs/bootstrap",
    "jgthms/bulma",
    "fontawesome/font-awesome",
}
IGNORED_GITHUB_OWNERS = {
    "topics",
    "features",
    "marketplace",
    "pricing",
    "orgs",
    "settings",
    "notifications",
    "explore",
    "sponsors",
    "about",
    "site",
}

PARTIAL_CODE_RE = re.compile(
    r"\b(partial\s+code|inference\s+code|evaluation\s+code|demo\s+code|test\s+code|pretrained\s+weights|checkpoint|gradio\s+demo)\b",
    re.IGNORECASE,
)
COMING_SOON_RE = re.compile(
    r"(code\s+(will\s+be|is\s+going\s+to\s+be|to\s+be)\s+(released|available|open[- ]?sourced|made\s+public)|coming\s+soon)",
    re.IGNORECASE,
)
OPEN_SOURCE_TEXT_RE = re.compile(
    r"(code\s+(is|are)\s+(available|released|open[- ]?sourced|public)|our\s+code|source\s+code|github|gitlab|project\s+page)",
    re.IGNORECASE,
)

USER_AGENT = "AvatarPulse/1.0 (+https://github.com/avatarpulse)"


def _clean_url(raw: str) -> str:
    return raw.rstrip(".,;:!?)\"'`]>")


def _normalize_code_url(url: str) -> Tuple[str, str]:
    """Return (normalized_url, kind) where kind in {'github', 'gitlab', 'hf', ''}."""
    cleaned = _clean_url(url)

    m_gh = GITHUB_REPO_RE.match(cleaned)
    if m_gh:
        owner, repo = m_gh.group(1), m_gh.group(2)
        if repo.endswith(".git"):
            repo = repo[:-4]
        owner_l = owner.lower()
        key = f"{owner_l}/{repo.lower()}"
        if owner_l in IGNORED_GITHUB_OWNERS or key in IGNORED_GITHUB_REPOS:
            return "", ""
        if repo.lower().endswith(".github.io"):
            return "", ""
        return f"https://github.com/{owner}/{repo}", "github"

    m_gl = GITLAB_REPO_RE.match(cleaned)
    if m_gl:
        path = m_gl.group(1).strip("/")
        parts = path.split("/")
        if len(parts) >= 2 and parts[0].lower() not in {"explore", "help", "users"}:
            repo_path = "/".join(parts[:2])
            if repo_path.endswith(".git"):
                repo_path = repo_path[:-4]
            return f"https://gitlab.com/{repo_path}", "gitlab"

    m_hf = HF_REPO_RE.match(cleaned)
    if m_hf:
        owner, repo = m_hf.group(1), m_hf.group(2)
        if owner.lower() not in {"papers", "docs", "blog", "posts", "datasets", "tasks"}:
            return cleaned, "hf"

    return "", ""


def _is_likely_project_page(url: str) -> bool:
    cleaned = _clean_url(url)
    parsed = urlparse(cleaned)
    host = (parsed.netloc or "").lower()
    if not host:
        return False
    excluded_hosts = {
        "arxiv.org",
        "export.arxiv.org",
        "doi.org",
        "dx.doi.org",
        "orcid.org",
        "creativecommons.org",
        "youtube.com",
        "youtu.be",
        "twitter.com",
        "x.com",
        "bilibili.com",
        "scholar.google.com",
        "semanticscholar.org",
        "openreview.net",
        "ieee.org",
        "dl.acm.org",
        "springer.com",
        "cvf.com",
        "openaccess.thecvf.com",
    }
    if any(host == ex or host.endswith("." + ex) for ex in excluded_hosts):
        return False
    if host in {"github.com", "www.github.com", "gitlab.com", "www.gitlab.com"}:
        return False
    return True


def _extract_code_from_project_page(project_url: str, timeout: int = 6) -> List[Tuple[str, str]]:
    """Fetch a project page HTML and look for GitHub/GitLab/HF repository links."""
    found: List[Tuple[str, str]] = []
    seen = set()
    try:
        resp = get_http_session().get(
            project_url,
            headers={"User-Agent": USER_AGENT},
            timeout=timeout,
            stream=True,
        )
        if resp.status_code != 200:
            return found
        content_type = (resp.headers.get("Content-Type") or "").lower()
        if "text/html" not in content_type and "application/xhtml" not in content_type:
            return found
        # Read at most 256 KB
        chunks: List[bytes] = []
        total = 0
        for chunk in resp.iter_content(chunk_size=16384):
            chunks.append(chunk)
            total += len(chunk)
            if total >= 262144:
                break
        html = b"".join(chunks).decode("utf-8", errors="ignore")
        candidate_urls = HREF_RE.findall(html) + URL_RE.findall(html)
        for raw_url in candidate_urls:
            norm, kind = _normalize_code_url(raw_url)
            if norm and norm not in seen:
                seen.add(norm)
                found.append((norm, kind))
    except Exception:
        return found
    return found


def _verify_github_repo(
    repo_url: str,
    github_token: str = "",
    timeout: int = 6,
) -> Dict[str, Optional[object]]:
    """Inspect a GitHub repo via API to check existence, non-emptiness, and star count."""
    m = GITHUB_REPO_RE.match(repo_url)
    if not m:
        return {"checked": False}
    owner, repo = m.group(1), m.group(2)
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
    }
    if github_token:
        headers["Authorization"] = f"Bearer {github_token}"

    try:
        resp = get_http_session().get(
            f"https://api.github.com/repos/{owner}/{repo}",
            headers=headers,
            timeout=timeout,
        )
        if resp.status_code == 200:
            data = resp.json()
            return {
                "checked": True,
                "exists": True,
                "stars": int(data.get("stargazers_count") or 0),
                "size": int(data.get("size") or 0),
                "description": str(data.get("description") or ""),
                "language": str(data.get("language") or ""),
                "archived": bool(data.get("archived") or False),
            }
        if resp.status_code == 404:
            return {"checked": True, "exists": False}
        # 403 rate-limited or 5xx -> treat as unchecked, do not wrongly discard
        return {"checked": False}
    except Exception:
        return {"checked": False}


def detect_and_verify_code(
    paper: Paper,
    probe_project_pages: bool = True,
    verify_github: bool = False,
    github_token: str = "",
) -> None:
    """Detect open-source code links (full or partial) from metadata and optional project page."""
    combined_text = " ".join(part for part in [paper.comment, paper.abstract, paper.journal_ref] if part)
    raw_urls = URL_RE.findall(combined_text)
    if paper.code_url:
        raw_urls.insert(0, paper.code_url)
    if paper.project_url:
        raw_urls.append(paper.project_url)

    code_candidates: List[Tuple[str, str, str]] = []  # (url, kind, origin)
    seen_urls = set()
    project_candidates: List[str] = []

    for raw_url in raw_urls:
        cleaned = _clean_url(raw_url)
        norm_code, kind = _normalize_code_url(cleaned)
        if norm_code and norm_code not in seen_urls:
            seen_urls.add(norm_code)
            origin = "HF 关联" if cleaned == paper.code_url and paper.code_note else "论文原文/备注"
            code_candidates.append((norm_code, kind, origin))
        elif _is_likely_project_page(cleaned) and cleaned not in project_candidates:
            project_candidates.append(cleaned)

    if not paper.project_url and project_candidates:
        paper.project_url = project_candidates[0]

    # If no code link found yet, probe project page HTML for GitHub/GitLab/HF links
    if not code_candidates and probe_project_pages and paper.project_url:
        probed = _extract_code_from_project_page(paper.project_url)
        for norm_code, kind in probed:
            if norm_code not in seen_urls:
                seen_urls.add(norm_code)
                code_candidates.append((norm_code, kind, "项目主页提取"))

    # Prioritize GitHub > GitLab > HuggingFace Space/Repo
    priority = {"github": 0, "gitlab": 1, "hf": 2}
    code_candidates.sort(key=lambda item: priority.get(item[1], 9))

    if not code_candidates:
        if COMING_SOON_RE.search(combined_text):
            paper.code_status = "coming_soon"
            paper.code_note = "论文仅标注代码即将开源（暂无可用仓库链接）"
        else:
            paper.code_status = "none"
            paper.code_note = "未检测到开源代码仓库链接"
        return

    paper.code_urls = [c[0] for c in code_candidates]
    primary_url, primary_kind, primary_origin = code_candidates[0]
    paper.code_url = primary_url

    is_partial = bool(PARTIAL_CODE_RE.search(combined_text))
    is_coming_soon = bool(COMING_SOON_RE.search(combined_text))

    if primary_kind == "hf":
        paper.code_status = "hf_repo"
        paper.code_note = f"Hugging Face 开源代码/Demo（{primary_origin}）"
        return

    # Optional GitHub API verification for top candidates
    if primary_kind == "github" and verify_github:
        info = _verify_github_repo(primary_url, github_token=github_token)
        if info.get("checked"):
            if not info.get("exists"):
                # Try next candidate if primary is 404
                if len(code_candidates) > 1:
                    paper.code_url = code_candidates[1][0]
                    paper.code_status = "verified_repo"
                    paper.code_note = "主仓库 404，已切换备选开源链接"
                else:
                    paper.code_url = ""
                    paper.code_status = "none"
                    paper.code_note = "检测到 GitHub 链接但仓库不存在或为私有 (404)"
                return

            stars = info.get("stars")
            if isinstance(stars, int):
                paper.github_stars = stars
            repo_size = info.get("size")
            repo_lang = str(info.get("language") or "")
            repo_desc = str(info.get("description") or "")

            if isinstance(repo_size, int) and repo_size <= 2 and not repo_lang and is_coming_soon:
                paper.code_status = "coming_soon"
                paper.code_note = "检测到 GitHub 占位仓库（尚无代码提交，标注 Coming Soon）"
                return

            if is_partial or PARTIAL_CODE_RE.search(repo_desc):
                paper.code_status = "partial_repo"
                paper.code_note = f"已验证开源代码（含部分/推理代码，{primary_origin}）"
            else:
                paper.code_status = "verified_repo"
                lang_hint = f" · {repo_lang}" if repo_lang else ""
                paper.code_note = f"已验证开源代码仓库（{primary_origin}{lang_hint}）"
            return

    if is_partial:
        paper.code_status = "partial_repo"
        paper.code_note = f"检测到开源仓库（含部分/推理代码，{primary_origin}）"
    else:
        paper.code_status = "verified_repo"
        paper.code_note = f"检测到开源代码仓库（{primary_origin}）"
