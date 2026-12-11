#!/usr/bin/env python3
"""Independent cross-check of a comment on OEIS A002378 (oblong numbers m(m+1)).

Statement checked (comment by Melvin Peralta, Apr 14 2016, https://oeis.org/A002378):
    For every positive integer n, the equation x * floor(x) = n has no real
    solution x  if and only if  n = m(m+1) for some m >= 1.
(a(0) = 0 is excluded: x = 0 solves x * floor(x) = 0. The script checks that too.)

Method (direct search, written without reference to any other proof in this repo).
    Let n >= 1 and suppose x is a real solution. Put f = floor(x), an integer.
    * f != 0, since f = 0 gives x * f = 0 != n.
    * Then x = n / f, so x is rational and is determined by f. Hence x solves
      the equation iff floor(n / f) == f. The candidates are exactly the
      rationals n / f with f a nonzero integer.
    * Bound on |f|. Since f <= x < f + 1:
        - f >= 1: x >= f, so n = x f >= f^2, hence f <= isqrt(n).
        - f <= -1: x < f + 1 <= 0, so |x| > |f| - 1 >= 0 and
          n = |x| |f| > (|f| - 1)|f| >= (|f| - 1)^2, hence |f| - 1 <= isqrt(n),
          i.e. |f| <= isqrt(n) + 1.
      So every solution has f in [-(isqrt(n)+1), -1] U [1, isqrt(n)], and the
      script scans the slightly larger range 1 <= |f| <= isqrt(n) + 2.
    Therefore the scan over that finite set of f is exhaustive for each n:
    "no f passes" is a proof that n has no solution, and a passing f gives an
    explicit witness x = n / f.
    Exactness: floor(n / f) is computed as the integer floor division n // f
    (exact for negative f too); each witness is re-checked with
    fractions.Fraction (x * math.floor(x) == n). No float decides anything.

    The set of unsolvable n in [1, N] found this way is compared with the set
    {m(m+1) : m >= 1, m(m+1) <= N}, computed independently.

Controls (must FAIL; the script exits non-zero if one passes):
    C1  same search but only x >= 0 allowed (f >= 1): wrong function, the
        unsolvable set then also contains e.g. 3, so the claim must be rejected.
    C2  wrong claim: the unsolvable set is the squares {m^2}.
    C3  wrong claim: off by one, {m(m+1) + 1}.
    C4  search with too small a bound for negative f (|f| <= isqrt(n) - 1),
        which must miss solutions and so be rejected.

Run:  python3 crosscheck.py [N]      (default N = 150000, about 3 seconds)
Exit status 0: statement confirmed for 1 <= n <= N and every control rejected.
Exit status 1: otherwise.
"""

import math
import sys
from fractions import Fraction


def witness(n, neg_extra=2, allow_negative=True):
    """Return a nonzero integer f with floor(n/f) == f, or None.

    Scans 1 <= f <= isqrt(n) + 2 and, if allow_negative, -(isqrt(n) + neg_extra) <= f <= -1.
    """
    r = math.isqrt(n)
    for f in range(1, r + 3):
        if n // f == f:
            return f
    if allow_negative:
        for f in range(-1, -(r + neg_extra) - 1, -1):
            if n // f == f:
                return f
    return None


def check_witness(n, f):
    x = Fraction(n, f)
    return math.floor(x) == f and x * math.floor(x) == n


def unsolvable_set(N, **kw):
    out = set()
    for n in range(1, N + 1):
        f = witness(n, **kw)
        if f is None:
            out.add(n)
        elif not check_witness(n, f):
            raise AssertionError(f"bad witness n={n} f={f}")
    return out


def oblong(N):
    s, m = set(), 1
    while m * (m + 1) <= N:
        s.add(m * (m + 1))
        m += 1
    return s


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 150000
    ok = True

    # n = 0: x = 0 is a solution, which is why a(0) = 0 is excluded.
    if Fraction(0) * math.floor(Fraction(0)) != 0:
        ok = False
        print("FAIL: x = 0 does not solve n = 0")

    # Spot check of the example in the comment: x = -3/2 gives 3.
    x = Fraction(-3, 2)
    if x * math.floor(x) != 3:
        ok = False
        print("FAIL: x = -3/2 does not give 3")

    found = unsolvable_set(N)
    expected = oblong(N)
    if found == expected:
        print(f"statement: OK for 1 <= n <= {N} ({len(found)} unsolvable n, all oblong, all oblong present)")
    else:
        ok = False
        print(f"statement: FAIL; extra {sorted(found - expected)[:10]}, missing {sorted(expected - found)[:10]}")

    controls = {
        "C1 x >= 0 only": unsolvable_set(N, allow_negative=False) == expected,
        "C2 squares": found == {m * m for m in range(1, math.isqrt(N) + 1)},
        "C3 oblong + 1": found == {v + 1 for v in expected if v + 1 <= N},
        "C4 bound too small": unsolvable_set(N, neg_extra=-1) == expected,
    }
    for name, passed in controls.items():
        if passed:
            ok = False
            print(f"control {name}: UNEXPECTEDLY PASSED")
        else:
            print(f"control {name}: rejected (as it must be)")

    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
