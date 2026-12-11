# oeis-a002378

**English** · [Français](README.fr.md)

**Status:** `proved` (known result: see below)

**Explanation card:** [read it online](https://tomsihap.github.io/math-proofs/problems/oeis-a002378/) (source:
[`index.html`](index.html)), **Level:** 2 (High school). Interactive. To read it offline, see the root
[`README.md`](../../README.md#reading-the-cards).

**Source:** [OEIS A002378](https://oeis.org/A002378).

**This result was already observed, and very likely already proved.** The statement is a comment in the OEIS entry
by Melvin Peralta, dated 14 April 2016, worded as an observation ("It appears that"). The entry links to an article
by the same author, published after the comment: Lee Melvin Peralta, "Solutions to the Equation [x]x = n",
*The Mathematics Teacher* 111 (2), October 2017, pp. 150-154,
[doi:10.5951/mathteacher.111.2.0150](https://doi.org/10.5951/mathteacher.111.2.0150). Its title is the equation
studied here, and it very likely contains this result. The run could not read it (the publisher's page refused
access), and the proof here was written without it. So this repo makes no claim of priority: `proved` describes our
own complete write-up.

## Statement

[A002378](https://oeis.org/A002378) is the sequence of the oblong numbers $a(m) = m(m+1)$: 0, 2, 6, 12, 20, 30, 42, ...
The comment says that, except for $a(0) = 0$, these are the positive integers $n$ for which $x \lfloor x \rfloor = n$
has no real solution $x$. The floor of a negative number is taken downwards, so that $x = -3/2$ gives
$(-3/2) \cdot (-2) = 3$.

**Theorem.** Let $n \ge 1$ be an integer. The equation $x \lfloor x \rfloor = n$ has a real solution $x$ if and only
if $n$ is not of the form $m(m+1)$ with $m$ an integer, $m \ge 1$.

## Result

The statement is true. On each interval $k \le x < k+1$ the floor is the constant $k$, so $x \lfloor x \rfloor = kx$
is linear there. For $k \ge 1$ it takes exactly the values of $[k^2, k^2 + k)$, and for $k = -j \le -1$ exactly the
values of $(j^2 - j, j^2]$. For each $m \ge 1$ the two intervals with $k = m$ and $k = -m$ together cover
$(m(m-1), m(m+1))$ and miss both ends, and an integer $n$ with $m(m-1) < n \le m(m+1)$ can only come from these two. [`proof.md`](proof.md) gives the full proof:
three lemmas, then Theorem 1, which lists all the solutions for every $n \ge 1$, and Theorem 2, the comment.
[`index.html`](index.html) explains the argument step by step, with figures.

Theorem 1 also shows that negative $x$ are needed (3 is reached only by $x = -3/2$), and that $n$ has two solutions
exactly when it is a perfect square.

## Verification

Computation (a check, not a proof):

```bash
python3 problems/oeis-a002378/scripts/verify.py
```

Standard library only, exact arithmetic, a few seconds. It checks the three lemmas on sample points, Theorem 1 by a
full search over the possible floors for $n \le 3000$ and a search bounded by Lemma 1 for $n \le 50000$, Theorem 2,
a direct grid of fractions $x$, the OEIS data, the remarks of `proof.md`, and two negative controls. See the script
header for the full list. Verdict on 11 December 2026: `all checks passed`, exit code 0.

```bash
python3 problems/oeis-a002378/scripts/crosscheck.py
```

An independent check, written without sight of the proof: for every $n \le 150000$ it searches all possible floors
exhaustively and compares the $n$ without solution with the oblong numbers, then runs four controls that must fail.
Verdict on 11 December 2026: 386 integers without solution, all oblong, all oblong numbers of the range present,
every control rejected, `RESULT: PASS`, exit code 0.

## Review

This problem was handled by an unattended daily run: nobody chose it, and no person has checked the proof. The proof
was attacked by a referee on Claude Opus 5.5 (fresh context, asked to find errors), which passed it with no error and
no major issue. The cross-check script was written by Claude Sonnet 5.5 without sight of the proof, and passed. Card
reviewed by an Opus 5.5 card referee, a Sonnet 5.5 language referee and a Sonnet 5.5 page tester. No mathematician
has reviewed any of this.

## Provenance

| | |
|---|---|
| Models | Claude Fable 5.2 (the proof), Claude Opus 5.5 and Claude Sonnet 5.5 (the other phases), in Claude Code, in an unattended daily run |
| Date | 11 December 2026 |
| Tokens | 59.0 million: 762 fresh input, 2,531,416 cache write, 56,150,151 cache read, 279,636 output |
| Cost | about $18.54 (estimate at API list prices of 3 November 2026) |
| Model time | 31 minutes of wall-clock time, one session and its subagents (11:42 to 12:13 UTC) |
| Human contribution | none in the run; the owner set up the procedure of the daily run |

These figures cover the whole run, from the search for a problem to the reviews of the card, over the session that
ran it and its subagents. They leave out the earlier sessions in which the owner and a model set up the procedure,
the shared files of the site and the tools. Measured with [`tools/session_usage.py`](../../tools/session_usage.py)
on the session logs.
