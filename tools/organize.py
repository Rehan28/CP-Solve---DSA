#!/usr/bin/env python3
"""Sort solutions into folders by judge and rebuild the index pages.

Run it from the repository root after solving new problems:

    python tools/organize.py

It reads the problem name and link from the files that the VS Code extension
"Competitive Programming Helper" keeps in .cph/. New solutions in the root
folder are moved; a file is never overwritten.
"""
import json
import re
from pathlib import Path
from urllib.parse import quote, urlparse

ROOT = Path(__file__).resolve().parent.parent
CODE = {".cpp", ".c", ".java", ".py"}
JUDGES = {
    "codeforces.com": ("codeforces", "Codeforces"),
    "vjudge.net": ("vjudge", "Virtual Judge"),
    "cses.fi": ("cses", "CSES"),
    "atcoder.jp": ("atcoder", "AtCoder"),
    "codechef.com": ("codechef", "CodeChef"),
    "usaco.org": ("usaco", "USACO"),
    "hackerrank.com": ("hackerrank", "HackerRank"),
    "algo.codemarshal.org": ("codemarshal", "CodeMarshal"),
}
OTHER = ("other", "Other judges and practice files")


def load_problems():
    problems = {}
    for path in sorted((ROOT / ".cph").glob("*.prob")) + sorted((ROOT / ".cph").glob(".*.prob")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        name = re.split(r"[\\/]", data.get("srcPath", ""))[-1]
        if name and data.get("url", "").startswith("https://"):
            problems[name] = data
    return problems


def judge_of(problem):
    host = urlparse(problem["url"]).netloc if problem else ""
    for domain, judge in JUDGES.items():
        if host == domain or host.endswith("." + domain):
            return judge
    return OTHER


def folder_of(name, problem):
    folder = judge_of(problem)[0]
    if folder == "codeforces":
        # The problem letter is a rough guide to difficulty inside a contest.
        found = re.search(r"/problem/(?:\d+/)?([A-Za-z])", problem["url"])
        found = found or re.match(r"([A-Za-z])\d*\s*[.\-]", problem["name"])
        folder += "/" + (found.group(1).upper() if found else "other")
    return folder


def cell(text):
    return re.sub(r"\s+", " ", text).replace("|", "\\|").replace("[", "\\[").replace("]", "\\]").strip()


def main():
    problems = load_problems()
    for path in sorted(ROOT.iterdir()):
        if path.is_file() and path.suffix.lower() in CODE:
            target = ROOT / folder_of(path.name, problems.get(path.name)) / path.name
            if target.exists():
                print(f"skipped, already there: {target.relative_to(ROOT)}")
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            path.rename(target)

    summary = []
    for folder, title in [*JUDGES.values(), OTHER]:
        base = ROOT / folder
        if not base.is_dir():
            continue
        files = sorted((p for p in base.rglob("*") if p.suffix.lower() in CODE), key=lambda p: str(p).lower())
        summary.append((folder, title, len(files)))
        lines = [f"# {title}", "", f"{len(files)} files. Built by `tools/organize.py`.", ""]
        if folder == OTHER[0]:
            lines += ["These have no saved problem link, or come from smaller judges.", ""]
        lines += ["| Problem | Solution |", "| :-- | :-- |"]
        for path in files:
            problem = problems.get(path.name)
            name = f"[{cell(problem['name'])}](<{problem['url']}>)" if problem else cell(path.stem.replace("_", " "))
            link = quote(path.relative_to(base).as_posix())
            lines.append(f"| {name} | [{path.suffix[1:].lower()}]({link}) |")
        (base / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    readme = ROOT / "README.md"
    table = ["| Judge | Files |", "| :-- | --: |"]
    table += [f"| [{title}]({folder}/) | {count:,} |" for folder, title, count in summary]
    table.append(f"| **Total** | **{sum(s[2] for s in summary):,}** |")
    text = readme.read_text(encoding="utf-8")
    start, end = "<!-- index:start -->", "<!-- index:end -->"
    before, rest = text.split(start)
    after = rest.split(end)[1]
    readme.write_text(before + start + "\n" + "\n".join(table) + "\n" + end + after, encoding="utf-8")


if __name__ == "__main__":
    main()
