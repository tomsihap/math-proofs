# OEIS A088884: proof of the two conjectural comments

**English** · [Français](proof.fr.md)

## Setting

For a natural number $n \ge 1$ with decimal digits $d_{L-1} \dots d_1 d_0$ (so $L \ge 1$ is the number of digits and
$d_{L-1} \ne 0$), write

$$n = \sum_{i=0}^{L-1} d_i \cdot 10^i, \qquad \mathrm{rev}(n) = \sum_{i=0}^{L-1} d_i \cdot 10^{L-1-i}, \qquad
s(n) = \sum_{i=0}^{L-1} d_i .$$

The concatenation of $n$ with its digit reversal is

$$c(n) = n \cdot 10^{L} + \mathrm{rev}(n).$$

For $n = 0$ the digit list is empty, $L = 0$ and $c(0) = 0$. This is the function `concatRev` of the Lean statement.
Example: $c(53) = 53 \cdot 100 + 35 = 5335$.

A088884 lists the primes $p$ such that $c(p) - 2$ is prime. Its entry carries two unproved comments:

1. except for 3, all terms are of the form $6k - 1$;
2. $c(p) - 2$ and $c(p) + 2$ are never both prime.

Both follow from one congruence modulo 3.

## Lemmas

**Lemma 1.** For every natural number $n$, $c(n) \equiv 2n \pmod 3$.

*Proof.* Since $10 \equiv 1 \pmod 3$, every power of 10 is congruent to 1 modulo 3. Hence

$$n = \sum_i d_i \cdot 10^i \equiv \sum_i d_i = s(n), \qquad
\mathrm{rev}(n) = \sum_i d_i \cdot 10^{L-1-i} \equiv \sum_i d_i = s(n) \pmod 3,$$

so $\mathrm{rev}(n) \equiv n \pmod 3$. Also $n \cdot 10^L \equiv n \pmod 3$. Adding the two,
$c(n) = n \cdot 10^L + \mathrm{rev}(n) \equiv 2n \pmod 3$. For $n = 0$ both sides are 0. $\blacksquare$

**Lemma 2.** For every $n \ge 2$, $c(n) \ge 20$.

*Proof.* A number $n \ge 2$ has $L \ge 1$ digits, so $10^L \ge 10$ and
$c(n) \ge n \cdot 10^L \ge 2 \cdot 10 = 20$. $\blacksquare$

**Lemma 3.** If $3 \mid m$ and $m \ge 4$, then $m$ is not prime.

*Proof.* 3 is a divisor of $m$ different from 1 and from $m$. $\blacksquare$

## Theorem 1

**Theorem 1.** Let $p$ be a prime with $p \ne 3$ such that $c(p) - 2$ is prime. Then $p \equiv 5 \pmod 6$.

*Proof.* By Lemma 2, $c(p) \ge 20$, so $c(p) - 2 \ge 18$.

*Step 1.* $p$ is not divisible by 3: a prime divisible by 3 equals 3, which is excluded.

*Step 2.* $p \not\equiv 1 \pmod 3$. Indeed, if $p \equiv 1 \pmod 3$, Lemma 1 gives $c(p) \equiv 2 \pmod 3$, so $3 \mid c(p) - 2$.
As $c(p) - 2 \ge 18$, Lemma 3 says $c(p) - 2$ is not prime, a contradiction.

So $p \equiv 2 \pmod 3$.

*Step 3.* $p$ is odd. If $p = 2$ then $c(2) = 22$ and $c(2) - 2 = 20$ is not prime. So $p$ is an odd prime.

An odd number congruent to 2 modulo 3 is congruent to 5 modulo 6. $\blacksquare$

The exclusion of 3 is necessary: $c(3) - 2 = 31$ is prime, so 3 is a term, and $3 \not\equiv 5 \pmod 6$.

## Theorem 2

**Theorem 2.** For every prime $p$, the numbers $c(p) - 2$ and $c(p) + 2$ are not both prime.

*Proof.* By Lemma 2, $c(p) - 2 \ge 18$ and $c(p) + 2 \ge 22$. Split on $p$ modulo 3, using Lemma 1.

- $p \equiv 1 \pmod 3$: $c(p) \equiv 2$, so $3 \mid c(p) - 2$, which is not prime by Lemma 3.
- $p \equiv 2 \pmod 3$: $c(p) \equiv 4 \equiv 1$, so $3 \mid c(p) + 2$, which is not prime by Lemma 3.
- $p \equiv 0 \pmod 3$: then $p = 3$, $c(3) = 33$ and $c(3) + 2 = 35 = 5 \cdot 7$ is not prime.

In each case at least one of the two numbers is not prime. $\blacksquare$

The Lean statement writes Theorem 2 as two implications ("if $c(p) - 2$ is prime then $c(p) + 2$ is not", and the
converse direction). Each is a restatement of "not both prime".

## Corollary for the companion sequence

[A088883](https://oeis.org/A088883) is the same construction with $+2$ in place of $-2$. The same argument gives its
residue class. This corollary is not part of the Lean statement and is not formally verified.

**Corollary.** Let $p$ be a prime such that $c(p) + 2$ is prime. Then $p \equiv 1 \pmod 6$.

*Proof.* If $p \equiv 2 \pmod 3$ then $3 \mid c(p) + 2 \ge 22$, which is not prime by Lemma 3. If $p = 3$ then
$c(p) + 2 = 35$ is not prime. So $p \equiv 1 \pmod 3$. In particular $p \ne 2$, so $p$ is odd. An odd number
congruent to 1 modulo 3 is congruent to 1 modulo 6. $\blacksquare$

Theorem 1 and the Corollary together give Theorem 2 again: a prime $p$ with both $c(p) - 2$ and $c(p) + 2$ prime
would satisfy $p \equiv 1 \pmod 6$ by the Corollary, hence $p \ne 3$, and then $p \equiv 5 \pmod 6$ by Theorem 1,
which is impossible.

## Correspondence with the Lean statement

The Lean statement (`statements/oeis-a088884.lean` in `lefttosolve2/open-math-agents`) defines

```lean
def concatRev (p : ℕ) : ℕ :=
  p * 10 ^ (Nat.digits 10 p).length + Nat.ofDigits 10 (Nat.digits 10 p).reverse
```

`Nat.digits 10 p` is the little-endian digit list $[d_0, \dots, d_{L-1}]$ (empty for $p = 0$), its length is $L$, and
`Nat.ofDigits 10` of the reversed list is $\sum_i d_{L-1-i} \cdot 10^i = \mathrm{rev}(p)$. So `concatRev p` is
$c(p)$.

The statement uses truncated subtraction on natural numbers in `concatRev p - 2`. By Lemma 2 this is the ordinary
subtraction for every prime $p$.

The Lean proof in [`lean/oeis-a088884.lean`](lean/oeis-a088884.lean) follows the same steps: `concatRev_mod_three` is
Lemma 1, `concatRev_ge` is Lemma 2, `not_prime_of_three_dvd` is Lemma 3.
