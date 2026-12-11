#!/usr/bin/env python3
"""Numerical verification for OEIS A002378 (the comment on x*floor(x) = n).

Statement of proof.md (Theorem 2): for an integer n >= 1, the equation
x * floor(x) = n has a real solution x if and only if n is not an oblong
number m(m+1) with m >= 1. Theorem 1 lists the solutions: with m >= 1 the
integer such that m(m-1) < n <= m(m+1), they are n/m when m^2 <= n < m^2 + m
and -n/m when m^2 - m < n <= m^2, and no other.

All arithmetic is exact: integers and fractions.Fraction, no floating point.
floor is the mathematical floor (floor(-3/2) = -2), as math.floor on a Fraction
and as the integer division // of Python.

How the solutions of one n are found without using the proof. If
x * floor(x) = n >= 1 and k = floor(x), then k != 0 and x = n/k. Moreover
|k| <= n: if |k| > n then |x| = n/|k| < 1, so k = floor(x) is 0 or -1, which
contradicts |k| > n >= 1. So the solutions are the numbers n/k, for k a non-zero
integer with |k| <= n and floor(n/k) = k. This search is called "full search".

What it checks:

  1. Convention and example of the OEIS comment: floor(-3/2) = -2 and
     (-3/2) * floor(-3/2) = 3.
  2. Lemma 1 (range of x*floor(x) on each interval k <= x < k+1) at the sample
     points x = k + a/b, for |k| <= 60 and all 0 <= a < b <= 24.
  3. Lemma 2 (each value of that range is reached, by t/k or by -t/j) for
     1 <= k, j <= 60, at the targets t = k^2 + k*a/b and t = j^2 - j*a/b, and at
     every integer target.
  4. Lemma 3 (exactly one m >= 1 with m(m-1) < n <= m(m+1)): by a scan of all
     1 <= m <= n + 1 for n <= 2000, and by the formula for n <= 10^6.
  5. Theorem 1 with Fractions: for n <= 600, the full search over x = n/k gives
     exactly the solutions listed by Theorem 1, each one checked by computing
     x * floor(x).
  6. Theorems 1 and 2 with integers: for n <= 3000, the full search gives 0, 1
     or 2 solutions as Theorem 1 says, and none exactly when n is oblong. Every
     solution found has |floor(x)| <= isqrt(n) + 1.
  7. Theorems 1 and 2 on a longer range: for n <= 50000, the same with the
     search limited to |k| <= isqrt(n) + 1. This limit comes from Lemma 1 of
     proof.md (k^2 <= n, or (j-1)^2 <= j^2 - j < n), so unlike 5 and 6 this
     check relies on Lemma 1.
  8. A direct look at x, not through x = n/k: over all fractions x = p/q with
     1 <= q <= 40 and |x| <= 41, the positive integer values of x*floor(x) that
     are below 1640 are exactly the non-oblong integers, and no value is oblong.
  9. OEIS data: the first terms of A002378 are m(m+1), and the integers
     n <= 992 without solution are exactly its terms a(1), ..., a(31).
 10. Remarks of proof.md: with x > 0 only, the integers without solution start
     2, 3, 6, 7, 8, 12, 13, 14, 15, 20; n has two solutions exactly when it is a
     perfect square.
 11. Negative controls, so that the checks above can fail: with truncation
     towards zero in place of floor, 3 is not reached and the statement is
     false; "no solution exactly when n is a perfect square" is false.

This is a check, not a proof: the proof is in proof.md.

Run:  python3 problems/oeis-a002378/scripts/verify.py
Python standard library only. Takes a few seconds. Exit code 0 on success,
1 if any check fails.
"""

import math
import sys
from fractions import Fraction

K_MAX = 60          # intervals k <= x < k+1 with |k| <= K_MAX (Lemmas 1 and 2)
B_MAX = 24          # denominators of the sample points (Lemmas 1 and 2)
N_SCAN = 2000       # Lemma 3 by a scan of all m
N_FORMULA = 10**6   # Lemma 3 by the formula
N_FRACTION = 600    # Theorem 1, full search with Fractions
N_FULL = 3000       # Theorems 1 and 2, full search with integers
N_LONG = 50000      # Theorems 1 and 2, search limited by Lemma 1
Q_MAX = 40          # denominators of the grid of check 8

# First terms of A002378, from https://oeis.org/A002378 (offset 0)
OEIS_TERMS = [0, 2, 6, 12, 20, 30, 42, 56, 72, 90, 110, 132, 156, 182, 210,
              240, 272, 306, 342, 380, 420, 462, 506, 552, 600, 650, 702, 756,
              812, 870, 930, 992]


def f(x):
    """x * floor(x), exact for an int or a Fraction."""
    return x * math.floor(x)


def oblong_set(limit):
    """The oblong numbers m(m+1), m >= 1, up to limit (direct enumeration)."""
    out = set()
    m = 1
    while m * (m + 1) <= limit:
        out.add(m * (m + 1))
        m += 1
    return out


def m_of(n):
    """The integer m >= 1 with m(m-1) < n <= m(m+1) (Lemma 3), by a formula."""
    m = math.isqrt(n)
    if n > m * (m + 1):
        m += 1
    return m


def floors_full(n):
    """Full search: the non-zero k, |k| <= n, with floor(n/k) = k."""
    return [k for k in range(-n, n + 1) if k != 0 and n // k == k]


def floors_limited(n):
    """The same with |k| <= isqrt(n) + 1 (the limit given by Lemma 1)."""
    r = math.isqrt(n) + 1
    return [k for k in range(-r, r + 1) if k != 0 and n // k == k]


def predicted_floors(n):
    """floor(x) for the solutions x listed by Theorem 1, in increasing order."""
    m = m_of(n)
    out = []
    if m * m - m < n <= m * m:
        out.append(-m)            # x = -n/m
    if m * m <= n < m * m + m:
        out.append(m)             # x = n/m
    return out


def main():
    failures = []

    def check(name, ok):
        print(("ok   " if ok else "FAIL ") + name)
        if not ok:
            failures.append(name)

    # 1. Convention and example of the comment
    x = Fraction(-3, 2)
    check("floor(-3/2) = -2 and (-3/2)*floor(-3/2) = 3 (example of the comment)",
          math.floor(x) == -2 and f(x) == 3 and (-3) // 2 == -2)

    # 2. Lemma 1
    ok_a = ok_b = ok_c = True
    points = 0
    for k in range(-K_MAX, K_MAX + 1):
        for b in range(1, B_MAX + 1):
            for a in range(b):
                x = k + Fraction(a, b)
                points += 1
                if math.floor(x) != k:
                    ok_a = ok_b = ok_c = False
                y = f(x)
                if k >= 1 and not (k * k <= y < k * k + k):
                    ok_a = False
                if k == 0 and y != 0:
                    ok_b = False
                if k <= -1:
                    j = -k
                    if not (j * j - j < y <= j * j):
                        ok_c = False
    check("Lemma 1 (a): k^2 <= f(x) < k^2 + k on k <= x < k+1, 1 <= k <= %d" % K_MAX, ok_a)
    check("Lemma 1 (b): f(x) = 0 on 0 <= x < 1", ok_b)
    check("Lemma 1 (c): j^2 - j < f(x) <= j^2 on -j <= x < -j+1, 1 <= j <= %d (%d points in all)"
          % (K_MAX, points), ok_c)

    # 3. Lemma 2
    ok_a = ok_b = True
    targets = 0
    for k in range(1, K_MAX + 1):
        fractions_ab = [Fraction(a, b) for b in range(1, B_MAX + 1) for a in range(b)]
        t_a = [k * k + k * r for r in fractions_ab] + list(range(k * k, k * k + k))
        t_b = [k * k - k * r for r in fractions_ab] + list(range(k * k - k + 1, k * k + 1))
        for t in t_a:                      # k^2 <= t < k^2 + k
            targets += 1
            x = Fraction(t) / k
            if not (k * k <= t < k * k + k and math.floor(x) == k and f(x) == t):
                ok_a = False
        for t in t_b:                      # here j = k: j^2 - j < t <= j^2
            targets += 1
            x = -Fraction(t) / k
            if not (k * k - k < t <= k * k and math.floor(x) == -k and f(x) == t):
                ok_b = False
    check("Lemma 2 (a): x = t/k has floor k and f(x) = t for k^2 <= t < k^2 + k", ok_a)
    check("Lemma 2 (b): x = -t/j has floor -j and f(x) = t for j^2 - j < t <= j^2 (%d targets in all)"
          % targets, ok_b)

    # 4. Lemma 3
    check("Lemma 3: exactly one m in 1..n+1 with m(m-1) < n <= m(m+1), and it is m_of(n), n <= %d"
          % N_SCAN,
          all([m for m in range(1, n + 2) if m * (m - 1) < n <= m * (m + 1)] == [m_of(n)]
              for n in range(1, N_SCAN + 1)))
    check("Lemma 3: m_of(n) >= 1 and m(m-1) < n <= m(m+1) for n <= 10^6",
          all(m >= 1 and m * (m - 1) < n <= m * (m + 1)
              for n, m in ((n, m_of(n)) for n in range(1, N_FORMULA + 1))))

    # 5. Theorem 1 with Fractions
    ok = True
    for n in range(1, N_FRACTION + 1):
        found = []
        for k in range(-n, n + 1):
            if k == 0:
                continue
            x = Fraction(n, k)
            if math.floor(x) == k:
                if f(x) != n:
                    ok = False
                found.append(x)
        m = m_of(n)
        if m * m - m < n < m * m:
            expected = [Fraction(-n, m)]
        elif n == m * m:
            expected = [Fraction(-m), Fraction(m)]
        elif m * m < n < m * m + m:
            expected = [Fraction(n, m)]
        else:
            expected = []
        if found != expected or any(f(x) != n for x in expected):
            ok = False
    check("Theorem 1: full search with Fractions gives the listed solutions, n <= %d" % N_FRACTION, ok)

    # 6. Theorems 1 and 2, full search with integers
    oblong = oblong_set(N_LONG)
    full = {n: floors_full(n) for n in range(1, N_FULL + 1)}
    check("Theorem 1: full search gives the listed solutions, n <= %d" % N_FULL,
          all(full[n] == predicted_floors(n) for n in full))
    check("Theorem 2: no solution exactly when n is oblong, n <= %d (full search, %d oblong)"
          % (N_FULL, sum(1 for n in full if n in oblong)),
          all((len(full[n]) == 0) == (n in oblong) for n in full))
    check("every solution found has |floor(x)| <= isqrt(n) + 1, n <= %d" % N_FULL,
          all(abs(k) <= math.isqrt(n) + 1 for n in full for k in full[n]))

    # 7. Longer range, search limited by Lemma 1
    ok_1 = ok_2 = True
    for n in range(1, N_LONG + 1):
        ks = floors_limited(n)
        if ks != predicted_floors(n):
            ok_1 = False
        if (len(ks) == 0) != (n in oblong):
            ok_2 = False
    check("Theorem 1: limited search gives the listed solutions, n <= %d" % N_LONG, ok_1)
    check("Theorem 2: no solution exactly when n is oblong, n <= %d (limited search, %d oblong)"
          % (N_LONG, len(oblong)), ok_2)

    # 8. Direct grid of x
    bound = Q_MAX * (Q_MAX + 1)        # 1640
    big_oblong = oblong_set((Q_MAX + 2) ** 2)
    reached = set()
    grid = 0
    for q in range(1, Q_MAX + 1):
        for p in range(-(Q_MAX + 1) * q, (Q_MAX + 1) * q + 1):
            grid += 1
            y = f(Fraction(p, q))
            if y.denominator == 1 and y >= 1:
                reached.add(int(y))
    check("grid of %d fractions x: no value of x*floor(x) is an oblong number" % grid,
          not (reached & big_oblong))
    check("grid: the integers 1 <= n < %d reached are exactly the non-oblong ones" % bound,
          set(n for n in reached if n < bound)
          == set(n for n in range(1, bound) if n not in big_oblong))

    # 9. OEIS data
    check("OEIS data: the first %d terms of A002378 are m(m+1)" % len(OEIS_TERMS),
          OEIS_TERMS == [m * (m + 1) for m in range(len(OEIS_TERMS))])
    check("the n <= 992 without solution are a(1), ..., a(31) of A002378",
          [n for n in range(1, 993) if not full[n]] == OEIS_TERMS[1:])

    # 10. Remarks
    check("remark: with x > 0 only, the n without solution start 2, 3, 6, 7, 8, 12, 13, 14, 15, 20",
          [n for n in range(1, 21) if not [k for k in full[n] if k > 0]]
          == [2, 3, 6, 7, 8, 12, 13, 14, 15, 20])
    check("remark: two solutions exactly when n is a perfect square, n <= %d" % N_FULL,
          all((len(full[n]) == 2) == (math.isqrt(n) ** 2 == n) for n in full)
          and all(len(full[n]) <= 2 for n in full))

    # 11. Negative controls
    def trunc_solutions(n):
        """Solutions of x * trunc(x) = n, trunc = rounding towards zero."""
        out = []
        for k in range(-n, n + 1):
            if k != 0:
                x = Fraction(n, k)
                if math.trunc(x) == k:
                    out.append(x)
        return out

    check("control: with truncation towards zero, 3 is not reached and the statement fails",
          trunc_solutions(3) == []
          and not all((len(trunc_solutions(n)) == 0) == (n in oblong) for n in range(1, 60)))
    check("control: 'no solution exactly when n is a perfect square' is false",
          not all((len(full[n]) == 0) == (math.isqrt(n) ** 2 == n) for n in full))

    print()
    if failures:
        print("%d check(s) FAILED" % len(failures))
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
