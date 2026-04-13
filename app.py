import time
import yaml

from utils.ping import ping_host
from utils.http_check import check_http
from utils.alert import send_alert
from utils.logger import log


def load_config():
    with open("config.yaml", "r") as f:
        return yaml.safe_load(f)


def run_monitor():
    config = load_config()

    targets = config["targets"]
    interval = config["interval"]
    alert_enable = config["alert"]["enable"]

    while True:
        for target in targets:
            name = target["name"]
            t_type = target["type"]

            if t_type == "ping":
                success, msg = ping_host(target["host"])

            elif t_type == "http":
                success, msg = check_http(target["url"])

            else:
                continue

            if success:
                log(f"[OK] {name} - {msg}")
            else:
                log(f"[FAIL] {name} - {msg}")
                if alert_enable:
                    send_alert(f"{name} is DOWN!")

        time.sleep(interval)


if __name__ == "__main__":
    run_monitor()