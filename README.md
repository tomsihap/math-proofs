# math-proofs

An experiment in LLM-assisted mathematics: an AI agent attacks an open or semi-open problem (often from [OEIS](https://oeis.org) or [lefttosolve.com](https://lefttosolve.com)), explores it computationally, writes a proof, and the result is kept here with an honest status.

## Problems

| Problem | Source | Status | Folder |
|---|---|---|---|
| `oeis-a307804`: column recurrence and production matrix of A307804 (known result, already proved elsewhere) | [OEIS A307804](https://oeis.org/A307804) via [lefttosolve.com](https://lefttosolve.com/p/oeis-a307804) | proved | [problems/oeis-a307804](problems/oeis-a307804) |
| `oeis-a088884`: residue class and exclusivity for primes concatenated with their reversal (known result, already proved elsewhere) | [OEIS A088884](https://oeis.org/A088884) via [lefttosolve.com](https://lefttosolve.com/p/oeis-a088884) | formally verified | [problems/oeis-a088884](problems/oeis-a088884) |

## Layout

```
problems/<slug>/
  README.md   statement, source link, status, result summary
  proof.md    the full proof (GitHub-flavoured Markdown, LaTeX math)
  scripts/    self-contained verification scripts (Python stdlib by default)
  lean/       Lean 4 proof, when there is one (optional)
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

Proofs here are written by LLMs and are not peer-reviewed unless stated. Corrections are welcome via issues.

Text and code are released under the MIT license.
