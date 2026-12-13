import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

from . import config

SCHEME = {"http": "http", "socks4": "socks4", "socks5": "socks5h"}


def check(proto: str, addr: str) -> dict | None:
    """Tes satu proxy. Return info kalau aktif, None kalau mati."""
    url = f"{SCHEME[proto]}://{addr}"
    start = time.monotonic()
    try:
        r = requests.get(
            config.TEST_URL,
            proxies={"http": url, "https": url},
            timeout=config.CHECK_TIMEOUT,
        )
        if r.status_code == 200 and "ip" in r.json():
            return {
                "protocol": proto,
                "address": addr,
                "latency_ms": int((time.monotonic() - start) * 1000),
            }
    except Exception:
        pass
    return None


def check_all(candidates: list[tuple[str, str]]) -> list[dict]:
    alive = []
    with ThreadPoolExecutor(max_workers=config.MAX_WORKERS) as pool:
        futures = [pool.submit(check, p, a) for p, a in candidates]
        for i, fut in enumerate(as_completed(futures), 1):
            res = fut.result()
            if res:
                alive.append(res)
            if i % 1000 == 0:
                print(f"  dicek {i}/{len(futures)}, aktif: {len(alive)}")
    return sorted(alive, key=lambda x: x["latency_ms"])
