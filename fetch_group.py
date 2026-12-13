import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

GROUP_ID = "grp_0b78cf5a-d558-44f4-b03c-1ce77d703ea9"
API_URL = f"https://api.vrchat.cloud/api/1/groups/{GROUP_ID}"

def main():
    auth = os.environ.get("VRCHAT_AUTH_COOKIE", "").strip()
    user_agent = os.environ.get(
        "VRCHAT_USER_AGENT",
        "MelpumGroupCounter/1.0 (contact: replace-with-your-github-username)"
    ).strip()

    if not auth:
        raise RuntimeError("Missing GitHub Actions secret: VRCHAT_AUTH_COOKIE")
    if "replace-with-your-github-username" in user_agent:
        print("WARNING: Set VRCHAT_USER_AGENT to identify your app/contact.", file=sys.stderr)

    request = urllib.request.Request(
        API_URL,
        headers={
            "Cookie": f"auth={auth}",
            "User-Agent": user_agent,
            "Accept": "application/json",
        },
        method="GET",
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"VRChat API returned HTTP {exc.code}: {detail}") from exc

    count = payload.get("memberCount")
    if not isinstance(count, int) or count < 0:
        raise RuntimeError("VRChat API response did not contain a valid memberCount.")

    # Keep the public output minimal: only the count and fetch timestamp.
    fetched_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    synced_at = payload.get("memberCountSyncedAt") or "unknown"
    output = f"{count:,}\nVRChat data sync: {synced_at}\nFetched: {fetched_at}\n"
    os.makedirs("site", exist_ok=True)
    with open("site/group-count.txt", "w", encoding="utf-8") as file:
        file.write(output)

    print(f"Successfully fetched group memberCount: {count}")

if __name__ == "__main__":
    main()
