"""Safely sync local .env values to GitHub Actions Secrets & Variables via `gh` CLI."""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parent.parent

SECRET_KEYS = [
    "LLM_API_KEY",
    "SMTP_USER",
    "SMTP_PASS",
    "EMAIL_FROM",
    "EMAIL_TO",
    "FEISHU_WEBHOOK_URL",
    "FEISHU_WEBHOOK_SECRET",
    "FEISHU_APP_ID",
    "FEISHU_APP_SECRET",
    "FEISHU_CHAT_ID",
    "FEISHU_CHAT_NAME",
]

VARIABLE_KEYS = [
    "APP_TIMEZONE",
    "DAILY_PUSH_LIMIT",
    "DAILY_WEB_POOL_LIMIT",
    "FETCH_LOOKBACK_DAYS",
    "REQUIRE_OPEN_SOURCE",
    "PROBE_PROJECT_PAGES",
    "SITE_URL",
    "OPENALEX_EMAIL",
    "LLM_BASE_URL",
    "LLM_MODEL",
    "LLM_SESSION_ID",
    "LLM_MAX_PAPERS",
    "ENABLE_EMAIL_NOTIFY",
    "SMTP_HOST",
    "SMTP_PORT",
    "SMTP_USE_SSL",
    "ENABLE_FEISHU_NOTIFY",
]


def _find_gh() -> str:
    found = shutil.which("gh")
    if found:
        return found
    for candidate in (
        Path(r"C:\Program Files\GitHub CLI\gh.exe"),
        Path.home() / r"AppData\Local\Programs\GitHub CLI\gh.exe",
    ):
        if candidate.exists():
            return str(candidate)
    return ""


def main() -> int:
    gh = _find_gh()
    if not gh:
        print("[ERROR] 未找到 GitHub CLI (gh)，请先安装并登录 `gh auth login`。")
        return 1

    env_path = ROOT / ".env"
    if not env_path.exists():
        print("[ERROR] 未找到本地 .env 文件。")
        return 1

    vals = dotenv_values(env_path)
    synced_secrets = 0
    synced_vars = 0

    for key in SECRET_KEYS:
        val = (vals.get(key) or "").strip()
        if not val:
            continue
        proc = subprocess.run(
            [gh, "secret", "set", key],
            input=val,
            text=True,
            capture_output=True,
            cwd=str(ROOT),
        )
        if proc.returncode == 0:
            print(f"[OK] Secret synced: {key}")
            synced_secrets += 1
        else:
            print(f"[FAIL] Secret {key}: {proc.stderr.strip()}")
            return 1

    for key in VARIABLE_KEYS:
        val = (vals.get(key) or "").strip()
        if not val or "<your-github-username>" in val:
            continue
        proc = subprocess.run(
            [gh, "variable", "set", key, "--body", val],
            text=True,
            capture_output=True,
            cwd=str(ROOT),
        )
        if proc.returncode == 0:
            print(f"[OK] Variable synced: {key} = {val}")
            synced_vars += 1
        else:
            print(f"[FAIL] Variable {key}: {proc.stderr.strip()}")
            return 1

    print(f"\n同步完成：Secrets {synced_secrets} 项，Variables {synced_vars} 项。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
