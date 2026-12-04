from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

from backend.config import load_config
from backend.local_server import start_local_server
from backend.notifier.dispatcher import dispatch_notifications
from backend.notifier.feishu_notifier import list_feishu_bot_chats
from backend.pipeline import run_fetch_pipeline
from backend.storage import load_latest_dataset


def _setup_logging(verbose: bool = False) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
        datefmt="%H:%M:%S",
    )


def _cmd_fetch(args: argparse.Namespace) -> int:
    config = load_config(Path(args.env) if args.env else None)
    dataset = run_fetch_pipeline(config=config, save=True, date_str=args.date)
    picks = dataset.get("daily_picks") or []
    more = dataset.get("more_papers") or []
    stats = dataset.get("stats") or {}
    print("\n=== 抓取与筛选完成 ===")
    print(f"日期: {dataset.get('date')} | 回溯窗口: {stats.get('lookback_days_used')} 天")
    print(
        f"原始抓取: arXiv {stats.get('raw_arxiv_count', 0)} + HF {stats.get('raw_hf_count', 0)} "
        f"-> 领域命中 {stats.get('domain_matched_count', 0)} "
        f"-> 开源合规 {stats.get('open_source_eligible_count', 0)}"
    )
    print(f"今日精选 Top {len(picks)} + Web 候补池 {len(more)} 篇（顶会/顶刊 {stats.get('top_venue_count', 0)} 篇）")
    for idx, p in enumerate(picks, start=1):
        venue = p.get("venue") or "arXiv"
        print(f"  [{idx}] ({venue} | 分数 {p.get('total_score')}) {p.get('title_zh') or p.get('title')}")
        print(f"      Code: {p.get('code_url')} | Paper: {p.get('url')}")
    return 0


def _cmd_notify(args: argparse.Namespace) -> int:
    config = load_config(Path(args.env) if args.env else None)
    results = dispatch_notifications(
        config=config,
        channels=args.channel,
        force=args.force,
        dry_run=args.dry_run,
    )
    print("\n=== 推送执行结果 ===")
    print(json.dumps(results, ensure_ascii=False, indent=2))

    # Return non-zero only when at least one attempted channel explicitly failed
    has_failure = any(v.get("status") == "failed" for v in results.values() if isinstance(v, dict))
    return 1 if has_failure else 0


def _cmd_run(args: argparse.Namespace) -> int:
    config = load_config(Path(args.env) if args.env else None)
    dataset = run_fetch_pipeline(config=config, save=True, date_str=args.date)
    if args.skip_notify:
        print("已按参数 --skip-notify 跳过消息推送。")
        return 0
    results = dispatch_notifications(
        config=config,
        dataset=dataset,
        channels=args.channel,
        force=args.force_notify,
        dry_run=args.dry_run_notify,
    )
    print("\n=== 推送执行结果 ===")
    print(json.dumps(results, ensure_ascii=False, indent=2))
    has_failure = any(v.get("status") == "failed" for v in results.values() if isinstance(v, dict))
    return 1 if has_failure else 0


def _cmd_serve(args: argparse.Namespace) -> int:
    config = load_config(Path(args.env) if args.env else None)
    start_local_server(config=config, host=args.host, port=args.port)
    return 0


def _cmd_feishu_chats(args: argparse.Namespace) -> int:
    config = load_config(Path(args.env) if args.env else None)
    chats, err = list_feishu_bot_chats(config)
    if err:
        print(f"[ERROR] {err}")
        return 1
    if not chats:
        print("该飞书应用机器人当前未加入任何群聊。")
        return 0
    print(f"=== 飞书机器人已加入的群聊（共 {len(chats)} 个）===")
    for idx, c in enumerate(chats, start=1):
        print(f"  [{idx}] {c['name']}  |  chat_id: {c['chat_id']}")
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    config = load_config(Path(args.env) if args.env else None)
    print("=== AvatarPulse 配置与数据自检 ===")
    print(f"配置文件 topics.yaml: {'OK' if config.topics else 'MISSING'}")
    print(f"每日推送篇数上限: {config.daily_push_limit} | Web 候选池上限: {config.daily_web_pool_limit}")
    print(f"严格要求开源代码: {config.require_open_source}")
    print(f"LLM 精读摘要: {'已配置 (' + config.llm_model + ')' if config.llm_enabled else '未配置（自动使用规则摘要降级）'}")
    print(
        f"邮件推送: {'已启用 -> ' + ','.join(config.email_to) if config.enable_email_notify else '未启用'}"
    )
    print(
        f"飞书推送: {'已启用' if config.enable_feishu_notify else '未启用'}"
    )
    latest = load_latest_dataset(config)
    if latest:
        picks = latest.get("daily_picks") or []
        more = latest.get("more_papers") or []
        print(f"本地数据 latest.json: OK (日期 {latest.get('date')} | 精选 {len(picks)} 篇 + 候补 {len(more)} 篇)")
    else:
        print("本地数据 latest.json: 尚未生成（请运行 `python -m backend.cli fetch`）")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="avatarpulse",
        description="AvatarPulse - 3D Animatable Avatar 每日开源顶会论文抓取、展示与推送工具",
    )
    parser.add_argument("--env", default="", help="指定 .env 文件路径（默认项目根目录 .env）")
    parser.add_argument("-v", "--verbose", action="store_true", help="输出调试日志")

    sub = parser.add_subparsers(dest="command", required=True)

    p_fetch = sub.add_parser("fetch", help="抓取、筛选、生成中文摘要并更新本地与前端静态数据")
    p_fetch.add_argument("--date", default=None, help="指定归档日期 YYYY-MM-DD（默认当日）")
    p_fetch.set_defaults(func=_cmd_fetch)

    p_notify = sub.add_parser("notify", help="按日推送精选论文至邮件/飞书（带去重与幂等保护）")
    p_notify.add_argument("--channel", choices=["all", "email", "feishu"], default="all")
    p_notify.add_argument("--force", action="store_true", help="忽略去重记录强制发送（用于调试）")
    p_notify.add_argument("--dry-run", action="store_true", help="仅渲染与校验，不实际发送外部请求")
    p_notify.set_defaults(func=_cmd_notify)

    p_run = sub.add_parser("run", help="一键执行抓取筛选并触发推送")
    p_run.add_argument("--date", default=None, help="指定归档日期 YYYY-MM-DD")
    p_run.add_argument("--channel", choices=["all", "email", "feishu"], default="all")
    p_run.add_argument("--skip-notify", action="store_true", help="只抓取更新数据，不发通知")
    p_run.add_argument("--force-notify", action="store_true", help="强制推送")
    p_run.add_argument("--dry-run-notify", action="store_true", help="推送演练模式")
    p_run.set_defaults(func=_cmd_run)

    p_serve = sub.add_parser("serve", help="启动本地展示服务（托管静态页 + 提供 /api/fetch-more 实时抓论文接口）")
    p_serve.add_argument("--host", default=None, help="监听地址（默认 127.0.0.1）")
    p_serve.add_argument("--port", type=int, default=None, help="监听端口（默认 8080）")
    p_serve.set_defaults(func=_cmd_serve)

    p_val = sub.add_parser("validate", help="检查配置与本地数据状态")
    p_val.set_defaults(func=_cmd_validate)

    p_fchats = sub.add_parser("feishu-chats", help="列出飞书自建应用机器人已加入的群聊及 chat_id")
    p_fchats.set_defaults(func=_cmd_feishu_chats)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    _setup_logging(verbose=args.verbose)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
