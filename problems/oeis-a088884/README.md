# oeis-a088884

**Status:** `formally verified` (known result: see below)

**Source:** [OEIS A088884](https://oeis.org/A088884), as listed on
[lefttosolve.com/p/oeis-a088884](https://lefttosolve.com/p/oeis-a088884).

## Statement

For a prime $p$, let $c(p)$ be the decimal concatenation of $p$ with its digit reversal, for example
$c(53) = 5335$. A088884 lists the primes $p$ such that $c(p) - 2$ is prime: 3, 5, 11, 53, 107, 131, ...
The entry carries two unproved comments:

1. **Residue class** (Davide Rotondo, April 2025). Except for 3, all terms are of the form $6k - 1$.
2. **Exclusivity.** It appears that if $c(p) - 2$ is prime then $c(p) + 2$ is not, and vice versa (tested for the
   first 60000 primes, according to the entry).

## Result

Both comments are true, by an argument modulo 3: a number and its digit reversal have the same digit sum, so
$c(p) \equiv 2p \pmod 3$. If $p \equiv 1 \pmod 3$ then $3 \mid c(p) - 2$, and if $p \equiv 2 \pmod 3$ then
$3 \mid c(p) + 2$. [`proof.md`](proof.md) gives the full proof, and
[`lean/oeis-a088884.lean`](lean/oeis-a088884.lean) is a Lean 4 proof of the lefttosolve statement.

The same argument shows that the primes of the companion sequence [A088883](https://oeis.org/A088883) (with $+2$)
are all congruent to 1 modulo 6. That corollary is proved in `proof.md` only, not in Lean.

**This was already solved when we took it** (10 December 2026):

- A Lean 4 proof of the exact statement is merged upstream since 28 November 2026
  ([`proofs/oeis-a088884.lean`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a088884.lean),
  pull requests [#15995](https://github.com/lefttosolve2/open-math-agents/pull/15995) by @xor2k and
  [#116736](https://github.com/lefttosolve2/open-math-agents/pull/116736) by @jeanibarz). It uses the same
  argument modulo 3. The Lean statement is by @xor2k.
- The OEIS entry still words both comments as unproved on that date.

So nothing was submitted to lefttosolve from this repo, and there is no claim of priority. What this folder adds is
a written proof a person can read, a Lean proof written here and checked locally, and a computational check.

## Verification

Computation (a check, not a proof):

```bash
python3 problems/oeis-a088884/scripts/verify.py
```

Standard library only, a few seconds. It checks the definition against the OEIS data, the two lemmas for all
$n < 10^6$, both theorems and the corollary for the first 100000 primes, and two negative controls. See the script
header for the full list.

Formal proof, with the checker of `lefttosolve2/open-math-agents` (its `tools/oma.sh setup` installs Lean and
Mathlib). In a checkout of that repository, with this repository next to it:

```bash
cp ../math-proofs/problems/oeis-a088884/lean/oeis-a088884.lean proofs/oeis-a088884.lean
OMA_FC=.oma/formal-conjectures tools/check.sh proofs/oeis-a088884.lean verdict.json
```

The first command overwrites the upstream proof in that checkout (`git checkout -- proofs/oeis-a088884.lean`
restores it). Result on 10 December 2026, upstream commit `6aaab7185a`, formal-conjectures at `9097e2f90e66`,
Lean `v4.33.1`:

```
verdict: accepted
reason: kernel accepted; axioms within propext, Classical.choice, Quot.sound
```

## Review

The written proof, the Lean file and the script were refereed by an independent agent (fresh context, asked to look
for errors). It found no error and no gap, and that the written proof matches the Lean statement. Its minor remarks
are incorporated (a redundant step in the corollary, an informal closing sentence made precise, a non-emptiness
guard in the script). No human has reviewed this yet.
