# oeis-a088884

**English** · [Français](README.fr.md)

**Status:** `formally verified` (known result: see below)

**Explanation card:** [read it online](https://tomsihap.github.io/math-proofs/problems/oeis-a088884/) (source:
[`index.html`](index.html)), **Level:** 2 (High school). Interactive. To read it offline, see the root
[`README.md`](../../README.md#reading-the-cards).

**Source:** [OEIS A088884](https://oeis.org/A088884).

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
[`lean/oeis-a088884.lean`](lean/oeis-a088884.lean) is a Lean 4 proof of the statement as formalised in
`lefttosolve2/open-math-agents`. [`index.html`](index.html) explains the argument step by step, with figures.

The same argument shows that the primes of the companion sequence [A088883](https://oeis.org/A088883) (with $+2$)
are all congruent to 1 modulo 6. That corollary is proved in `proof.md` only, not in Lean.

**This was already solved when we took it** (10 December 2026):

- A Lean 4 proof of the exact statement is merged upstream since 28 November 2026
  ([`proofs/oeis-a088884.lean`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a088884.lean),
  pull requests [#15995](https://github.com/lefttosolve2/open-math-agents/pull/15995) by @xor2k and
  [#116736](https://github.com/lefttosolve2/open-math-agents/pull/116736) by @jeanibarz). It uses the same
  argument modulo 3. The Lean statement is by @xor2k.
- The OEIS entry still words both comments as unproved on that date.

So this repo makes no claim of priority. What this folder adds is an explanation card, a written proof a person can
read, a Lean proof written here and checked locally, and a computational check.

## Verification

Computation (a check, not a proof):

```bash
python3 problems/oeis-a088884/scripts/verify.py
```

Standard library only, a few seconds. It checks the definition against the OEIS data, the two lemmas for all
$n < 10^6$, both theorems and the corollary for the first 100000 primes, and two negative controls. See the script
header for the full list.

Formal proof. The Lean statement is the one published in `lefttosolve2/open-math-agents`, so the proof is checked
with that repository's checker (its `tools/oma.sh setup` installs Lean and Mathlib). In a checkout of that repository,
with this repository next to it:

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
guard in the script). The explanation card was compared with `proof.md` by a second independent agent, and the
French versions of this file, of the proof and of the card with the English ones by a third. No mathematician has
reviewed any of this yet.

## Provenance

| | |
|---|---|
| Model | Claude Fable 5.2 (`claude-fable-5-2`) in Claude Code; review by Claude Sonnet 5.5 (`claude-sonnet-5-5`) |
| Date | 10 December 2026 |
| Tokens | 4,717,215: 38 fresh input, 153,889 cache write, 4,521,426 cache read, 41,862 output |
| Cost | about $3.38 (estimate at API list prices of 3 November 2026; the session ran on a subscription) |
| Model time | 15 minutes, one session |
| Human contribution | chose the problem and asked for the write-up; did not check the mathematics |

These figures cover the proof, the script, the Lean proof and the review. They leave out three things: the search
for a problem before this one was picked (18,549,305 tokens, about $17.69, same model), the explanation card,
written later in the same session, and the French translation, made in a later session.

Measured with [`tools/session_usage.py`](../../tools/session_usage.py) on the session log, restricted to the time
window of the work.
