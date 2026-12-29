import json
import os
import time
import urllib.error
import urllib.request

ENDPOINT = os.environ["WEBGRIND_ENDPOINT"]
TOKEN = os.environ["WEBGRIND_TOKEN"]
INTERVAL = float(os.getenv("INTERVAL_SECONDS", "4.2"))
MAX_REQUESTS = int(os.getenv("MAX_REQUESTS", "100"))

payload = {
    "type": "new year",
    "to": "",
    "tab": os.getenv("WEBGRIND_TAB", "my8qgbq39seby60out"),
    "suspect": False,
}

if not ENDPOINT.startswith("https://"):
    raise SystemExit("WEBGRIND_ENDPOINT must use HTTPS.")
if not TOKEN:
    raise SystemExit("WEBGRIND_TOKEN is empty.")
if INTERVAL < 4:
    raise SystemExit("Interval must be at least 4 seconds.")
if not 1 <= MAX_REQUESTS <= 500:
    raise SystemExit("MAX_REQUESTS must be between 1 and 500.")

body = json.dumps(payload).encode("utf-8")

for number in range(1, MAX_REQUESTS + 1):
    request = urllib.request.Request(
        ENDPOINT,
        data=body,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            result = response.read(1000).decode("utf-8", errors="replace")
            print(f"Request {number}/{MAX_REQUESTS}: HTTP {response.status}")
            if result:
                print(result)
    except urllib.error.HTTPError as error:
        print(f"Request {number}/{MAX_REQUESTS}: HTTP {error.code}")
        print(error.read(1000).decode("utf-8", errors="replace"))
        raise SystemExit("Server rejected the request; stopping.")
    except urllib.error.URLError as error:
        raise SystemExit(f"Could not reach WebGrind: {error}")

    if number < MAX_REQUESTS:
        time.sleep(INTERVAL)

print("Finished the requested batch.")
