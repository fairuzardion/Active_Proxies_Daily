import random
from datetime import datetime, timezone

from . import checker, config, sources, storage


def main() -> None:
    candidates = sources.collect()
    print(f"Total kandidat unik: {len(candidates)}")

    if len(candidates) > config.MAX_CANDIDATES:
        candidates = random.sample(candidates, config.MAX_CANDIDATES)
        print(f"Di-sample jadi {len(candidates)} kandidat")

    alive = checker.check_all(candidates)

    counts = {p: sum(1 for x in alive if x["protocol"] == p) for p in config.SOURCES}
    storage.save({
        "last_updated": datetime.now(timezone.utc).isoformat(),
        "tested": len(candidates),
        "alive": len(alive),
        "by_protocol": counts,
        "proxies": alive,
    })
    print(f"Selesai: {len(alive)} proxy aktif dari {len(candidates)} dites {counts}")


if __name__ == "__main__":
    main()
