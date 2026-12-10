# oeis-a307804

**English** · [Français](README.fr.md)

**Status:** `proved` (known result: see below)

**Explanation card:** [read it online](https://tomsihap.github.io/math-proofs/problems/oeis-a307804/) (source:
[`index.html`](index.html)), **Level:** 4 (Advanced). Interactive. To read it offline, see the root
[`README.md`](../../README.md#reading-the-cards).

**Source:** [OEIS A307804](https://oeis.org/A307804).

## Statement

A307804 is the triangle $T(n,k)$ counting labelled 2-regular digraphs (loops and multiple arcs allowed) on $n$ nodes
with $k$ components. Its e.g.f. is $\exp(t F(x))$ with $F(x) = \sum_{n \ge 1} b(n) x^n / n!$, where $b$ = A123543 counts
the connected ones. Mikhail Kurkov conjectured (March 2025), for this $b$ and for any sequence with $b(1) = 1$:

1. **Column recurrence.** For $1 \le k < n$, with $T(n,n) = 1$:
   $$T(n,k) = \frac{1}{n-k} \sum_{j=2}^{n-k+1} c(j-1) \binom{n}{j} T(n-j+1,k),$$
   where $c(n) = n b(n+1) - \sum_{j=1}^{n-1} \binom{n+1}{j+1} b(n-j+1) c(j)$.
2. **Production matrix.** $T(n+1,k+1) = \sum_{j=k}^{n} \binom{j}{k} d(j-k) T(n,j)$, where $d(n)$ is the inverse
   refined Eulerian polynomial $E_n^{(-1)}$ of [A356145](https://oeis.org/A356145) at $a_k = b(k+1)$.

## Result

Both statements are true. [`proof.md`](proof.md) gives a complete proof with formal power series, in the generality of
the Lean statement (any rational $b$ with $b(1)=1$, then the graph case). The two key identities are
$G F' = xF' - F$ for the e.g.f. $G$ of $c$, and $R \circ F = F'$ for the e.g.f. $R$ of $d$.
[`index.html`](index.html) explains the argument step by step, with figures.

**This was already solved when we took it** (10 December 2026):

- OEIS records the conjectures as true since 17 April 2026, pointing to MathOverflow: a proof of the
  [column recurrence](https://mathoverflow.net/a/510377) and an outline for the
  [production matrix](https://mathoverflow.net/a/490571).
- A Lean 4 proof of the exact statement is merged upstream
  ([`proofs/oeis-a307804.lean`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a307804.lean),
  1 December 2026), by another contributor, in the `lefttosolve2/open-math-agents` repository.

So this repo makes no claim of priority, and no formal verification was done here. What this folder adds is an
explanation card, a self-contained written proof and an exact computational check.

## Verification

```bash
python3 problems/oeis-a307804/scripts/verify.py
```

Exact rational arithmetic, standard library only, a few seconds. It checks the lemmas and the three claims on random
sequences with $b(1)=1$, the graph case by brute-force enumeration ($n \le 6$) and against the OEIS data, and three
negative controls. See the script header for the full list.

## Review

The proof was refereed by an independent agent (fresh context, asked to look for errors). It found the proof of the
three claims correct and sufficient for the Lean statement, and its remarks on the proof and on the script are
incorporated. The explanation card was compared with `proof.md` by a second independent agent, and the French
versions of this file, of the proof and of the card with the English ones by others. No human has reviewed this yet.

## Provenance

| | |
|---|---|
| Model | Claude Fable 5.2 (`claude-fable-5-2`) in Claude Code, with subagents on Claude Opus 5.5 and Claude Sonnet 5.5 |
| Date | 10 December 2026 |
| Tokens | 9,924,520: 112 fresh input, 434,392 cache write, 9,398,250 cache read, 91,766 output |
| Cost | about $9.56 (estimate at API list prices of 3 November 2026; the session ran on a subscription) |
| Model time | 52 minutes, one session |
| Human contribution | chose the problem; did not check the mathematics |

These figures cover the whole session, which also set up this repository. They leave out the explanation card
and the French translation, made in later sessions. Measured with
[`tools/session_usage.py`](../../tools/session_usage.py) on the session log.
