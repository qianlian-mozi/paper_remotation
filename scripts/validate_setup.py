"""Validate configuration YAML, GitHub Actions workflow syntax, and generated data integrity."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    errors = 0

    # 1. Validate topics.yaml
    topics_path = ROOT / "config" / "topics.yaml"
    try:
        topics = yaml.safe_load(topics_path.read_text(encoding="utf-8"))
        assert isinstance(topics, dict) and "sources" in topics and "venues" in topics
        print(f"[OK] {topics_path.relative_to(ROOT)} 语法与结构校验通过")
    except Exception as exc:
        print(f"[FAIL] topics.yaml 校验失败: {exc}")
        errors += 1

    # 2. Validate GitHub Actions workflow YAML
    wf_path = ROOT / ".github" / "workflows" / "daily-paper-radar.yml"
    try:
        wf = yaml.safe_load(wf_path.read_text(encoding="utf-8"))
        # Note: PyYAML parses bare `on` key as True in YAML 1.1
        triggers = wf.get("on") or wf.get(True)
        assert isinstance(triggers, dict), "missing workflow triggers"
        assert "schedule" in triggers and "workflow_dispatch" in triggers
        print(f"[OK] {wf_path.relative_to(ROOT)} 语法、定时触发与手动触发校验通过")
    except Exception as exc:
        print(f"[FAIL] GitHub Actions 工作流校验失败: {exc}")
        errors += 1

    # 3. Validate latest.json, daily_brief.md and web/public/data/
    for rel in ("data/daily_brief.md", "web/public/data/daily_brief.md"):
        bp = ROOT / rel
        if bp.exists() and len(bp.read_text(encoding="utf-8").strip()) > 100:
            print(f"[OK] {rel} 每日精读简报（供 ChatGPT Dot 与快速阅读）已就绪")
        else:
            print(f"[WARN] {rel} 尚未生成，请先运行 `python -m backend.cli fetch`")

    for rel in ("data/latest.json", "web/public/data/latest.json"):
        p = ROOT / rel
        if not p.exists():
            print(f"[WARN] {rel} 尚未生成，请先运行 `python -m backend.cli fetch`")
            continue
        try:
            payload = json.loads(p.read_text(encoding="utf-8"))
            picks = payload.get("daily_picks") or []
            more = payload.get("more_papers") or []
            assert len(picks) > 0, "daily_picks is empty"
            for paper in picks + more:
                for field in ("id", "title", "authors", "published_date", "abstract", "url", "code_url"):
                    assert paper.get(field) not in (None, ""), f"paper {paper.get('id')} missing {field}"
            print(f"[OK] {rel} 数据完整（精选 {len(picks)} 篇 + 候补 {len(more)} 篇，均含开源链接）")
        except Exception as exc:
            print(f"[FAIL] {rel} 校验失败: {exc}")
            errors += 1

    # 4. Validate built Vite dist relative paths
    dist_index = ROOT / "web" / "dist" / "index.html"
    if dist_index.exists():
        html = dist_index.read_text(encoding="utf-8")
        if 'src="./assets/' in html and 'href="./assets/' in html:
            print("[OK] web/dist/index.html 静态资源均为相对路径（兼容本地与 GitHub Pages）")
        else:
            print("[FAIL] web/dist/index.html 存在非相对路径资源引用")
            errors += 1
    else:
        print("[WARN] web/dist/index.html 尚未构建，请运行 `cd web && npm run build`")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
