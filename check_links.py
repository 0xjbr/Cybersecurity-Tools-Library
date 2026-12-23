"""Check every link in resources.json and certificates.json. Exits with 1 if any page is gone."""
import concurrent.futures as cf
import json
import ssl
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

AGENT = "Mozilla/5.0 (compatible; link-check; +https://github.com/0xjbr/Cybersecurity-Tools-Library)"
def tls_context():
    """System certificates, plus certifi's if installed (Windows may lack some)."""
    context = ssl.create_default_context()
    try:
        import certifi
    except ImportError:
        return context
    return ssl.create_default_context(cafile=certifi.where())


TLS = tls_context()
ROOT = Path(__file__).parent


def check(item):
    """Return (state, detail). Sites that block bots are 'unsure', not dead."""
    request = urllib.request.Request(item["url"], headers={"User-Agent": AGENT, "Accept": "text/html,*/*"})
    result = ("dead", "")
    for attempt in range(2):
        time.sleep(attempt * 3)
        try:
            with urllib.request.urlopen(request, timeout=15, context=TLS) as response:
                return "ok", response.url
        except urllib.error.HTTPError as error:
            result = ("dead" if error.code in (404, 410) else "unsure", f"HTTP {error.code}")
        except OSError as error:
            result = ("unsure" if "CERTIFICATE" in str(error) or "timed out" in str(error) else "dead", str(error)[:90])
    return result


def main():
    items = json.loads((ROOT / "resources.json").read_text(encoding="utf-8"))
    items += json.loads((ROOT / "certificates.json").read_text(encoding="utf-8"))["items"]
    with cf.ThreadPoolExecutor(20) as pool:
        results = list(pool.map(check, items))
    for item, (state, detail) in zip(items, results):
        if state != "ok":
            print(f"{state:6} {item['name']}: {item['url']} ({detail})")
    dead = sum(state == "dead" for state, _ in results)
    print(f"{len(items)} links, {dead} dead, {sum(s == 'unsure' for s, _ in results)} could not be confirmed")
    if "--moves" in sys.argv:
        for item, (state, url) in zip(items, results):
            if state == "ok" and url.rstrip("/") != item["url"].rstrip("/"):
                print("moved ", item["name"], item["url"], "->", url[:110])
    return int(dead > 0)


if __name__ == "__main__":
    sys.exit(main())
