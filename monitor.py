import time
import platform
import subprocess
import urllib.request
import urllib.parse

# List of servers or IP addresses to monitor
TARGETS = ["8.8.8.8", "1.1.1.1", "google.com"]
CHECK_INTERVAL = 60  # seconds

# Telegram Bot credentials (optional - leave empty for console-only logging)
TELEGRAM_BOT_TOKEN = ""
TELEGRAM_CHAT_ID = ""

def is_host_up(host):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "1", host]
    result = subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return result.returncode == 0

def send_telegram_alert(message):
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        return
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = urllib.parse.urlencode({"chat_id": TELEGRAM_CHAT_ID, "text": message}).encode()
    urllib.request.urlopen(url, data=data, timeout=10)

if __name__ == "__main__":
    print(f"Monitoring {len(TARGETS)} targets every {CHECK_INTERVAL}s...")
    while True:
        for host in TARGETS:
            if not is_host_up(host):
                alert = f"[ALERT] Host unreachable: {host}"
                print(alert)
                send_telegram_alert(alert)
            else:
                print(f"[OK] {host} is reachable")
        time.sleep(CHECK_INTERVAL)
