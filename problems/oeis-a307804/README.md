# oeis-a307804

**Status:** `proved` (known result: see below)

**Source:** [OEIS A307804](https://oeis.org/A307804), as listed on
[lefttosolve.com/p/oeis-a307804](https://lefttosolve.com/p/oeis-a307804).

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

**This was already solved when we took it** (10 December 2026):

- OEIS records the conjectures as true since 17 April 2026, pointing to MathOverflow: a proof of the
  [column recurrence](https://mathoverflow.net/a/510377) and an outline for the
  [production matrix](https://mathoverflow.net/a/490571).
- A Lean 4 proof of the exact statement is merged upstream
  ([`proofs/oeis-a307804.lean`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a307804.lean),
  1 December 2026), by another contributor. The lefttosolve page still listed the problem as open.

So nothing was submitted to lefttosolve from this repo, and no formal verification was done here. What this folder adds
is a self-contained written proof and an exact computational check.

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
incorporated. No human has reviewed this yet.
