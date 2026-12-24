import argparse
import json
import time
from urllib.request import Request, urlopen


def send_log_to_loki(loki_url: str, message: str, level: str = "info") -> None:
    payload = {
        "streams": [{
            "stream": {"app": "vpe05", "level": level},
            "values": [[str(time.time_ns()), message]],
        }],
    }
    request = Request(
        f"{loki_url.rstrip('/')}/loki/api/v1/push",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=10) as response:
        if response.status != 204:
            raise RuntimeError(f"Loki returned HTTP {response.status}, expected 204")


def main() -> None:
    parser = argparse.ArgumentParser(description="Send a test event to Loki.")
    parser.add_argument("--loki-url", default="http://127.0.0.1:3100")
    parser.add_argument("--level", choices=("info", "warn", "error"), default="info")
    parser.add_argument("message", nargs="?", default="VPe05 test application event")
    args = parser.parse_args()
    send_log_to_loki(args.loki_url, args.message, args.level)
    print(f"Loki accepted [{args.level}] {args.message}")


if __name__ == "__main__":
    main()
