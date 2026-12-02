"""Recent US tariff actions from the TradeFacts Tariff Monitor. No API key needed.

The feed (https://tradefacts.io/api/fr-monitor.json, CC-BY-4.0) covers Federal Register
documents (including ones on public inspection before they publish), CBP CSMS messages
and antidumping/countervailing duty notices. It is rebuilt daily.

Usage:
    python tariff_monitor.py            # last 14 days, tariff actions + CSMS
    python tariff_monitor.py 30 adcvd   # last 30 days, AD/CVD notices only
"""
import json
import sys
import urllib.request
from datetime import date, timedelta

FEED = "https://tradefacts.io/api/fr-monitor.json"


def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    kinds = {sys.argv[2]} if len(sys.argv) > 2 else {"tariff_action", "csms"}
    since = (date.today() - timedelta(days=days)).isoformat()

    req = urllib.request.Request(FEED, headers={"User-Agent": "tradefacts-examples/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        feed = json.load(resp)

    rows = [e for e in feed["entries"]
            if e.get("category") in kinds and (e.get("publication_date") or "") >= since]
    rows.sort(key=lambda e: e.get("publication_date") or "", reverse=True)

    print(f"{len(rows)} entries since {since} (feed generated {feed['generated_at']})\n")
    for e in rows:
        codes = ", ".join(e.get("affected_codes") or [])
        print(f"{e['publication_date']}  {e['status']:<9} {e['title'][:90]}")
        if codes:
            print(f"            codes: {codes}")
        print(f"            {e['html_url']}")


if __name__ == "__main__":
    main()
