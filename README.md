# Proxy Auto Tracker

Otomatis ngumpulin proxy publik (http / socks4 / socks5), ngetes mana yang aktif,
dan nyimpen hasilnya tiap hari jam **20:00 WIB** lewat GitHub Actions + auto-commit.

Free proxy itu ga stabil dan ga terpercaya, jangan dipakai buat login atau data sensitif.

## Struktur

```
.
├── .github/workflows/daily-proxy.yml   # jadwal + workflow
├── src/proxy_tracker/
│   ├── config.py                       # sumber, timeout, jumlah thread
│   ├── sources.py                      # ambil & parse list proxy
│   ├── checker.py                      # tes proxy paralel
│   ├── storage.py                      # tulis JSON & txt
│   └── __main__.py                     # entry point
├── data/proxies.json                   # proxy aktif (lengkap + latency)
├── data/proxies/                       # http.txt socks4.txt socks5.txt all.txt
├── requirements.txt
└── README.md
```

## Setup

1. Buat repo baru di GitHub (jangan fork), push semua isi folder ini ke `main`.
2. **Settings → Actions → General → Workflow permissions** → pilih **Read and write** → Save.
3. Tab **Actions** → **Daily Proxy Update** → **Run workflow** buat tes pertama (bisa makan beberapa menit).

Setelah itu jalan sendiri tiap jam 20:00 WIB (cron `0 13 * * *`, UTC).

## Jalanin lokal

```bash
pip install -r requirements.txt
PYTHONPATH=src python -m proxy_tracker
```

## Konfigurasi

Edit `src/proxy_tracker/config.py`: `SOURCES`, `CHECK_TIMEOUT`, `MAX_WORKERS`, `MAX_CANDIDATES`, `TEST_URL`.
