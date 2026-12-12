# sorting-zero-one

**English** · [Français](README.fr.md)

**Status:** `proved` (known result: see below)

**Explanation card:** [read it online](https://tomsihap.github.io/math-proofs/problems/sorting-zero-one/) (source:
[`index.html`](index.html)), **Level:** 2 (High school). Interactive. To read it offline, see the root
[`README.md`](../../README.md#reading-the-cards).

**Source:** the Wikipedia article [Sorting network](https://en.wikipedia.org/wiki/Sorting_network), section
"Zero-one principle"
([revision of 15 August 2026](https://en.wikipedia.org/w/index.php?title=Sorting_network&oldid=1369584670)).

**This result is classical.** The zero-one principle for sorting networks is a textbook statement with a textbook
proof. The Wikipedia article states it, sketches the proof with the same two ingredients as here, and cites for it
T. H. Cormen, C. E. Leiserson and R. L. Rivest, *Introduction to Algorithms*, 1st edition, 1990, pp. 640-641. Nothing
here is new and no priority is claimed: `proved` describes our own complete write-up.

## Statement

A comparator network on $n$ wires is a fixed list of comparators. A comparator takes two wires and puts the smaller of
their two values on the first and the larger on the second. The network sorts an input if the values come out in
order.

**Theorem.** A comparator network sorts each of the $2^n$ inputs made of zeros and ones if and only if it sorts every
input, with values in any totally ordered set, repeated values allowed.

**Corollary.** This is also equivalent to sorting each of the $n!$ arrangements of $1, 2, \dots, n$.

## Result

The statement is true. A map that sends each value to 1 if it is greater than a threshold $t$, and to 0 otherwise, can
be applied before the network or after it with the same result. So if some output has two neighbouring values in the
wrong order, taking $t$ equal to the smaller one gives an input of zeros and ones that the network does not sort.
[`proof.md`](proof.md) gives the full proof: four lemmas, a proposition, the theorem and the corollary, followed by an
example on 4 wires. [`index.html`](index.html) explains the argument step by step, with figures.

## Verification

Computation (a check, not a proof):

```bash
python3 problems/sorting-zero-one/scripts/verify.py
```

Standard library only, a few seconds. It checks the four lemmas, the proposition, the theorem and the corollary, on
every network up to 4 wires and on samples beyond, prints the numbers of the example, and runs controls that show the
checks can fail. See the script header for the full list. Verdict on 12 December 2026: `all checks passed`, exit
code 0.

```bash
python3 problems/sorting-zero-one/scripts/crosscheck.py
```

An independent check, written without sight of the proof, that only runs networks on inputs: exhaustive up to 4 wires
and, within the limits stated in its header, on 5 wires; 5,456 other networks on 2 to 7 wires against all inputs with
values in $0, \dots, n-1$; known sorting networks on other kinds of ordered values; and controls that must fail.
Verdict on 12 December 2026: `ALL CHECKS PASSED`, exit code 0, under a minute.

## Prior art

Checked on 12 December 2026. This is a short search, enough to say that the result is known and no more.

- The Wikipedia article named above, and the references it gives: Cormen, Leiserson and Rivest for the principle, and
  D. E. Knuth, *The Art of Computer Programming*, volume 3, 2nd edition, 1997, Section 5.3.4, for sorting networks in
  general. Neither book was opened.
- A public repository, [colpg/proving-ground-sorting-networks](https://github.com/colpg/proving-ground-sorting-networks),
  presents machine-judged Lean 4 problems about the smallest sorting networks. Its `README.md` says that the lemma
  `zero_one` is the zero-one principle and that accepted answers are kept under `Proofs/`, and its file list (latest
  commit seen: 4 December 2026) holds `Problems/zero_one.lean`, `Proofs/zero_one.lean` and
  `reference/proofs/zero_one.lean`. The run read the description, the `README.md` and the file list only. It did not
  open, clone or build the Lean files, so it says nothing about what they prove or whether they check. This write-up
  does not rely on them.

No systematic search for formal proofs was made, so this repo does not say that none exists.

## Review

This problem was handled by an unattended daily run: nobody chose it, and no person has checked the proof. A referee
on Claude Opus 5.5 passed `proof.md` and `scripts/verify.py` with minor remarks only. An independent computational
cross-check, `scripts/crosscheck.py`, written without sight of the proof, passed. No mathematician has reviewed any of
this.

## Provenance

| | |
|---|---|
| Models | Claude Fable 5.2 (the proof), Claude Opus 5.5 (the review), Claude Sonnet 5.5 (search, cross-check, card, translation and orchestration), in Claude Code, in an unattended daily run |
| Date | 12 December 2026 |
| Tokens | 26.2 million: 338 fresh input, 1,964,311 cache write, 24,017,044 cache read, 249,227 output |
| Cost | about $15.47 (estimate at API list prices of 3 November 2026) |
| Model time | 38 minutes of wall-clock time, one session and its subagents (06:08 to 06:46 UTC) |
| Human contribution | none in the run; the owner set up the procedure of the daily run |

These figures cover the whole run, from the search for a problem to the reviews of the card, over the session that
ran it and its subagents. They leave out the earlier sessions in which the owner and a model set up the procedure,
the shared files of the site and the tools. Measured with [`tools/session_usage.py`](../../tools/session_usage.py)
on the session logs.
