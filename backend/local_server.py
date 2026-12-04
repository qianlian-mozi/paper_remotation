from __future__ import annotations

import json
import logging
import mimetypes
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, Type
from urllib.parse import urlparse

from backend.config import AppConfig
from backend.pipeline import fetch_more_papers_on_demand, run_fetch_pipeline

logger = logging.getLogger(__name__)


def _make_handler(config: AppConfig, static_dir: Path) -> Type[SimpleHTTPRequestHandler]:
    class AvatarPulseHandler(SimpleHTTPRequestHandler):
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            super().__init__(*args, directory=str(static_dir), **kwargs)

        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            logger.info("%s - %s", self.address_string(), format % args)

        def _send_cors_headers(self) -> None:
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type")

        def _send_json(self, payload: Dict[str, Any], status: int = HTTPStatus.OK) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self._send_cors_headers()
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_OPTIONS(self) -> None:
            self.send_response(HTTPStatus.NO_CONTENT)
            self._send_cors_headers()
            self.end_headers()

        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path

            if path == "/api/health":
                self._send_json(
                    {
                        "ok": True,
                        "mode": "local_python_engine",
                        "llm_enabled": config.llm_enabled,
                        "require_open_source": config.require_open_source,
                        "daily_push_limit": config.daily_push_limit,
                    }
                )
                return

            # Always serve fresh JSON directly from data/ when requesting /data/*
            if path.startswith("/data/"):
                rel = path[len("/data/") :].lstrip("/")
                target = (config.data_dir / rel).resolve()
                try:
                    target.relative_to(config.data_dir.resolve())
                except ValueError:
                    self.send_error(HTTPStatus.FORBIDDEN, "Invalid data path")
                    return
                if target.is_file():
                    content = target.read_bytes()
                    ctype, _ = mimetypes.guess_type(str(target))
                    self.send_response(HTTPStatus.OK)
                    self._send_cors_headers()
                    self.send_header("Content-Type", ctype or "application/json; charset=utf-8")
                    self.send_header("Cache-Control", "no-cache")
                    self.send_header("Content-Length", str(len(content)))
                    self.end_headers()
                    self.wfile.write(content)
                    return

            super().do_GET()

        def do_POST(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path

            content_len = int(self.headers.get("Content-Length") or 0)
            raw_body = self.rfile.read(content_len) if content_len > 0 else b"{}"
            try:
                body = json.loads(raw_body.decode("utf-8"))
                if not isinstance(body, dict):
                    body = {}
            except ValueError:
                self._send_json({"ok": False, "error": "Invalid JSON body"}, status=HTTPStatus.BAD_REQUEST)
                return

            if path == "/api/fetch-more":
                try:
                    papers, meta = fetch_more_papers_on_demand(
                        config=config,
                        keyword=str(body.get("keyword") or ""),
                        venue_only=bool(body.get("venue_only", False)),
                        lookback_days=int(body.get("lookback_days", 180)),
                        limit=int(body.get("limit", 8)),
                        offset=int(body.get("offset", 0)),
                        exclude_ids=list(body.get("exclude_ids") or []),
                        use_llm=bool(body.get("use_llm", False)),
                    )
                    self._send_json({"ok": True, "papers": papers, "meta": meta})
                except Exception as exc:
                    logger.exception("On-demand fetch-more failed")
                    self._send_json({"ok": False, "error": str(exc)}, status=HTTPStatus.INTERNAL_SERVER_ERROR)
                return

            if path == "/api/refresh-daily":
                try:
                    dataset = run_fetch_pipeline(config=config, save=True)
                    self._send_json({"ok": True, "dataset": dataset})
                except Exception as exc:
                    logger.exception("On-demand refresh-daily failed")
                    self._send_json({"ok": False, "error": str(exc)}, status=HTTPStatus.INTERNAL_SERVER_ERROR)
                return

            self._send_json({"ok": False, "error": f"Unknown API route: {path}"}, status=HTTPStatus.NOT_FOUND)

    return AvatarPulseHandler


def start_local_server(config: AppConfig, host: str | None = None, port: int | None = None) -> None:
    bind_host = host or config.local_server_host
    bind_port = port or config.local_server_port
    static_dir = config.web_dist_dir if config.web_dist_dir.exists() else (config.project_root / "web")

    handler_cls = _make_handler(config, static_dir)
    server = ThreadingHTTPServer((bind_host, bind_port), handler_cls)
    logger.info("==============================================================")
    logger.info("AvatarPulse 本地展示与实时抓取服务已启动:")
    logger.info("  页面访问地址: http://%s:%d/", bind_host, bind_port)
    logger.info("  静态资源目录: %s", static_dir)
    logger.info("  按需抓论文 API: POST http://%s:%d/api/fetch-more", bind_host, bind_port)
    logger.info("==============================================================")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        logger.info("正在关闭本地服务...")
    finally:
        server.server_close()
