from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
JSON_FILE = DATA_DIR / "proxies.json"
TXT_DIR = DATA_DIR / "proxies"

# Sumber list proxy publik (raw text, satu proxy per baris: ip:port)
SOURCES = {
    "http": [
        "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
        "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt",
    ],
    "socks4": [
        "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks4.txt",
        "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks4.txt",
    ],
    "socks5": [
        "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks5.txt",
        "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks5.txt",
    ],
}

TEST_URL = "https://api.ipify.org?format=json"
CHECK_TIMEOUT = 8        # detik per proxy
MAX_WORKERS = 300        # thread paralel
MAX_CANDIDATES = 9000    # batas proxy yang dites per run (di-sample acak)
FETCH_TIMEOUT = 30
