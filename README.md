# Proxy Auto Tracker

![Daily Proxy Update](https://github.com/fairuzardion/Active_Proxies_Daily/actions/workflows/daily-proxy.yml/badge.svg)

A list of **active** public proxies, updated automatically every day at **20:00 WIB (13:00 UTC)** via GitHub Actions.

On each run, the workflow collects proxies from several public sources, tests them one by one, and keeps only the ones that actually work, sorted from fastest to slowest.

## Download lists

| Protocol | Raw link |
|---|---|
| HTTP | [`http.txt`](https://raw.githubusercontent.com/fairuzardion/Active_Proxies_Daily/main/data/proxies/http.txt) |
| SOCKS4 | [`socks4.txt`](https://raw.githubusercontent.com/fairuzardion/Active_Proxies_Daily/main/data/proxies/socks4.txt) |
| SOCKS5 | [`socks5.txt`](https://raw.githubusercontent.com/fairuzardion/Active_Proxies_Daily/main/data/proxies/socks5.txt) |
| All (`protocol://ip:port`) | [`all.txt`](https://raw.githubusercontent.com/fairuzardion/Active_Proxies_Daily/main/data/proxies/all.txt) |
| Full JSON with latency | [`proxies.json`](https://raw.githubusercontent.com/fairuzardion/Active_Proxies_Daily/main/data/proxies.json) |

Example using the terminal:

```bash
curl -s https://raw.githubusercontent.com/fairuzardion/Active_Proxies_Daily/main/data/proxies/http.txt
```

## Data format

`data/proxies.json`:

```json
{
  "last_updated": "2026-12-14T13:00:00+00:00",
  "tested": 9000,
  "alive": 120,
  "by_protocol": { "http": 50, "socks4": 30, "socks5": 40 },
  "proxies": [
    { "protocol": "http", "address": "1.2.3.4:8080", "latency_ms": 450 }
  ]
}
```

## How it works

1. Fetch proxy lists from public sources (TheSpeedX and monosans).
2. Remove duplicates and invalid entries.
3. Test each proxy against `api.ipify.org` over HTTPS using 300 parallel threads.
4. Save the working ones to `data/`, sorted by lowest latency.
5. Auto-commit, so the list stays fresh every day.

## Repository structure

```
.
├── .github/workflows/daily-proxy.yml   # schedule + workflow
├── src/proxy_tracker/
│   ├── config.py                       # sources, timeout, thread count
│   ├── sources.py                      # fetch & parse proxy lists
│   ├── checker.py                      # parallel proxy testing
│   ├── storage.py                      # write JSON & txt files
│   └── __main__.py                     # entry point
├── data/
│   ├── proxies.json                    # active proxies + latency
│   └── proxies/                        # http / socks4 / socks5 / all .txt
└── requirements.txt
```

## Run it yourself

```bash
pip install -r requirements.txt
PYTHONPATH=src python -m proxy_tracker
```

Settings live in `src/proxy_tracker/config.py` (`SOURCES`, `CHECK_TIMEOUT`, `MAX_WORKERS`, `MAX_CANDIDATES`, `TEST_URL`).

The run time is set by the `cron` expression in the workflow (UTC; WIB = UTC+7, so `0 13 * * *` = 20:00 WIB).

## Notes

- These are free proxies from public sources: **unstable and untrusted**. Do not use them for logins, payments, or any sensitive data.
- Proxies can die at any time, which is why the list is fully replaced every day.
- Results reflect conditions at the time the workflow ran, so they may differ from your location.

## Disclaimer

This repository is for educational and research purposes only. Use of any proxy is entirely at your own responsibility.
