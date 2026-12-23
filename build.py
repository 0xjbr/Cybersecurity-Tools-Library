"""Check the data, then write index.html and README.md from it.

    python build.py          write both files
    python build.py --check  fail if they are out of date
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = {"name", "url", "category", "level", "cost", "about"}
LEVELS = {"beginner", "intermediate", "advanced"}
COSTS = {"free": "Free", "freemium": "Free tier", "paid": "Paid"}


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def problems(items, paths):
    found, names, urls = [], set(), set()
    for item in items:
        name = item.get("name", "?")
        if set(item) != FIELDS or not all(isinstance(v, str) and v.strip() for v in item.values()):
            found.append(f"{name}: needs exactly these fields, all filled in: {', '.join(sorted(FIELDS))}")
            continue
        if name in names or item["url"].rstrip("/") in urls:
            found.append(f"{name}: duplicate name or link")
        names.add(name)
        urls.add(item["url"].rstrip("/"))
        if not item["url"].startswith(("https://", "http://")):
            found.append(f"{name}: link must start with https://")
        if item["level"] not in LEVELS or item["cost"] not in COSTS:
            found.append(f"{name}: unknown level or cost")
        if len(item["about"]) > 110:
            found.append(f"{name}: keep the description under 110 characters")
    for title, path in paths.items():
        found += [f"{title}: no resource named {step}" for step, _ in path["steps"] if step not in names]
    return found


def script_json(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def page(items, paths):
    text = (ROOT / "template.html").read_text(encoding="utf-8")
    text = text.replace("__COUNT__", str(len(items)))
    return text.replace("__PATHS__", script_json(paths)).replace("__ITEMS__", script_json(items))


def readme(items):
    categories = list(dict.fromkeys(item["category"] for item in items))
    lines = []
    for category in categories:
        lines += [f"### {category}", "", "| Resource | What it is for | Level | Cost |", "|---|---|---|---|"]
        for i in items:
            if i["category"] == category:
                about = i["about"].replace("|", "\\|")
                lines.append(f"| [{i['name']}]({i['url']}) | {about} | {i['level'].title()} | {COSTS[i['cost']]} |")
        lines.append("")
    text = (ROOT / "README.template.md").read_text(encoding="utf-8")
    return text.replace("__COUNT__", str(len(items))).replace("__LIST__", "\n".join(lines).strip())


def main():
    items, paths = load("resources.json"), load("paths.json")
    found = problems(items, paths)
    if found:
        sys.exit("\n".join(found))
    stale = []
    for name, text in {"index.html": page(items, paths), "README.md": readme(items)}.items():
        file = ROOT / name
        if "--check" in sys.argv:
            if not file.exists() or file.read_text(encoding="utf-8") != text:
                stale.append(name)
        else:
            file.write_text(text, encoding="utf-8", newline="\n")
    if stale:
        sys.exit(f"Out of date: {', '.join(stale)}. Run: python build.py")
    print(f"{len(items)} resources, {len(paths)} paths: OK")


if __name__ == "__main__":
    main()
