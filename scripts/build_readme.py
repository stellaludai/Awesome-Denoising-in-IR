#!/usr/bin/env python3
"""Build README.md from data/taxonomy.toml and data/papers.toml.

Usage:  python3 scripts/build_readme.py            (Python 3.11+, standard library only)
        python3 scripts/build_readme.py --check    (exit 1 if README.md is out of date or the data has problems)

The README is generated: edit data/papers.toml (entries), data/taxonomy.toml (sections), data/header.md or
data/footer.md (fixed text), then run this script.
"""
from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEW = "🆕"


def anchor(title: str) -> str:
    """GitHub's heading anchor: lower-case, drop punctuation, spaces to hyphens."""
    a = re.sub(r"[^\w\- ]", "", title.lower(), flags=re.UNICODE)
    return a.replace(" ", "-")


def load():
    tax = tomllib.loads((ROOT / "data/taxonomy.toml").read_text(encoding="utf-8"))
    papers = tomllib.loads((ROOT / "data/papers.toml").read_text(encoding="utf-8")).get("paper", [])
    return tax, papers


def validate(tax, papers) -> list[str]:
    errs = []
    sections = {f"{g['id']}/{s['id']}" for g in tax["group"] for s in g["section"]}
    seen: dict[str, str] = {}
    for i, p in enumerate(papers):
        where = f"paper #{i + 1} ({p.get('title', '?')[:50]})"
        for f in ("title", "url", "section", "year"):
            if not p.get(f):
                errs.append(f"{where}: missing `{f}`")
        for s in [p.get("section", "")] + list(p.get("also", [])):
            if s and s not in sections:
                errs.append(f"{where}: unknown section `{s}`")
        key = re.sub(r"[^a-z0-9]+", "", p.get("title", "").lower())
        if key in seen:
            errs.append(f"{where}: duplicate of an entry in `{seen[key]}`")
        seen[key] = p.get("section", "")
        if p.get("url") and not re.match(r"https?://", p["url"]):
            errs.append(f"{where}: url must start with http(s)://")
    return errs


def entry(p: dict) -> str:
    name = p.get("name", "")
    # A title that already starts with the name ("HyDE: ...") is not prefixed with it again.
    shown = name and not re.sub(r"[^a-z0-9]", "", p["title"].lower()).startswith(re.sub(r"[^a-z0-9]", "", name.lower()))
    name = f"**{name}** — " if shown else ""
    venue = f"{p['venue']} {p['year']}" if p.get("venue") else str(p["year"])
    url = p["url"].replace("(", "%28").replace(")", "%29")  # parentheses would end the Markdown link early
    line = f"- {name}[{p['title']}]({url}). *{venue}*."
    if p.get("summary"):
        line += " " + p["summary"].rstrip(".") + "."
    if p.get("code"):
        line += f" [[code]]({p['code']})"
    if not p.get("in_paper", False):
        line += f" {NEW}"
    return line


def sort_key(p: dict):
    return (-int(p["year"]), (p.get("name") or p["title"]).lower())


def build(tax, papers) -> str:
    by_sec: dict[str, list[dict]] = {}
    also: dict[str, list[dict]] = {}
    for p in papers:
        by_sec.setdefault(p["section"], []).append(p)
        for s in p.get("also", []):
            also.setdefault(s, []).append(p)
    titles = {f"{g['id']}/{s['id']}": s["title"] for g in tax["group"] for s in g["section"]}
    total = len(papers)
    added = sum(1 for p in papers if not p.get("in_paper", False))
    latest = max((str(p.get("added", "")) for p in papers), default="")

    out = [(ROOT / "data/header.md").read_text(encoding="utf-8").rstrip()
           .replace("{{TOTAL}}", str(total)).replace("{{ADDED}}", str(added)).replace("{{IN_PAPER}}", str(total - added))
           .replace("{{UPDATED}}", latest), ""]

    out += ["## Contents", ""]
    for g in tax["group"]:
        n = sum(len(by_sec.get(f"{g['id']}/{s['id']}", [])) for s in g["section"])
        out.append(f"- [{g['title']}](#{anchor(g['title'])}) ({n})")
        for s in g["section"]:
            out.append(f"  - [{s['title']}](#{anchor(s['title'])}) ({len(by_sec.get(g['id'] + '/' + s['id'], []))})")
    out += ["- [Failure signatures and recipes](#failure-signatures-and-recipes)", "- [Differences from the paper](#differences-from-the-paper)", "- [Topics without a slot yet](#topics-without-a-slot-yet)", "- [Contributing](#contributing)",
            "- [Citation](#citation)", ""]

    for g in tax["group"]:
        out += [f"## {g['title']}", "", g["intro"], ""]
        for s in g["section"]:
            sid = f"{g['id']}/{s['id']}"
            ref = f" <sub>{s['paper_ref']} of the paper</sub>" if s.get("paper_ref") else ""
            out += [f"### {s['title']}", "", s["intro"] + ref, ""]
            for p in sorted(by_sec.get(sid, []), key=sort_key):
                out.append(entry(p))
            for p in sorted(also.get(sid, []), key=sort_key):
                label = p.get("name") or p["title"]
                out.append(f"- {label}: see [{titles[p['section']]}](#{anchor(titles[p['section']])}).")
            out.append("")
    out.append((ROOT / "data/footer.md").read_text(encoding="utf-8").rstrip())
    return "\n".join(out) + "\n"


def main() -> int:
    tax, papers = load()
    errs = validate(tax, papers)
    for e in errs:
        print("ERROR", e, file=sys.stderr)
    if errs:
        return 1
    text = build(tax, papers)
    target = ROOT / "README.md"
    if "--check" in sys.argv:
        if not target.exists() or target.read_text(encoding="utf-8") != text:
            print("README.md is out of date: run python3 scripts/build_readme.py", file=sys.stderr)
            return 1
        print(f"ok: {len(papers)} entries")
        return 0
    target.write_text(text, encoding="utf-8")
    print(f"wrote README.md: {len(papers)} entries, {sum(1 for p in papers if not p.get('in_paper', False))} not in the paper")
    return 0


if __name__ == "__main__":
    sys.exit(main())
