"""Search one product in the US, Canadian and Mexican tariff schedules and print the rates.

Usage:
    export TRADEFACTS_API_KEY=your_key      # free key: https://tradefacts.io/contact.html
    python compare_countries.py "maple syrup" "jarabe de arce"

The Mexican schedule (TIGIE) is in Spanish, so it takes its own search words.
Standard library only (Python 3.8+).
"""
import json
import os
import sys
import urllib.parse
import urllib.request

BASE = "https://tradefacts.io"


def get(path, **params):
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, headers={
        "X-API-Key": os.environ["TRADEFACTS_API_KEY"],
        "User-Agent": "tradefacts-examples/1.0",  # name your client; some edge filters reject Python's default
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def main():
    english = sys.argv[1] if len(sys.argv) > 1 else "maple syrup"
    spanish = sys.argv[2] if len(sys.argv) > 2 else "jarabe de arce"

    print(f"United States (HTS) - '{english}'")
    for r in get("/api/search", q=english)["results"][:5]:
        print(f"  {r['htsno']:<14} general {r['general'] or '-':<8} column 2 {r['other'] or '-':<6} {r['description'][:60]}")

    print(f"\nCanada (Customs Tariff) - '{english}'")
    for r in get("/api/ca/search", q=english)["results"][:5]:
        pref = r.get("preferential", {})
        print(f"  {r['tariff']:<14} MFN {r['mfn'] or '-':<6} CUSMA-US {pref.get('UST', '-'):<6} "
              f"CUSMA-MX {pref.get('MXT', '-'):<6} {r['description'][:50]}")

    print(f"\nMexico (TIGIE) - '{spanish}'")
    for r in get("/api/mx/search", q=spanish)["results"][:5]:
        print(f"  {r['fraccion']:<14} import duty {r['igi']:<5} export duty {r['ige']:<5} {r['description'][:50]}")


if __name__ == "__main__":
    main()
