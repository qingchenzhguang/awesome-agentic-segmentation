#!/usr/bin/env python3
"""Consistency checks for this list. Standard library only.

Checks:
  1. data/resources.json parses and every entry has the required fields.
  2. Canonical rows match the JSON names, URLs, order and scope tags.
  3. Both task guides link to the same entries.
  4. Navigation links resolve to headings or named anchors.
  5. Relative Markdown and HTML links point at files that exist.

Exit code 1 on any failure. Run from the repository root:
    python scripts/check_consistency.py
"""

import json
import re
import sys
from pathlib import Path

from build_site import DECISIONS

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = {
    "name", "url", "category", "description_en", "description_zh",
    "tags", "status", "verified", "verification", "evidence",
}
CATEGORIES = {
    "Agents & Applications",
    "Harnesses & Frameworks",
    "Tools & Integrations",
    "Evaluation & Benchmarks",
    "Examples & Tutorials",
    "Papers & Surveys",
    "Related Resources",
}
STATUSES = {"Active", "Maintained", "Early", "Deprecated", "Paper only", "Unverified"}


def slug(heading: str) -> str:
    text = heading.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return re.sub(r"\s", "-", text)


def main() -> int:
    problems = []
    data = json.loads((ROOT / "data" / "resources.json").read_text(encoding="utf-8"))
    entries = data["entries"]

    for entry in entries:
        missing = REQUIRED - entry.keys()
        if missing:
            problems.append(f"{entry.get('name', '?')}: missing fields {sorted(missing)}")
        if entry["category"] not in CATEGORIES:
            problems.append(f"{entry['name']}: unknown category {entry['category']}")
        if entry["status"] not in STATUSES:
            problems.append(f"{entry['name']}: unknown status {entry['status']}")
        if entry["category"] == "Agents & Applications":
            if entry.get("decision") not in DECISIONS:
                problems.append(f"{entry['name']}: missing or unknown decision")
            sources = [url for url in entry["evidence"] if "#L" in url]
            pattern = re.escape(entry["url"]) + r"/blob/[0-9a-f]{40}/.+#L\d+-L\d+"
            if len(sources) != 1 or not re.fullmatch(pattern, sources[0]):
                problems.append(f"{entry['name']}: expected a pinned source range for this decision")
        if not entry["evidence"]:
            problems.append(f"{entry['name']}: empty evidence list")

    readmes = {
        "README.md": (ROOT / "README.md").read_text(encoding="utf-8"),
        "README.zh-CN.md": (ROOT / "README.zh-CN.md").read_text(encoding="utf-8"),
    }

    task_links = {}
    for filename, text in readmes.items():
        rows = re.findall(r"^\| \*\*\[([^]]+)\]\(([^)]+)\)\*\*(.+)$", text, re.MULTILINE)
        if len(rows) != len(entries):
            problems.append(f"{filename}: expected {len(entries)} entries, got {len(rows)}")
        for (name, url, rest), entry in zip(rows, entries):
            expected = entry["name"]
            if filename == "README.zh-CN.md":
                expected = entry.get("name_zh", expected)
            if (name, url) != (expected, entry["url"]):
                problems.append(f"{filename}: expected {expected} ({entry['url']}), got {name} ({url})")
            decision = entry.get("decision")
            if decision in DECISIONS:
                label = decision.title()
                if filename == "README.zh-CN.md":
                    label = {"tool": "工具", "target": "目标", "prompt": "提示", "mask": "掩码"}[decision]
                for url in entry["evidence"]:
                    if "#L" in url and f"[{label} ↗]({url})" not in rest:
                        problems.append(f"{filename}: incorrect decision label or source for {name}")
            scope = rest.rstrip(" |").split("<br>")[-1]
            tags = [tag for key in ("domain", "prompt", "dim") for tag in entry["tags"][key]]
            if re.findall(r"`([^`]+)`", scope) != tags:
                problems.append(f"{filename}: {name} has inconsistent scope tags")

        headings = re.findall(r"^##\s+(.+)$", text, re.MULTILINE)
        anchors = {slug(heading) for heading in headings}
        anchors.update(re.findall(r'<a name="([^"]+)"', text))
        targets = re.findall(r"\]\(([^)]+)\)", text) + re.findall(r'(?:href|src)="([^"]+)"', text)
        linked = {target[1:] for target in targets if target.startswith("#")}
        for missing in sorted(linked - anchors):
            problems.append(f"{filename}: missing anchor #{missing}")
        if filename == "README.md":
            for missing in sorted(anchors - linked):
                problems.append(f"{filename}: heading has no navigation link: #{missing}")
        for target in targets:
            path = target.split("#", 1)[0]
            if path and "://" not in path and not (ROOT / path).is_file():
                problems.append(f"{filename}: relative link missing on disk: {target}")

        # Find the guide by its heading even if another section moves above it.
        sections = re.split(r"^## ", text, flags=re.MULTILINE)
        guide = next((part for part in sections if part.startswith(("Start here\n", "按任务查找\n"))), "")
        task_links[filename] = re.findall(r"\]\((https?://[^)]+)\)", guide)
        unknown = set(task_links[filename]) - {entry["url"] for entry in entries}
        for url in sorted(unknown):
            problems.append(f"{filename}: task guide links outside the catalogue: {url}")

    if not task_links["README.md"] or task_links["README.md"] != task_links["README.zh-CN.md"]:
        problems.append("Task guides must link to the same entries in the same order")

    counts: dict[str, int] = {}
    for entry in entries:
        counts[entry["category"]] = counts.get(entry["category"], 0) + 1
    print(f"entries: {len(entries)}")
    for category in sorted(counts):
        print(f"  {category}: {counts[category]}")
    print(f"embedded benchmarks: {len(data.get('embedded_benchmarks', []))}")
    print(f"related resources: {len(data.get('related', []))}")

    if problems:
        print("\nFAIL")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("\nOK: structured data and both READMEs agree.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
