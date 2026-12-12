#!/usr/bin/env python3
"""Consistency check of the repository: folders, site/problems.js, the README files and the two languages agree.

What it checks, for every folder of problems/ and every entry of site/problems.js:

  1. Each folder has an entry, and each entry has a folder.
  2. The entry's status is in the status vocabulary, its level is between 1 and 5, and its domains are a non-empty
     list of distinct keys of the field vocabulary, each with a name in site/card.js and a colour in site/card.css.
  3. The problem's README.md states the same status and the same level, and has a Provenance section.
  4. The entry says there is a card exactly when problems/<slug>/index.html exists.
  5. A card loads nothing from the network: every script and stylesheet it links is a relative path. It links
     the tab icon site/favicon.svg, loads site/problems.js and has the slot where site/card.js draws its fields.
  6. The root README.md has a row for the problem, with the same status.

And for the French version of everything a person reads:

  7. The entry has its title and its hook in English and in French, and its tokens and cost are numbers or null.
  8. README.md and proof.md each have a French twin (README.fr.md, proof.fr.md), and each version links to the
     other. So does the root README.md.
  9. README.fr.md states the same status (in the English vocabulary) and the same level, has a Provenance section,
     and the root README.fr.md has a row for the problem with the same status.
 10. A French file has the same headings (same levels, same order) and the same code blocks as its English twin.
     The root README is exempt from the code blocks: its layout block is prose.
 11. proof.fr.md has exactly the formulas of proof.md: the same $...$ and $$...$$ blocks, in the same order.
 12. Every page (the home page and each card) has as many lang="fr" blocks as lang="en" blocks, a French title,
     a language button, and as many fr: strings as en: strings in its scripts.

And for the formulas of every Markdown file, which GitHub renders with a restricted MathJax:

 13. No \\operatorname (GitHub refuses it), no backslash before punctuation such as \\, or \\{ (Markdown removes
     the backslash), and no formula that opens an italic span or sits inside one (it is not read as math).

Run:  python3 tools/check_repo.py
Python standard library only. Exit status 1 when a check fails.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUSES = ("in progress", "conjecture", "proof sketch", "proved", "formally verified", "refuted", "abandoned")
DOMAINS = ("number-theory", "algebra", "combinatorics", "graph-theory", "analysis", "geometry", "topology",
           "probability", "logic", "computer-science")


def load_entries():
    text = (ROOT / "site" / "problems.js").read_text(encoding="utf-8")
    start = text.index("window.PROBLEMS")
    body = text[text.index("[", start):text.rindex("]") + 1]
    return json.loads(body)


def read(path):
    return path.read_text(encoding="utf-8") if path.exists() else ""


def code_blocks(markdown):
    """Fenced code blocks, in order."""
    return re.findall(r"^```[^\n]*\n(.*?)^```", markdown, flags=re.S | re.M)


def without_code(markdown):
    """The text with fenced blocks and inline code removed, so that their $ and # are not read as Markdown."""
    text = re.sub(r"^```[^\n]*\n.*?^```", "", markdown, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


def headings(markdown):
    """Heading levels, in order: [1, 2, 2, 3, ...]."""
    return [len(match) for match in re.findall(r"^(#{1,6}) ", without_code(markdown), flags=re.M)]


def formulas(markdown):
    """Display and inline formulas, in order, with whitespace normalised."""
    found = re.findall(r"\$\$.+?\$\$|\$[^$]+?\$", without_code(markdown), flags=re.S)
    return [" ".join(formula.split()) for formula in found]


def github_math_problems(markdown):
    """What GitHub would not render in the formulas of a Markdown file. Each case was observed on github.com."""
    problems = []
    for formula in formulas(markdown):
        if "\\operatorname" in formula:
            problems.append("GitHub refuses \\operatorname, write \\mathrm{...}: %s" % formula[:70])
        escaped = sorted(set(re.findall(r"\\[,;:!{}|_#%&]", formula)))
        if escaped:
            problems.append("Markdown removes the backslash of %s, use a command made of letters "
                            "(\\cdot, \\lbrace, \\rbrace, \\mid): %s" % (" ".join(escaped), formula[:70]))
    for match in re.finditer(r"(?<![\w*\\])[*_]\$[^$\n]*", without_code(markdown)):
        problems.append("a formula that opens an italic span is not read as math, "
                        "put a word before it: %s" % match.group(0)[:70])
    for match in re.finditer(r"(?<![\w*\\])\*(?![*\s])[^*\n]*\$[^*\n]*\*(?!\*)", without_code(markdown)):
        problems.append("a formula inside an italic span is not read as math, "
                        "take the formula out of the span: %s" % match.group(0)[:70])
    return problems


def first_difference(left, right):
    for index, (a, b) in enumerate(zip(left, right)):
        if a != b:
            return "item %d: %r in English, %r in French" % (index + 1, a, b)
    return "%d in English, %d in French" % (len(left), len(right))


def main():
    failures = []

    def check(ok, message):
        if not ok:
            failures.append(message)

    def check_twins(label, english_path, french_path, same_code=True, same_formulas=False):
        """An English Markdown file and its French twin: both exist, link to each other, have the same skeleton."""
        check(french_path.exists(), "%s: %s has no French twin %s" % (label, english_path.name, french_path.name))
        if not (english_path.exists() and french_path.exists()):
            return
        english, french = read(english_path), read(french_path)
        check("](%s)" % french_path.name in english,
              "%s: %s does not link to %s" % (label, english_path.name, french_path.name))
        check("](%s)" % english_path.name in french,
              "%s: %s does not link to %s" % (label, french_path.name, english_path.name))
        check(headings(english) == headings(french),
              "%s: %s and %s do not have the same headings (%s)" % (
                  label, english_path.name, french_path.name, first_difference(headings(english), headings(french))))
        if same_code:
            check(code_blocks(english) == code_blocks(french),
                  "%s: %s and %s do not have the same code blocks" % (label, english_path.name, french_path.name))
        if same_formulas:
            check(formulas(english) == formulas(french),
                  "%s: the formulas of %s differ from those of %s (%s)" % (
                      label, french_path.name, english_path.name,
                      first_difference(formulas(english), formulas(french))))

    def check_page(label, path):
        """A page of the site holds its two languages."""
        html = read(path)
        body = html[html.find("<body"):]
        english, french = len(re.findall(r'\slang="en"', body)), len(re.findall(r'\slang="fr"', body))
        check(french > 0 and english == french,
              "%s: %d lang=\"en\" blocks but %d lang=\"fr\" blocks" % (label, english, french))
        check(re.search(r"<title[^>]*\sdata-fr=\"[^\"]+\"", html) is not None,
              "%s: the <title> has no data-fr attribute" % label)
        check('class="lang-toggle"' in html, "%s: no language button (class lang-toggle)" % label)
        for attribute in re.findall(r"\sdata-fr-([a-z-]+)=", html):
            check(re.search(r"\s%s=\"[^\"]+\"[^>]*\sdata-fr-%s=|\sdata-fr-%s=\"[^\"]+\"[^>]*\s%s=\"" % (
                (re.escape(attribute),) * 4), html) is not None,
                "%s: a data-fr-%s attribute has no English %s next to it" % (label, attribute, attribute))
        scripts = "".join(re.findall(r"<script>(.*?)</script>", html, flags=re.S))
        english, french = len(re.findall(r"[{,]\s*en:", scripts)), len(re.findall(r"[{,]\s*fr:", scripts))
        check(english == french, "%s: %d en: strings but %d fr: strings in the scripts" % (label, english, french))

    card_js = read(ROOT / "site" / "card.js")
    card_css = read(ROOT / "site" / "card.css")
    for key in DOMAINS:
        check(re.search(r'^\s*"%s": \{ en: "[^"]+", fr: "[^"]+",' % re.escape(key), card_js, flags=re.M) is not None,
              "site/card.js: the field %s has no English and French name in DOMAINS" % key)
        check("--d-%s:" % key in card_css, "site/card.css: the field %s has no colour --d-%s" % (key, key))

    entries = {entry["slug"]: entry for entry in load_entries()}
    folders = sorted(p.name for p in (ROOT / "problems").iterdir() if p.is_dir())
    root_readme = read(ROOT / "README.md")
    root_readme_fr = read(ROOT / "README.fr.md")

    check_twins("root", ROOT / "README.md", ROOT / "README.fr.md", same_code=False)
    check_page("index.html", ROOT / "index.html")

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
        domains = entry.get("domains")
        check(isinstance(domains, list) and domains and len(set(domains)) == len(domains)
              and all(domain in DOMAINS for domain in domains),
              "%s: \"domains\" %r must be a non-empty list of distinct keys among %s" % (
                  slug, domains, ", ".join(DOMAINS)))

        for field in ("title", "hook"):
            value = entry.get(field)
            ok = isinstance(value, dict) and all(isinstance(value.get(code), str) and value[code].strip()
                                                 for code in ("en", "fr"))
            check(ok, "%s: \"%s\" in site/problems.js needs an \"en\" and a \"fr\" text" % (slug, field))
        for field in ("tokens", "cost"):
            value = entry.get(field)
            check(value is None or (isinstance(value, (int, float)) and not isinstance(value, bool)),
                  "%s: \"%s\" in site/problems.js must be a number or null" % (slug, field))

        readme_path = folder / "README.md"
        check(readme_path.exists(), "%s: no README.md" % slug)
        readme = read(readme_path)
        check("**Status:** `%s`" % status in readme, "%s: README.md does not state the status `%s`" % (slug, status))
        check(re.search(r"\*\*Level:\*\* %s\b" % level, readme) is not None,
              "%s: README.md does not state level %s" % (slug, level))
        check("## Provenance" in readme, "%s: README.md has no Provenance section" % slug)

        check_twins(slug, readme_path, folder / "README.fr.md")
        readme_fr = read(folder / "README.fr.md")
        if readme_fr:
            check("**Statut :** `%s`" % status in readme_fr,
                  "%s: README.fr.md does not state the status `%s`" % (slug, status))
            check(re.search(r"\*\*Niveau :\*\* %s\b" % level, readme_fr) is not None,
                  "%s: README.fr.md does not state level %s" % (slug, level))
            check("## Provenance" in readme_fr, "%s: README.fr.md has no Provenance section" % slug)
        if (folder / "proof.md").exists() or (folder / "proof.fr.md").exists():
            check((folder / "proof.md").exists(), "%s: proof.fr.md without proof.md" % slug)
            check_twins(slug, folder / "proof.md", folder / "proof.fr.md", same_formulas=True)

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
            check("../../site/problems.js" in loaded,
                  "%s: the card does not load ../../site/problems.js (its fields come from there)" % slug)
            check(re.search(r'<div[^>]*\sid="fields"[^>]*\sdata-slug="%s"' % re.escape(slug), html) is not None,
                  "%s: the card has no <div id=\"fields\" data-slug=\"%s\"> for its field tags" % (slug, slug))
            check_page("%s: the card" % slug, card)

        rows = [line for line in root_readme.splitlines() if line.startswith("|") and "`%s`" % slug in line]
        check(len(rows) == 1, "%s: expected one row in the table of README.md, found %d" % (slug, len(rows)))
        if rows:
            check("| %s |" % status in rows[0], "%s: the row of README.md does not show the status `%s`" % (slug, status))
        rows = [line for line in root_readme_fr.splitlines() if line.startswith("|") and "`%s`" % slug in line]
        check(len(rows) == 1, "%s: expected one row in the table of README.fr.md, found %d" % (slug, len(rows)))
        if rows:
            check("| `%s`" % status in rows[0],
                  "%s: the row of README.fr.md does not show the status `%s`" % (slug, status))

    markdown_files = [ROOT / "README.md", ROOT / "README.fr.md"]
    markdown_files += sorted((ROOT / "problems").glob("*/*.md"))
    for path in markdown_files:
        for problem in github_math_problems(read(path)):
            check(False, "%s: %s" % (path.relative_to(ROOT), problem))

    for message in failures:
        print("FAIL " + message)
    if failures:
        print("\n%d check(s) FAILED" % len(failures))
        return 1
    print("ok   %d problems: site/problems.js, README files, cards and the French versions agree" % len(folders))
    return 0


if __name__ == "__main__":
    sys.exit(main())
