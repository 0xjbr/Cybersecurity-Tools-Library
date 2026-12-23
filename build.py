"""Check the data, then write index.html and README.md from it.

    python build.py          write both files
    python build.py --check  fail if they are out of date
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = {"name", "url", "category", "level", "cost", "kind", "about"}
LEVELS = {"beginner", "intermediate", "advanced"}
COSTS = {"free": "Free", "freemium": "Free tier", "paid": "Paid"}
KINDS = {"online": "Online", "download": "Download", "read": "Read or watch"}
OPTIONAL = {"keywords"}  # extra words that search should match


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def problems(items, topics, guides):
    found, names, urls = [], set(), set()
    for item in items:
        name = item.get("name", "?")
        if set(item) - OPTIONAL != FIELDS or not all(isinstance(v, str) and v.strip() for v in item.values()):
            found.append(f"{name}: needs exactly these fields, all filled in: {', '.join(sorted(FIELDS))}")
            continue
        if name in names or item["url"].rstrip("/") in urls:
            found.append(f"{name}: duplicate name or link")
        names.add(name)
        urls.add(item["url"].rstrip("/"))
        if not item["url"].startswith(("https://", "http://")):
            found.append(f"{name}: link must start with https://")
        if item["level"] not in LEVELS or item["cost"] not in COSTS or item["kind"] not in KINDS:
            found.append(f"{name}: unknown level, cost or kind")
        if item["category"] not in topics:
            found.append(f"{name}: add its category to topics.json")
        if len(item["about"]) > 110:
            found.append(f"{name}: keep the description under 110 characters")
    for title, guide in guides:
        found += [f"{title}: no resource named {step}" for step, _ in guide["steps"] if step not in names]
    return found


def script_json(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def page(items, topics, paths, tasks):
    text = (ROOT / "template.html").read_text(encoding="utf-8")
    text = text.replace("__COUNT__", str(len(items)))
    for mark, value in {"__TOPICS__": topics, "__PATHS__": paths, "__TASKS__": tasks, "__ITEMS__": items}.items():
        text = text.replace(mark, script_json(value))
    return text


def readme(items):
    categories = list(dict.fromkeys(item["category"] for item in items))
    lines = []
    for category in categories:
        lines += [f"### {category}", "", "| Resource | What it is for | Level | Cost | Type |", "|---|---|---|---|---|"]
        for i in items:
            if i["category"] == category:
                about = i["about"].replace("|", "\\|")
                lines.append(f"| [{i['name']}]({i['url']}) | {about} | {i['level'].title()} | {COSTS[i['cost']]} | {KINDS[i['kind']]} |")
        lines.append("")
    text = (ROOT / "README.template.md").read_text(encoding="utf-8")
    return text.replace("__COUNT__", str(len(items))).replace("__LIST__", "\n".join(lines).strip())


def main():
    items, topics, paths, tasks = (load(f"{name}.json") for name in ("resources", "topics", "paths", "tasks"))
    found = problems(items, topics, [*paths.items(), *tasks.items()])
    if found:
        sys.exit("\n".join(found))
    stale = []
    for name, text in {"index.html": page(items, topics, paths, tasks), "README.md": readme(items)}.items():
        file = ROOT / name
        if "--check" in sys.argv:
            if not file.exists() or file.read_text(encoding="utf-8") != text:
                stale.append(name)
        else:
            file.write_text(text, encoding="utf-8", newline="\n")
    if stale:
        sys.exit(f"Out of date: {', '.join(stale)}. Run: python build.py")
    print(f"{len(items)} resources, {len(paths)} paths, {len(tasks)} tasks: OK")


if __name__ == "__main__":
    main()
