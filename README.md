# math-proofs

**English** · [Français](README.fr.md)

**Proofs found with an AI, explained so a person can follow them.**
Read the explanations at <https://tomsihap.github.io/math-proofs/>.

## Why this repo exists

Language models now write proofs that a proof checker accepts. That changes who can contribute to mathematics:
anyone with a model and some patience can point it at an open problem, and sometimes it comes back with a proof.

It also means a person can publish a proof without understanding a line of it. A proof like that is correct, and
nobody has learned anything from it yet.

This repo does the other half of the work. For every problem it keeps three things:

- **The proof.** A complete written proof, a script that checks it by computation, and a Lean proof when there is
  one. The status says plainly how far it has been checked.
- **An explanation card.** A web page that explains the problem and the idea of the proof with pictures you can
  play with. Each card states its reading level, so you can pick one you can follow.
- **What the machine did.** The model, the number of tokens, the cost at list price, and what the person
  contributed.

Problems that others have already solved are welcome here: explaining a known proof well is useful too. Each one
says so at the top and credits its sources. Nothing here is a claim of priority.

## Problems

| Problem | Explanation card | Status | Model, tokens, cost | Folder |
|---|---|---|---|---|
| `oeis-a088884`: a prime glued to its mirror image, and why $c - 2$ and $c + 2$ are never both prime ([OEIS A088884](https://oeis.org/A088884), known result) | [Level 2: High school](https://tomsihap.github.io/math-proofs/problems/oeis-a088884/) | formally verified | Claude Fable 5.2, 4.7 M tokens, $3.38 | [problems/oeis-a088884](problems/oeis-a088884) |
| `oeis-a307804`: column recurrence and production matrix of the triangle counting 2-regular digraphs ([OEIS A307804](https://oeis.org/A307804), known result) | [Level 4: Advanced](https://tomsihap.github.io/math-proofs/problems/oeis-a307804/) | proved | Claude Fable 5.2, Opus 5.5 and Sonnet 5.5, 9.9 M tokens, $9.56 | [problems/oeis-a307804](problems/oeis-a307804) |
| `oeis-a002378`: the positive integers $n$ for which $x \lfloor x \rfloor = n$ has no real solution are exactly the oblong numbers $m(m+1)$ with $m \ge 1$ ([OEIS A002378](https://oeis.org/A002378), known result) | [Level 2: High school](https://tomsihap.github.io/math-proofs/problems/oeis-a002378/) | proved | Claude Fable 5.2, Opus 5.5 and Sonnet 5.5, 59.0 M tokens, $18.54 | [problems/oeis-a002378](problems/oeis-a002378) |
| `sorting-zero-one`: a network of comparators that sorts every input of zeros and ones sorts every input from any totally ordered set ([Wikipedia](https://en.wikipedia.org/wiki/Sorting_network), known result) | [Level 2: High school](https://tomsihap.github.io/math-proofs/problems/sorting-zero-one/) | proved | Claude Fable 5.2, Opus 5.5 and Sonnet 5.5, 26.2 M tokens, $15.47 | [problems/sorting-zero-one](problems/sorting-zero-one) |
| `fermat-0-the-margin`: Fermat's Last Theorem, episode 0. All the Pythagorean triples $a^2 + b^2 = c^2$, by a line through the circle, and where the method stops for cubes (Euclid, [*Elements*, Book X](https://mathcs.clarku.edu/~djoyce/elements/bookX/propX29.html), known result; Fermat's theorem itself is cited, not proved) | [Level 2: High school](https://tomsihap.github.io/math-proofs/problems/fermat-0-the-margin/) | proved | Claude Fable 5.2, Opus 5.5 and Sonnet 5.5, 24.8 M tokens, $26.71 | [problems/fermat-0-the-margin](problems/fermat-0-the-margin) |
| `penney-game`: in Penney's game with words of three letters, the second player has an answer that wins with probability at least $2/3$ against every first choice ([Wikipedia](https://en.wikipedia.org/wiki/Penney%27s_game), known result) | [Level 2: High school](https://tomsihap.github.io/math-proofs/problems/penney-game/) | proved | Claude Fable 5.2, Opus 5.5 and Sonnet 5.5, 45.7 M tokens, $26.01 | [problems/penney-game](problems/penney-game) |

## Reading the cards

The cards are online at **<https://tomsihap.github.io/math-proofs/>**. The home page lists every problem with its
level and its fields of mathematics, and filters them by field, by level or by a search.

They are plain web pages with no dependency, served as they are in this repo. To read them offline, clone the repo
and run:

```bash
python3 -m http.server 8000
```

then open <http://localhost:8000/>.

## Languages

Everything written for a reader is in English and in French. On the site, a button in the top bar switches the
language (or add `?lang=fr` or `?lang=en` to the address). Each Markdown file has a French twin: `README.fr.md`,
`proof.fr.md`. English is the reference version: if the two versions disagree, the English one is right and the
French one has a mistake to report. Code, file names and the status vocabulary stay in English.

## Reading levels

The level rates the card: what you need to know to follow the explanation. It says nothing about how hard the
problem was to solve.

| Level | Name | What you need |
|---|---|---|
| 1 | Curious | Arithmetic only. No algebra, no notation to learn. |
| 2 | High school | School algebra, divisibility, remainders, a first idea of what a proof is. |
| 3 | Undergraduate | First years of university: induction, modular arithmetic, calculus, linear algebra. |
| 4 | Advanced | A full undergraduate course: generating functions, abstract algebra, analysis. |
| 5 | Research | Specialist background in the field of the problem. |

## Layout

```
index.html           home page of the site: every problem with its level and fields
site/                styles and scripts shared by the cards, and the list of problems
problems/<slug>/
  README.md          statement, source, status, level, result summary, provenance
  index.html         the explanation card, in English and French
  proof.md           the full proof (GitHub-flavoured Markdown, LaTeX math)
  README.fr.md       the same page in French
  proof.fr.md        the same proof in French
  scripts/           self-contained verification scripts (Python stdlib by default)
  lean/              Lean 4 proof, when there is one (optional)
docs/                how to write an explanation card
tools/               token accounting and repository checks
```

## Status vocabulary

- `in progress`: being worked on.
- `conjecture`: supported by computation only.
- `proof sketch`: an outline with unproved steps.
- `proved`: complete written proof, checked by computation where possible.
- `formally verified`: checked in Lean, Coq or similar.
- `refuted`: shown false.
- `abandoned`: no longer pursued.

## Honesty

Proofs and explanation cards here are written by language models. They are reviewed by a second model and are not
peer-reviewed by a mathematician unless stated. The cost figures are estimates at API list prices. Corrections are
welcome via issues.

Text and code are released under the MIT license. An image in the `img/` folder of a problem keeps its own
licence, which its caption on the card and the README of the problem give.
