# Network Uptime Monitor

A lightweight Python script that continuously monitors server or IP availability using ICMP ping and sends optional Telegram alerts when a host becomes unreachable.

## Features
- Cross-platform support (Windows & Linux)
- Configurable target list and check interval
- Optional Telegram Bot alert integration
- Zero external dependencies (uses Python standard library only)

## Usage
1. Edit `TARGETS` and `CHECK_INTERVAL` in `monitor.py`.
2. (Optional) Add your `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`.
3. Run the script:
```bash
python monitor.py
