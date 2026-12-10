#!/usr/bin/env python3
"""Consistency check of the repository: folders, site/problems.js and the README files must agree.

What it checks, for every folder of problems/ and every entry of site/problems.js:

  1. Each folder has an entry, and each entry has a folder.
  2. The entry's status is in the status vocabulary and its level is between 1 and 5.
  3. The problem's README.md states the same status and the same level, and has a Provenance section.
  4. The entry says there is a card exactly when problems/<slug>/index.html exists.
  5. A card loads nothing from the network: every script and stylesheet it links is a relative path. It links
     the tab icon site/favicon.svg.
  6. The root README.md has a row for the problem, with the same status.

Run:  python3 tools/check_repo.py
Python standard library only. Exit status 1 when a check fails.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUSES = ("in progress", "conjecture", "proof sketch", "proved", "formally verified", "refuted", "abandoned")


def load_entries():
    text = (ROOT / "site" / "problems.js").read_text(encoding="utf-8")
    start = text.index("window.PROBLEMS")
    body = text[text.index("[", start):text.rindex("]") + 1]
    return json.loads(body)


def main():
    failures = []

    def check(ok, message):
        if not ok:
            failures.append(message)

    entries = {entry["slug"]: entry for entry in load_entries()}
    folders = sorted(p.name for p in (ROOT / "problems").iterdir() if p.is_dir())
    root_readme = (ROOT / "README.md").read_text(encoding="utf-8")

    for slug in folders:
        check(slug in entries, "%s: folder without an entry in site/problems.js" % slug)
    for slug in entries:
        check(slug in folders, "%s: entry in site/problems.js without a folder" % slug)

    for slug in folders:
        entry = entries.get(slug)
        if entry is None:
            continue
        folder = ROOT / "problems" / slug
        status, level = entry.get("status"), entry.get("level")
        check(status in STATUSES, "%s: status %r is not in the vocabulary" % (slug, status))
        check(level in (1, 2, 3, 4, 5), "%s: level %r is not between 1 and 5" % (slug, level))

        readme_path = folder / "README.md"
        check(readme_path.exists(), "%s: no README.md" % slug)
        readme = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""
        check("**Status:** `%s`" % status in readme, "%s: README.md does not state the status `%s`" % (slug, status))
        check(re.search(r"\*\*Level:\*\* %s\b" % level, readme) is not None,
              "%s: README.md does not state level %s" % (slug, level))
        check("## Provenance" in readme, "%s: README.md has no Provenance section" % slug)

        card = folder / "index.html"
        check(bool(entry.get("card")) == card.exists(),
              "%s: site/problems.js says card=%s but index.html %s" % (
                  slug, entry.get("card"), "exists" if card.exists() else "is missing"))
        if card.exists():
            html = card.read_text(encoding="utf-8")
            loaded = re.findall(r"<script[^>]*\ssrc=\"([^\"]+)\"", html)
            loaded += re.findall(r"<link[^>]*\shref=\"([^\"]+)\"", html)
            for url in loaded:
                check(not re.match(r"(?:[a-z]+:)?//", url), "%s: the card loads %s from the network" % (slug, url))
            check("../../site/favicon.svg" in loaded, "%s: the card does not link ../../site/favicon.svg" % slug)

        rows = [line for line in root_readme.splitlines() if line.startswith("|") and "`%s`" % slug in line]
        check(len(rows) == 1, "%s: expected one row in the table of README.md, found %d" % (slug, len(rows)))
        if rows:
            check("| %s |" % status in rows[0], "%s: the row of README.md does not show the status `%s`" % (slug, status))

    for message in failures:
        print("FAIL " + message)
    if failures:
        print("\n%d check(s) FAILED" % len(failures))
        return 1
    print("ok   %d problems, site/problems.js, README files and cards agree" % len(folders))
    return 0


if __name__ == "__main__":
    sys.exit(main())
