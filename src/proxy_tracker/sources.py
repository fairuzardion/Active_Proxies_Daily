import re

import requests

from . import config

PROXY_RE = re.compile(r"(\d{1,3}(?:\.\d{1,3}){3}):(\d{2,5})")


def _valid(ip: str, port: str) -> bool:
    return all(0 <= int(o) <= 255 for o in ip.split(".")) and 1 <= int(port) <= 65535


def parse(text: str) -> set[str]:
    found = set()
    for ip, port in PROXY_RE.findall(text):
        if _valid(ip, port):
            found.add(f"{ip}:{port}")
    return found


def collect() -> list[tuple[str, str]]:
    """Return list unik (protocol, 'ip:port') dari semua sumber."""
    result: set[tuple[str, str]] = set()
    for proto, urls in config.SOURCES.items():
        for url in urls:
            try:
                r = requests.get(url, timeout=config.FETCH_TIMEOUT)
                r.raise_for_status()
                addrs = parse(r.text)
                print(f"[{proto}] {len(addrs):>6} dari {url}")
                result.update((proto, a) for a in addrs)
            except requests.RequestException as e:
                print(f"[{proto}] gagal fetch {url}: {e}")
    return sorted(result)
