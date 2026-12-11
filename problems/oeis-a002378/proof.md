# OEIS A002378: the positive integers that x·⌊x⌋ never reaches

**English** · [Français](proof.fr.md)

## Statement

[A002378](https://oeis.org/A002378) is the sequence of the oblong numbers $a(m) = m(m+1)$: 0, 2, 6, 12, 20, 30, 42, ...
Its entry carries this comment, by Melvin Peralta, dated Apr 14 2016:

> It appears that, except for a(0) = 0, this is the set of positive integers n such that x*floor(x) = n has no
> solution. (For example, to get 3, take x = -3/2.)

Here $x$ is a real number and $\lfloor x \rfloor$ is its floor, the greatest integer that is at most $x$. The floor
of a negative number is taken downwards: $\lfloor -3/2 \rfloor = -2$, which is what the example of the comment uses,
since $(-3/2) \cdot (-2) = 3$.

The precise statement proved here is the following.

**Theorem.** Let $n \ge 1$ be an integer. The equation $x \lfloor x \rfloor = n$ has a real solution $x$ if and only
if $n$ is not of the form $m(m+1)$ with $m$ an integer, $m \ge 1$.

It is Theorem 2 below. Theorem 1 says more: it lists all the solutions, for every $n$.

## Setting

For a real number $x$, the floor $\lfloor x \rfloor$ is the unique integer $k$ such that $k \le x < k + 1$. Write

$$f(x) = x \lfloor x \rfloor .$$

A solution of the equation for $n$ is a real number $x$ with $f(x) = n$. The real line is the disjoint union of the
intervals $k \le x < k + 1$, one for each integer $k$, and on such an interval $f(x) = kx$. The proof looks at one
interval at a time.

## Lemmas

**Lemma 1 (the values of $f$ on one interval).** Let $k$ be an integer and $x$ a real number with
$\lfloor x \rfloor = k$.

- (a) If $k \ge 1$, then $k^2 \le f(x) < k^2 + k$.
- (b) If $k = 0$, then $f(x) = 0$.
- (c) If $k \le -1$, write $j = -k$, so $j \ge 1$. Then $j^2 - j < f(x) \le j^2$.

*Proof.* By definition of the floor, $k \le x < k + 1$, and $f(x) = kx$.

(a) Multiplying $k \le x < k + 1$ by the positive number $k$ keeps the inequalities: $k^2 \le kx < k^2 + k$.

(b) $f(x) = 0 \cdot x = 0$.

(c) Multiplying $k \le x < k + 1$ by the negative number $k$ reverses the inequalities: $k^2 \ge kx > k^2 + k$. With
$k = -j$ this reads $j^2 \ge f(x) > j^2 - j$. $\blacksquare$

Case (b) covers the interval $0 \le x < 1$, and case (c) with $j = 1$ covers the interval $-1 \le x < 0$, where
$0 < f(x) \le 1$.

**Lemma 2 (every such value is reached).**

- (a) Let $k \ge 1$ be an integer and $t$ a real number with $k^2 \le t < k^2 + k$. Then $x = t/k$ satisfies
  $\lfloor x \rfloor = k$ and $f(x) = t$.
- (b) Let $j \ge 1$ be an integer and $t$ a real number with $j^2 - j < t \le j^2$. Then $x = -t/j$ satisfies
  $\lfloor x \rfloor = -j$ and $f(x) = t$.

*Proof.* (a) Dividing $k^2 \le t < k^2 + k$ by the positive number $k$ gives $k \le t/k < k + 1$, so
$\lfloor x \rfloor = k$, and then $f(x) = k \cdot (t/k) = t$.

(b) Dividing $j^2 - j < t \le j^2$ by the positive number $j$ gives $j - 1 < t/j \le j$. Changing signs,
$-j \le -t/j < -j + 1$, so $\lfloor x \rfloor = -j$, and then $f(x) = (-j) \cdot (-t/j) = t$. $\blacksquare$

**Lemma 3 (where $n$ sits among the oblong numbers).** For every integer $n \ge 1$ there is exactly one integer
$m \ge 1$ such that

$$m(m-1) < n \le m(m+1).$$

*Proof.* For an integer $i \ge 0$ put $g(i) = i(i+1)$. Then $g(0) = 0$, and $g(i) - g(i-1) = 2i > 0$ for $i \ge 1$, so
$g$ is strictly increasing on the integers $i \ge 0$. Note that $m(m-1) = g(m-1)$, so the condition of the lemma is
$g(m-1) < n \le g(m)$.

Existence. The set of integers $i \ge 0$ with $g(i) \ge n$ is not empty: it contains $n$, because
$g(n) = n(n+1) \ge n$. Let $m$ be its least element. Since $g(0) = 0 < n$, we have $m \ge 1$. By the choice of $m$,
$g(m) \ge n$ and $g(m-1) < n$.

Uniqueness. Let $m' \ge 1$ be an integer with $m' \ne m$. If $m' \le m - 1$, then $g(m') \le g(m-1) < n$, so
$n \le g(m')$ fails. If $m' \ge m + 1$, then $g(m'-1) \ge g(m) \ge n$, so $g(m'-1) < n$ fails. $\blacksquare$

## Theorem 1: all the solutions

**Theorem 1.** Let $n \ge 1$ be an integer and let $m \ge 1$ be the integer of Lemma 3, so that
$m^2 - m < n \le m^2 + m$. The real solutions of $x \lfloor x \rfloor = n$ are as follows.

- If $m^2 - m < n < m^2$: exactly one solution, $x = -n/m$.
- If $n = m^2$: exactly two solutions, $x = m$ and $x = -m$.
- If $m^2 < n < m^2 + m$: exactly one solution, $x = n/m$.
- If $n = m^2 + m$: no solution.

*Proof.* Let $g(i) = i(i+1)$ as in the proof of Lemma 3; it is strictly increasing on the integers $i \ge 0$, and
$g(m-1) < n \le g(m)$.

*Step 1: a solution is* $n/m$ *or* $-n/m$. Let $x$ be a real number with $f(x) = n$, and let $k = \lfloor x \rfloor$.
Then $kx = n$. Since $n \ne 0$, Lemma 1 (b) gives $k \ne 0$, hence $x = n/k$. Two cases remain.

*Case* $k \ge 1$. By Lemma 1 (a), $k^2 \le n < k^2 + k$.

- From $k^2 \le n \le m^2 + m < (m+1)^2$ we get $k < m + 1$, that is $k \le m$.
- From $g(k) = k^2 + k > n > g(m-1)$ and the fact that $g$ is increasing we get $k > m - 1$, that is $k \ge m$.

So $k = m$. Hence $x = n/m$, and the inequalities of Lemma 1 (a) read $m^2 \le n < m^2 + m$.

*Case* $k \le -1$. Write $j = -k \ge 1$. By Lemma 1 (c), $j^2 - j < n \le j^2$.

- From $g(j-1) = j^2 - j < n \le g(m)$ and the fact that $g$ is increasing we get $j - 1 < m$, that is $j \le m$.
- From $j^2 \ge n > m^2 - m \ge (m-1)^2$, where the last inequality is $m \ge 1$, we get $j > m - 1$, that is
  $j \ge m$.

So $j = m$. Hence $x = n/k = -n/m$, and the inequalities of Lemma 1 (c) read $m^2 - m < n \le m^2$.

To sum up: every solution is $n/m$ or $-n/m$; if $n/m$ is a solution then $m^2 \le n < m^2 + m$; if $-n/m$ is a
solution then $m^2 - m < n \le m^2$.

*Step 2: the converse.* If $m^2 \le n < m^2 + m$, Lemma 2 (a) with $k = m$ and $t = n$ says that $n/m$ is a solution.
If $m^2 - m < n \le m^2$, Lemma 2 (b) with $j = m$ and $t = n$ says that $-n/m$ is a solution.

*Step 3: the four cases.* By Steps 1 and 2, $n/m$ is a solution if and only if $m^2 \le n < m^2 + m$, the number
$-n/m$ is a solution if and only if $m^2 - m < n \le m^2$, and there is no other solution. The two numbers are
different, one being positive and the other negative.

- If $m^2 - m < n < m^2$: the second condition holds and the first fails. One solution, $-n/m$.
- If $n = m^2$: both conditions hold. Two solutions, $n/m = m$ and $-n/m = -m$.
- If $m^2 < n < m^2 + m$: the first condition holds and the second fails. One solution, $n/m$.
- If $n = m^2 + m$: the first condition fails because $n < m^2 + m$ is false, and the second fails because
  $m^2 + m > m^2$. No solution.

By Lemma 3 these four cases cover every $n \ge 1$, and exactly one of them applies. $\blacksquare$

## Theorem 2: the comment of A002378

**Theorem 2.** Let $n \ge 1$ be an integer. The equation $x \lfloor x \rfloor = n$ has a real solution if and only if
$n$ is not of the form $M(M+1)$ with $M$ an integer, $M \ge 1$.

*Proof.* Let $m \ge 1$ be the integer of Lemma 3 for $n$. By Theorem 1, the equation has no solution if and only if
$n = m^2 + m = m(m+1)$. It remains to see that $n = m(m+1)$ if and only if $n$ is of the form $M(M+1)$ with $M \ge 1$.
One direction is clear, with $M = m$. Conversely, if $n = M(M+1)$ with $M \ge 1$, then $M(M-1) < n \le M(M+1)$,
because $M(M-1) < M(M+1)$. So $M$ satisfies the condition of Lemma 3, and by uniqueness $M = m$, hence $n = m(m+1)$.
$\blacksquare$

So the positive integers $n$ for which $x \lfloor x \rfloor = n$ has no solution are exactly 2, 6, 12, 20, 30, ...,
the terms $a(m)$ of A002378 with $m \ge 1$. This is the comment.

## Remarks

These remarks are not needed for the theorems.

**The term $a(0) = 0$.** The comment sets it aside, rightly: $n = 0$ is reached, by every $x$ with $0 \le x < 1$
(Lemma 1 (b)).

**Negative $x$ is needed.** By Theorem 1, the integers $n$ reached by a positive $x$ are those with
$m^2 \le n < m^2 + m$, and the integers with $m^2 - m < n < m^2$ are reached by a negative $x$ only. The smallest one
is the example of the comment: $n = 3$, $m = 2$, $x = -3/2$. If $x$ is restricted to positive numbers, the integers
that are not reached are 2, 3, 6, 7, 8, 12, 13, 14, 15, 20, ..., a larger set than the oblong numbers.

**Perfect squares.** By Theorem 1, an integer $n \ge 1$ has two solutions if and only if $n = m^2$, and at most one
solution otherwise. And $n = m^2$ means that $n$ is a perfect square: if $n = M^2$ with $M \ge 1$, then
$M(M-1) < n \le M(M+1)$, so $M = m$ by Lemma 3. So the integers with two solutions are the perfect squares.

**No negative value.** By Lemma 1, $f(x) \ge 0$ for every real $x$, so $x \lfloor x \rfloor = n$ has no solution when
$n$ is a negative integer.

## Numerical check

[`scripts/verify.py`](scripts/verify.py) checks Lemmas 1, 2 and 3 on sample points and Theorems 1 and 2 on a finite
range of $n$, in exact arithmetic. It is a check, not a proof: the proof is the text above.

## Prior art

Checked on 2026-12-11 in the entry [A002378](https://oeis.org/A002378).

- The comment is worded as an observation ("It appears"). The entry gives no proof of it, and no other comment or
  formula of the entry states the result.
- The entry links to an article by the author of the comment, published after it: Lee Melvin Peralta, "Solutions to
  the Equation [x]x = n", The Mathematics Teacher, Vol. 111, No. 2 (October 2017), pp. 150-154,
  [doi:10.5951/mathteacher.111.2.0150](https://doi.org/10.5951/mathteacher.111.2.0150). Its title is the equation
  studied here. It could not be read for this write-up (the publisher's page refused access), so which statements
  it proves is not known here; it very likely contains this result.

The result is elementary and no priority is claimed. The proof above was written without that article.
