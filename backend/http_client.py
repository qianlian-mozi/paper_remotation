from __future__ import annotations

import threading
import urllib.request
from typing import Dict

import requests

_LOCAL_SESSION = threading.local()


def _normalized_system_proxies() -> Dict[str, str]:
    """
    Normalize Windows registry proxy entries like {'https': 'https://127.0.0.1:7897'}.
    urllib3 v2 treats 'https://' proxy URLs as TLS-to-proxy, which fails on standard local
    HTTP proxies (Clash / Mihomo / v2rayN) listening on localhost/127.0.0.1.
    """
    raw = urllib.request.getproxies()
    fixed: Dict[str, str] = {}
    for scheme, proxy_url in raw.items():
        if not proxy_url:
            continue
        lower = proxy_url.lower()
        if scheme == "https" and (
            lower.startswith("https://127.0.0.1")
            or lower.startswith("https://localhost")
            or lower.startswith("https://[::1]")
        ):
            fixed[scheme] = "http://" + proxy_url[len("https://") :]
        else:
            fixed[scheme] = proxy_url
    return fixed


def get_http_session() -> requests.Session:
    """Return a thread-local requests.Session with Windows local-proxy normalization."""
    session = getattr(_LOCAL_SESSION, "session", None)
    if session is None:
        session = requests.Session()
        proxies = _normalized_system_proxies()
        if proxies:
            session.trust_env = False
            session.proxies.update(proxies)
        _LOCAL_SESSION.session = session
    return session
