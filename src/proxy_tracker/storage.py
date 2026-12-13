import json

from . import config


def save(payload: dict) -> None:
    config.DATA_DIR.mkdir(parents=True, exist_ok=True)
    config.TXT_DIR.mkdir(parents=True, exist_ok=True)

    with open(config.JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    proxies = payload["proxies"]
    for proto in config.SOURCES:
        lines = [p["address"] for p in proxies if p["protocol"] == proto]
        (config.TXT_DIR / f"{proto}.txt").write_text("\n".join(lines) + ("\n" if lines else ""))

    all_lines = [f"{p['protocol']}://{p['address']}" for p in proxies]
    (config.TXT_DIR / "all.txt").write_text("\n".join(all_lines) + ("\n" if all_lines else ""))
