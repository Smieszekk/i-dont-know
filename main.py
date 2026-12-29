import json
import os
import time
import urllib.error
import urllib.request

# Endpoint and tab ID observed in the user's WebGrind request.
# The trycloudflare hostname may change or expire.
ENDPOINT = (
    "https://mustang-homeless-journalism-connection.trycloudflare.com"
    "/web/post/UCz9li2hCp-aE1notlZcb94Q"
)
TAB_ID = "my8qgbq39seby60out"
TOKEN = os.environ["WEBGRIND_TOKEN"]

# Stop just before the GitHub-hosted job's 6-hour ceiling, so the script
# has a chance to exit cleanly before the workflow timeout.
RUN_SECONDS = 5 * 60 * 60 + 59 * 60
INTERVAL_SECONDS = 4.2

if not TOKEN:
    raise SystemExit("WEBGRIND_TOKEN is empty.")

payload = {
    "type": "new year",
    "to": "",
    "tab": TAB_ID,
    "suspect": False,
}
body = json.dumps(payload).encode("utf-8")
deadline = time.monotonic() + RUN_SECONDS
count = 0

print("Starting bounded WebGrind run (up to 5h 59m).")

while time.monotonic() < deadline:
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
            count += 1
            print(f"Request {count}: HTTP {response.status}")
    except urllib.error.HTTPError as error:
        print(f"Server returned HTTP {error.code}; stopping.")
        print(error.read(1000).decode("utf-8", errors="replace"))
        raise SystemExit(1)
    except urllib.error.URLError as error:
        raise SystemExit(f"Could not reach WebGrind: {error}")

    remaining = deadline - time.monotonic()
    if remaining > 0:
        time.sleep(min(INTERVAL_SECONDS, remaining))

print(f"Finished. Total successful requests: {count}")
