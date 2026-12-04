from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List

import yaml
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def _parse_bool(value: str | None, default: bool = False) -> bool:
    if value is None or value.strip() == "":
        return default
    return value.strip().lower() in {"1", "true", "yes", "on", "y"}


def _parse_int(value: str | None, default: int) -> int:
    if value is None or value.strip() == "":
        return default
    try:
        return int(value.strip())
    except ValueError:
        return default


def _parse_csv(value: str | None) -> List[str]:
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


@dataclass
class AppConfig:
    project_root: Path = PROJECT_ROOT
    data_dir: Path = PROJECT_ROOT / "data"
    web_public_data_dir: Path = PROJECT_ROOT / "web" / "public" / "data"
    web_dist_dir: Path = PROJECT_ROOT / "web" / "dist"
    topics_config_path: Path = PROJECT_ROOT / "config" / "topics.yaml"

    # General settings
    timezone: str = "Asia/Shanghai"
    daily_push_limit: int = 2
    daily_web_pool_limit: int = 24
    fetch_lookback_days: int = 7
    require_open_source: bool = True
    probe_project_pages: bool = True
    site_url: str = ""
    github_token: str = ""
    openalex_email: str = ""

    # LLM settings (OpenAI-compatible)
    llm_api_key: str = ""
    llm_base_url: str = "https://api.openai.com/v1"
    llm_model: str = "gpt-4o-mini"
    llm_session_id: str = ""
    llm_max_papers: int = 8
    llm_timeout: int = 45

    # Email notification settings
    enable_email_notify: bool = False
    smtp_host: str = ""
    smtp_port: int = 465
    smtp_use_ssl: bool = True
    smtp_user: str = ""
    smtp_pass: str = ""
    email_from: str = ""
    email_to: List[str] = field(default_factory=list)

    # Feishu notification settings (supports BOTH Custom Webhook AND Self-Built App Bot)
    enable_feishu_notify: bool = False
    feishu_webhook_url: str = ""
    feishu_webhook_secret: str = ""
    feishu_app_id: str = ""
    feishu_app_secret: str = ""
    feishu_chat_id: str = ""
    feishu_chat_name: str = ""
    feishu_open_base_url: str = "https://open.feishu.cn"

    # Local server settings
    local_server_host: str = "127.0.0.1"
    local_server_port: int = 8080

    # Loaded topics.yaml dict
    topics: Dict[str, Any] = field(default_factory=dict)

    @property
    def llm_enabled(self) -> bool:
        return bool(self.llm_api_key.strip())


def load_config(env_file: Path | None = None) -> AppConfig:
    target_env = env_file or (PROJECT_ROOT / ".env")
    if target_env.exists():
        load_dotenv(dotenv_path=target_env, override=False)

    topics_path = PROJECT_ROOT / "config" / "topics.yaml"
    topics_data: Dict[str, Any] = {}
    if topics_path.exists():
        with topics_path.open("r", encoding="utf-8") as f:
            topics_data = yaml.safe_load(f) or {}

    filtering_cfg = topics_data.get("filtering", {})
    default_require_os = bool(filtering_cfg.get("require_open_source", True))

    smtp_user = os.getenv("SMTP_USER", "").strip()
    email_from = os.getenv("EMAIL_FROM", "").strip() or smtp_user

    return AppConfig(
        project_root=PROJECT_ROOT,
        data_dir=PROJECT_ROOT / "data",
        web_public_data_dir=PROJECT_ROOT / "web" / "public" / "data",
        web_dist_dir=PROJECT_ROOT / "web" / "dist",
        topics_config_path=topics_path,
        timezone=os.getenv("APP_TIMEZONE", "Asia/Shanghai").strip() or "Asia/Shanghai",
        daily_push_limit=max(1, _parse_int(os.getenv("DAILY_PUSH_LIMIT"), 2)),
        daily_web_pool_limit=max(4, _parse_int(os.getenv("DAILY_WEB_POOL_LIMIT"), 24)),
        fetch_lookback_days=max(1, _parse_int(os.getenv("FETCH_LOOKBACK_DAYS"), 7)),
        require_open_source=_parse_bool(os.getenv("REQUIRE_OPEN_SOURCE"), default_require_os),
        probe_project_pages=_parse_bool(os.getenv("PROBE_PROJECT_PAGES"), True),
        site_url=os.getenv("SITE_URL", "").strip(),
        github_token=os.getenv("GITHUB_TOKEN", "").strip(),
        openalex_email=os.getenv("OPENALEX_EMAIL", "").strip(),
        llm_api_key=os.getenv("LLM_API_KEY", "").strip(),
        llm_base_url=(os.getenv("LLM_BASE_URL", "https://api.openai.com/v1").strip() or "https://api.openai.com/v1").rstrip("/"),
        llm_model=os.getenv("LLM_MODEL", "gpt-4o-mini").strip() or "gpt-4o-mini",
        llm_session_id=os.getenv("LLM_SESSION_ID", "").strip(),
        llm_max_papers=max(1, _parse_int(os.getenv("LLM_MAX_PAPERS"), 8)),
        llm_timeout=max(10, _parse_int(os.getenv("LLM_TIMEOUT"), 45)),
        enable_email_notify=_parse_bool(os.getenv("ENABLE_EMAIL_NOTIFY"), False),
        smtp_host=os.getenv("SMTP_HOST", "").strip(),
        smtp_port=_parse_int(os.getenv("SMTP_PORT"), 465),
        smtp_use_ssl=_parse_bool(os.getenv("SMTP_USE_SSL"), True),
        smtp_user=smtp_user,
        smtp_pass=os.getenv("SMTP_PASS", "").strip(),
        email_from=email_from,
        email_to=_parse_csv(os.getenv("EMAIL_TO")),
        enable_feishu_notify=_parse_bool(os.getenv("ENABLE_FEISHU_NOTIFY"), False),
        feishu_webhook_url=os.getenv("FEISHU_WEBHOOK_URL", "").strip(),
        feishu_webhook_secret=os.getenv("FEISHU_WEBHOOK_SECRET", "").strip(),
        feishu_app_id=os.getenv("FEISHU_APP_ID", "").strip(),
        feishu_app_secret=os.getenv("FEISHU_APP_SECRET", "").strip(),
        feishu_chat_id=os.getenv("FEISHU_CHAT_ID", "").strip(),
        feishu_chat_name=os.getenv("FEISHU_CHAT_NAME", "").strip(),
        feishu_open_base_url=(
            os.getenv("FEISHU_OPEN_BASE_URL", "https://open.feishu.cn").strip() or "https://open.feishu.cn"
        ).rstrip("/"),
        local_server_host=os.getenv("LOCAL_SERVER_HOST", "127.0.0.1").strip() or "127.0.0.1",
        local_server_port=_parse_int(os.getenv("LOCAL_SERVER_PORT"), 8080),
        topics=topics_data,
    )
