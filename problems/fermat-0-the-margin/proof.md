# Fermat, episode 0. The margin: all the Pythagorean triples

**English** · [Français](proof.fr.md)

## What is proved here, and what is not

Fermat's Last Theorem says that for every integer $n \ge 3$ there are no positive integers $x, y, z$ with
$x^n + y^n = z^n$. It was proved by Andrew Wiles, with a step written with Richard Taylor
([Wiles 1995](https://doi.org/10.2307/2118559), [Taylor and Wiles 1995](https://doi.org/10.2307/2118560)).
**This file does not prove it**, and nothing below depends on it.

This file treats the exponent $2$, which the theorem leaves out: Theorem 1 lists all the solutions of
$a^2 + b^2 = c^2$ in positive integers. The result is classical: a rule that produces such triples is in Euclid's
*Elements* (Book X, Lemma 1 before Proposition 29). Sections 5 and 6 then show what changes for the
method when the exponent $2$ becomes $3$: Proposition 4 and Proposition 5 are proved, and Section 7 reports a finite computation,
which is evidence and not a proof.

## 1. Statement

A *Pythagorean triple* is a triple $(a, b, c)$ of positive integers with $a^2 + b^2 = c^2$. It is *primitive* when
$\gcd(a, b, c) = 1$.

**Theorem 1.**

1. Let $m > n \ge 1$ be coprime integers, one even and one odd. Then $(m^2 - n^2, 2mn, m^2 + n^2)$ is a
   primitive Pythagorean triple, and its second entry is even.
2. Let $(a, b, c)$ be a primitive Pythagorean triple with $b$ even. Then there is exactly one pair of coprime
   integers $m > n \ge 1$, one even and one odd, with $a = m^2 - n^2$, $b = 2mn$ and $c = m^2 + n^2$.
3. In a primitive Pythagorean triple $(a, b, c)$, exactly one of $a$ and $b$ is even. So every Pythagorean triple
   is $(k(m^2 - n^2), 2kmn, k(m^2 + n^2))$ or $(2kmn, k(m^2 - n^2), k(m^2 + n^2))$, for exactly one of the two
   forms and exactly one triple of integers $(k, m, n)$ with $k \ge 1$ and $m > n \ge 1$ coprime, one even and one
   odd.

**Corollary 2.** There are infinitely many primitive Pythagorean triples.

## 2. Parity

**Lemma 1.** Let $(a, b, c)$ be a primitive Pythagorean triple. Then $a$, $b$, $c$ are pairwise coprime, exactly
one of $a$ and $b$ is even, and $c$ is odd.

*Proof.* Suppose a prime $p$ divides two of the three numbers. By $a^2 + b^2 = c^2$ it divides the square of the
third one, hence the third one, and then $p$ divides $\gcd(a, b, c) = 1$, which is impossible. So the three numbers
are pairwise coprime; in particular $a$ and $b$ are not both even.

The square of an even number is divisible by $4$, and the square of an odd number $2j + 1$ is
$4j(j + 1) + 1$, which leaves the remainder $1$ when divided by $4$. If $a$ and $b$ were both odd, $c^2 = a^2 + b^2$
would leave the remainder $2$, which no square does. So exactly one of $a$ and $b$ is even. Then $c^2 = a^2 + b^2$
is odd, and so is $c$. $\blacksquare$

## 3. The chord through the point $(-1, 0)$

**Lemma 2.** Let $(x, y)$ be a pair of real numbers with $x^2 + y^2 = 1$ and $x \ne -1$, and put
$t = \frac{y}{x + 1}$. Then

$$x = \frac{1 - t^2}{1 + t^2}, \qquad y = \frac{2t}{1 + t^2}.$$

Conversely, for every real number $t$, the pair given by these two formulas satisfies $x^2 + y^2 = 1$ and
$x \ne -1$, and $\frac{y}{x + 1} = t$. In particular $x$ and $y$ are both rational if and only if $t$ is rational.

*Proof.* By the definition of $t$ we have $y = t(x + 1)$. Put this in $x^2 + y^2 = 1$, written as
$(x - 1)(x + 1) + y^2 = 0$:

$$(x - 1)(x + 1) + t^2 (x + 1)^2 = 0.$$

Since $x + 1 \ne 0$ we may divide by it: $(x - 1) + t^2 (x + 1) = 0$, that is $x (1 + t^2) = 1 - t^2$. This gives
the formula for $x$. Then $x + 1 = \frac{2}{1 + t^2}$ and $y = t(x + 1) = \frac{2t}{1 + t^2}$.

Conversely, for the pair given by the formulas,

$$x^2 + y^2 = \frac{(1 - t^2)^2 + 4t^2}{(1 + t^2)^2} = \frac{(1 + t^2)^2}{(1 + t^2)^2} = 1,$$

and $x + 1 = \frac{2}{1 + t^2}$ is not $0$, and $\frac{y}{x + 1} = t$. If $t$ is rational, the formulas give
rational $x$ and $y$; if $x$ and $y$ are rational, so is $t = \frac{y}{x + 1}$. $\blacksquare$

In a picture: $t$ is the slope of the line through $(-1, 0)$ and $(x, y)$. The line meets the circle in exactly
one other point, and a rational slope gives a rational point.

## 4. Proof of Theorem 1

**Part 1.** Let $m > n \ge 1$ be coprime, one even and one odd, and put $a = m^2 - n^2$, $b = 2mn$,
$c = m^2 + n^2$. The three numbers are positive integers, $b$ is even, and

$$a^2 + b^2 = (m^2 - n^2)^2 + 4m^2n^2 = (m^2 + n^2)^2 = c^2.$$

Let $g = \gcd(a, c)$. Then $g$ divides $c + a = 2m^2$ and $c - a = 2n^2$, so $g$ divides
$\gcd(2m^2, 2n^2) = 2 \gcd(m^2, n^2) = 2$, because $m$ and $n$ are coprime. And $c = m^2 + n^2$ is odd, because one
of $m$, $n$ is even and the other is odd. So $g = 1$, and $\gcd(a, b, c) = 1$.

**Part 2, existence.** Let $(a, b, c)$ be a primitive Pythagorean triple with $b$ even. The point
$\left(\frac{a}{c}, \frac{b}{c}\right)$ satisfies $x^2 + y^2 = 1$, and $x = \frac{a}{c} > 0$. Its number $t$ of
Lemma 2 is

$$t = \frac{b/c}{a/c + 1} = \frac{b}{a + c}.$$

It is a positive rational number, and $t < 1$ because $b < c < a + c$. Write $t = \frac{n}{m}$ in lowest terms: $m$
and $n$ are coprime integers with $m > n \ge 1$. Lemma 2 gives, after multiplying numerator and denominator by $m^2$,

$$\frac{a}{c} = \frac{m^2 - n^2}{m^2 + n^2}, \qquad \frac{b}{c} = \frac{2mn}{m^2 + n^2}.$$

By Lemma 1 the fraction $\frac{a}{c}$ is in lowest terms. Let $g = \gcd(m^2 - n^2, m^2 + n^2)$. As in Part 1, $g$
divides $2m^2$ and $2n^2$, so $g$ is $1$ or $2$. Since $m$ and $n$ are coprime, they are not both even. Two cases
remain.

- First case: one of $m$, $n$ is even and the other is odd. Then $m^2 + n^2$ is odd and $g = 1$. Two equal fractions in
  lowest terms with positive denominators have the same numerator and the same denominator: $a = m^2 - n^2$ and
  $c = m^2 + n^2$. Then $b = c \cdot \frac{2mn}{m^2 + n^2} = 2mn$.
- Second case: both $m$ and $n$ are odd. Then $m^2 - n^2$ and $m^2 + n^2$ are both even and $g = 2$, so
  $c = \frac{m^2 + n^2}{2}$ and $b = c \cdot \frac{2mn}{m^2 + n^2} = mn$, which is odd. This contradicts the
  hypothesis that $b$ is even, so this case does not occur.

**Part 2, uniqueness.** Suppose $a = m^2 - n^2$, $b = 2mn$, $c = m^2 + n^2$ with $m > n \ge 1$ coprime. Then

$$\frac{b}{a + c} = \frac{2mn}{2m^2} = \frac{n}{m},$$

and this fraction is in lowest terms. So $m$ and $n$ are the denominator and the numerator of the fraction
$\frac{b}{a + c}$ in lowest terms: the triple determines them.

**Part 3.** The first sentence is Lemma 1. Let $(A, B, C)$ be any Pythagorean triple and $k = \gcd(A, B, C)$. Then
$\left(\frac{A}{k}, \frac{B}{k}, \frac{C}{k}\right)$ is a primitive Pythagorean triple. If its second entry is even,
Part 2 writes it as $(m^2 - n^2, 2mn, m^2 + n^2)$; otherwise its first entry is even, and Part 2 applied to the
triple with its first two entries exchanged writes it as $(2mn, m^2 - n^2, m^2 + n^2)$.

For uniqueness, suppose $(A, B, C)$ is $k'$ times a triple of one of the two forms, with $m' > n' \ge 1$ coprime,
one even and one odd. That triple is primitive by Part 1 (exchanging the first two entries of a triple does not
change whether it is primitive), so $k' = \gcd(A, B, C) = k$. The form is then determined, because $m^2 - n^2$ is
odd and $2mn$ is even: it is the first form when $\frac{B}{k}$ is even and the second when it is odd. Finally
$m' = m$ and $n' = n$ by the uniqueness in Part 2. $\blacksquare$

**Proof of Corollary 2.** For every even $m \ge 2$, the pair $(m, 1)$ is coprime with one even and one odd entry,
so $(m^2 - 1, 2m, m^2 + 1)$ is a primitive Pythagorean triple by Part 1. Different values of $m$ give different
triples. $\blacksquare$

**Remark (two odd numbers).** When $m > n \ge 1$ are coprime and both odd, the three numbers
$m^2 - n^2$, $2mn$, $m^2 + n^2$ still satisfy the equation, but they are all even: by the second case above, they
are twice the primitive triple $\left(\frac{m^2 - n^2}{2}, mn, \frac{m^2 + n^2}{2}\right)$, whose even entry comes
first. Example: $m = 3$, $n = 1$ gives $(8, 6, 10)$, twice $(4, 3, 5)$.

## 5. From whole numbers to points of a curve

**Proposition 3.** The map $(a, b, c) \mapsto \left(\frac{a}{c}, \frac{b}{c}\right)$ is a bijection from the set of
primitive Pythagorean triples to the set of pairs of positive rational numbers $(x, y)$ with $x^2 + y^2 = 1$.

*Proof.* The image of a triple is such a pair. The map is injective: by Lemma 1 the fractions $\frac{a}{c}$ and
$\frac{b}{c}$ are in lowest terms, so they determine $a$, $b$ and $c$. It is surjective: let $(x, y)$ be such a
pair, let $c$ be the least positive integer for which $a = cx$ and $b = cy$ are both integers. Then
$a^2 + b^2 = c^2$, and if a prime $p$ divided $a$, $b$ and $c$, the integer $\frac{c}{p}$ would also make
$\frac{c}{p} x$ and $\frac{c}{p} y$ integers, against the choice of $c$. So $(a, b, c)$ is primitive, and its image
is $(x, y)$. $\blacksquare$

The same division works for every exponent. Without the care about lowest terms, it gives the following.

**Proposition 4.** Let $n \ge 1$ be an integer. There are positive integers $x, y, z$ with $x^n + y^n = z^n$ if and
only if there are positive rational numbers $u, v$ with $u^n + v^n = 1$.

*Proof.* If $x^n + y^n = z^n$, divide by $z^n$: $u = \frac{x}{z}$ and $v = \frac{y}{z}$ work. Conversely, write $u$
and $v$ with a common positive denominator, $u = \frac{x}{z}$ and $v = \frac{y}{z}$, and multiply
$u^n + v^n = 1$ by $z^n$. $\blacksquare$

In a picture: the real solutions of $x^n + y^n = z^n$ with $x, y, z > 0$ form a surface made of half-lines from the
origin, because $(sx, sy, sz)$ is a solution whenever $(x, y, z)$ is one and $s > 0$. A solution in positive
integers and all its multiples lie on one of these half-lines, which crosses the plane $z = 1$ at a point with
rational coordinates of the curve $u^n + v^n = 1$. For $n = 2$ the curve is a circle, and Lemma 2 finds all its
rational points other than $(-1, 0)$. Fermat's Last Theorem is the statement that for $n \ge 3$ the curve has no point with two positive
rational coordinates.

## 6. Why the chord stops working at exponent 3

Lemma 2 rests on one fact: a line through the point $(-1, 0)$ of the circle, other than the vertical tangent
there, meets the circle in exactly one other point. For
the curve $x^3 + y^3 = 1$ a line through a point of the curve meets it in up to two other points, and they need not
be rational. The next statement makes this precise for the lines through the point $(1, 0)$.

**Proposition 5.** Let $t$ be a real number with $t \ne -1$. The points of the line $y = t(x - 1)$ that satisfy
$x^3 + y^3 = 1$ are the point $(1, 0)$ and the points whose first coordinate is a real root of

$$(1 + t^3) x^2 + (1 - 2t^3) x + (1 + t^3) = 0,$$

a quadratic equation whose discriminant is $-3(1 + 4t^3)$. For $t = -1$ the only other point is $(0, 1)$.
If $t$ is rational, $t \ne -1$, the line meets the curve in another point with rational coordinates if and only if
$-3(1 + 4t^3)$ is the square of a rational number.

*Proof.* Put $y = t(x - 1)$ in $x^3 + y^3 - 1 = 0$ and use $x^3 - 1 = (x - 1)(x^2 + x + 1)$:

$$(x - 1)(x^2 + x + 1) + t^3 (x - 1)^3 = (x - 1)\left(x^2 + x + 1 + t^3 (x - 1)^2\right) = 0.$$

The factor $x - 1$ gives the point $(1, 0)$. The other factor is
$(1 + t^3) x^2 + (1 - 2t^3) x + (1 + t^3)$. Its discriminant is

$$(1 - 2t^3)^2 - 4(1 + t^3)^2 = \left(1 - 2t^3 - 2 - 2t^3\right)\left(1 - 2t^3 + 2 + 2t^3\right) = -3(1 + 4t^3).$$

For $t = -1$ the factor is $3x$, whose only root is $x = 0$, with $y = -(0 - 1) = 1$. For $t \ne -1$ the factor has
degree $2$, and rational coefficients when $t$ is rational. A quadratic equation with rational coefficients has a
rational root exactly when its discriminant is the square of a rational number, and then both roots are rational;
and for a rational root $x$ the number $y = t(x - 1)$ is rational too. $\blacksquare$

Example: for $t = -2$ the discriminant is $93$, which is not a square, so the two other points of the line have
irrational coordinates $x = \frac{17 \pm \sqrt{93}}{14}$.

This is not a proof of Fermat's theorem for the exponent $3$. It shows where the method of Section 3 stops: the
method turns every rational slope into a rational point for the circle, and it does not for the cubic curve. A
point $(u, v)$ of the curve with two positive rational coordinates has $u < 1$, so it lies on the line through
$(1, 0)$ of rational slope $\frac{v}{u - 1}$. So, by Proposition 4, the statement that no rational slope gives a
point with two positive rational coordinates is the case $n = 3$ of Fermat's Last Theorem, which this file does not
prove.

## 7. What the computation checks

`scripts/verify.py` checks the following. It is run from the root of the repository with
`python3 problems/fermat-0-the-margin/scripts/verify.py` and uses exact integer and rational arithmetic.

- Theorem 1, Parts 1 and 2: the primitive triples with even second entry and $c \le 5000$, found by trying every
  pair $(a, b)$, are exactly the triples given by the formula, each for exactly one pair $(m, n)$.
- Lemma 1 on every primitive triple with $c \le 5000$, and Theorem 1, Part 3, on every triple with $c \le 1500$.
- Lemma 2 and Part 2: for every primitive triple with $c \le 5000$ and $b$ even, the fraction $\frac{b}{a + c}$ in
  lowest terms gives back the pair $(m, n)$.
- Proposition 5: the factorisation and the discriminant, on rational values of $t$ and $x$.
- Two controls that must fail: the formula with $m$ and $n$ both odd allowed, and the formula with the condition
  "coprime" dropped.

It also runs a search that is **evidence only**, not a proof of anything:

- for $n = 3, 4, 5$, there are no integers $1 \le x \le y < z \le 400$ with $x^n + y^n = z^n$;
- for $n = 3$ and $1 \le x \le y < z \le 400$, the difference $x^3 + y^3 - z^3$ takes the values $+1$ and $-1$, for
  instance $6^3 + 8^3 = 9^3 - 1$ and $9^3 + 10^3 = 12^3 + 1$ (the number $1729 = 1^3 + 12^3 = 9^3 + 10^3$).

## References

- Euclid, *Elements*, Book X, Lemma 1 before Proposition 29, in the edition of D. E. Joyce:
  <https://mathcs.clarku.edu/~djoyce/elements/bookX/propX29.html>.
- A. Wiles, "Modular elliptic curves and Fermat's Last Theorem", *Annals of Mathematics* 141 (1995), 443-551,
  [doi:10.2307/2118559](https://doi.org/10.2307/2118559).
- R. Taylor and A. Wiles, "Ring-theoretic properties of certain Hecke algebras", *Annals of Mathematics* 141
  (1995), 553-572, [doi:10.2307/2118560](https://doi.org/10.2307/2118560).
