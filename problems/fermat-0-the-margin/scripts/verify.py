#!/usr/bin/env python3
"""Checks for problems/fermat-0-the-margin/proof.md (all the Pythagorean triples).

What it checks, in exact integer and rational arithmetic:
  1. Theorem 1, Parts 1 and 2: the primitive triples (a, b, c) with b even and c <= CMAX, found by brute force,
     are exactly the triples (m^2 - n^2, 2mn, m^2 + n^2) with m > n >= 1 coprime, one even and one odd, and each
     comes from exactly one pair (m, n).
  2. Lemma 1 (pairwise coprime, exactly one of a, b even, c odd) on every primitive triple with c <= CMAX.
  3. Theorem 1, Part 3: every triple with c <= CALL has exactly one decomposition k * (formula), in one form.
  4. Lemma 2 and Part 2: b / (a + c) in lowest terms gives back (m, n), and the chord formulas give (a/c, b/c).
  5. Proposition 5: the factorisation of x^3 + (t(x-1))^3 - 1 and the discriminant -3(1 + 4t^3).
  6. Two controls that must fail (a wrong version of the formula must be detected).
Evidence only, not a proof (Section 7 of proof.md):
  7. No 1 <= x <= y < z <= ZMAX with x^n + y^n = z^n for n = 3, 4, 5.
  8. The triples with x^3 + y^3 - z^3 = +1 or -1 in that range, among them (6, 8, 9) and (9, 10, 12).

Run from the root of the repository: python3 problems/fermat-0-the-margin/scripts/verify.py
(standard library only, a few seconds).
Exit code 0 when every check passes, 1 otherwise.
"""

import sys
from fractions import Fraction
from math import gcd, isqrt

CMAX = 5000   # brute force for primitive triples
CALL = 1500   # brute force for all triples
ZMAX = 400    # search range for the exponents 3, 4, 5

failures = []
count = 0


def check(ok, label):
    global count
    count += 1
    print("%s  %s" % ("PASS" if ok else "FAIL", label))
    if not ok:
        failures.append(label)


def brute_triples(cmax):
    """All (a, b, c) with a^2 + b^2 = c^2, a, b >= 1, c <= cmax, by trying every pair (a, b)."""
    out = []
    for a in range(1, cmax):
        a2 = a * a
        for b in range(1, cmax):
            s = a2 + b * b
            c = isqrt(s)
            if c > cmax:
                break
            if c * c == s:
                out.append((a, b, c))
    return out


def formula_triples(cmax, need_coprime=True, need_opposite_parity=True):
    """(m^2 - n^2, 2mn, m^2 + n^2) with c <= cmax, as a dict triple -> list of pairs (m, n)."""
    out = {}
    m = 2
    while m * m + 1 <= cmax:
        for n in range(1, m):
            if m * m + n * n > cmax:
                break
            if need_coprime and gcd(m, n) != 1:
                continue
            if need_opposite_parity and (m - n) % 2 == 0:
                continue
            out.setdefault((m * m - n * n, 2 * m * n, m * m + n * n), []).append((m, n))
        m += 1
    return out


# ---------------------------------------------------------------- 1, 2, 4
triples = brute_triples(CMAX)
primitive = [t for t in triples if gcd(gcd(t[0], t[1]), t[2]) == 1]
primitive_b_even = sorted(t for t in primitive if t[1] % 2 == 0)
formula = formula_triples(CMAX)

check(len(primitive_b_even) > 700, "brute force found %d primitive triples with b even, c <= %d"
      % (len(primitive_b_even), CMAX))
check(sorted(formula) == primitive_b_even,
      "Theorem 1 (1, 2): formula triples = brute-force primitive triples with b even, c <= %d" % CMAX)
check(all(len(pairs) == 1 for pairs in formula.values()),
      "Theorem 1 (2): every such triple comes from exactly one pair (m, n)")

lemma1 = all(
    gcd(a, b) == 1 and gcd(a, c) == 1 and gcd(b, c) == 1 and (a % 2 == 0) != (b % 2 == 0) and c % 2 == 1
    for a, b, c in primitive)
check(lemma1, "Lemma 1: pairwise coprime, exactly one of a, b even, c odd, on %d primitive triples" % len(primitive))

chord_ok = True
for a, b, c in primitive_b_even:               # the triples found by brute force, not the formula's own list
    pairs = formula.get((a, b, c), [None])
    t = Fraction(b, a + c)                      # lowest terms: t = n / m
    if (t.denominator, t.numerator) != pairs[0] or not (0 < t < 1):
        chord_ok = False
    x = (1 - t * t) / (1 + t * t)
    y = 2 * t / (1 + t * t)
    if x != Fraction(a, c) or y != Fraction(b, c) or x * x + y * y != 1 or y / (x + 1) != t:
        chord_ok = False
check(chord_ok, "Lemma 2 and Part 2: b/(a+c) in lowest terms is n/m, and the chord formulas give (a/c, b/c)")

# ---------------------------------------------------------------- 3
all_small = [t for t in triples if t[2] <= CALL]
small_formula = formula_triples(CALL)
part3 = True
for a, b, c in all_small:
    k = gcd(gcd(a, b), c)
    p = (a // k, b // k, c // k)
    q = (p[1], p[0], p[2])
    forms = (p in small_formula) + (q in small_formula)
    if forms != 1:
        part3 = False
    # no other k' gives a formula triple
    for kk in range(1, c + 1):
        if a % kk or b % kk or c % kk or kk == k:
            continue
        pp = (a // kk, b // kk, c // kk)
        if pp in small_formula or (pp[1], pp[0], pp[2]) in small_formula:
            part3 = False
check(part3, "Theorem 1 (3): each of the %d triples with c <= %d is k times a formula triple, in exactly one way"
      % (len(all_small), CALL))

check((3, 4, 5) in small_formula and small_formula[(3, 4, 5)] == [(2, 1)]
      and (4, 3, 5) not in small_formula, "example: (3, 4, 5) comes from (m, n) = (2, 1); (4, 3, 5) is its exchange")
check((8, 6, 10) == (3 * 3 - 1, 2 * 3 * 1, 3 * 3 + 1), "remark: (m, n) = (3, 1) gives (8, 6, 10) = 2 * (4, 3, 5)")

# ---------------------------------------------------------------- 5
prop5 = True
ts = [Fraction(p, q) for p in range(-9, 10) for q in range(1, 6)]
xs = [Fraction(p, q) for p in range(-7, 8) for q in range(1, 5)]
for t in ts:
    disc = (1 - 2 * t ** 3) ** 2 - 4 * (1 + t ** 3) ** 2
    if disc != -3 * (1 + 4 * t ** 3):
        prop5 = False
    for x in xs:
        y = t * (x - 1)
        left = x ** 3 + y ** 3 - 1
        right = (x - 1) * ((1 + t ** 3) * x * x + (1 - 2 * t ** 3) * x + (1 + t ** 3))
        if left != right:
            prop5 = False
check(prop5, "Proposition 5: factorisation and discriminant -3(1 + 4t^3), on %d rational pairs (t, x)"
      % (len(ts) * len(xs)))
check(-3 * (1 + 4 * (-2) ** 3) == 93 and isqrt(93) ** 2 != 93, "example: t = -2 gives the discriminant 93, not a square")
t = Fraction(-1)
check((1 + t ** 3) == 0 and (1 - 2 * t ** 3) == 3, "t = -1: the factor is 3x, whose root x = 0 gives the point (0, 1)")

# ---------------------------------------------------------------- 6 (controls that must fail)
both_odd_allowed = formula_triples(CMAX, need_opposite_parity=False)
check(sorted(both_odd_allowed) != primitive_b_even,
      "control: allowing m, n both odd does NOT give the primitive triples (detected)")
not_coprime_allowed = formula_triples(CMAX, need_coprime=False)
check(sorted(not_coprime_allowed) != primitive_b_even,
      "control: dropping 'coprime' does NOT give the primitive triples (detected)")

# ---------------------------------------------------------------- 7, 8 (evidence only)
print("--- evidence only, not a proof ---")
for n in (3, 4, 5):
    powers = {z ** n: z for z in range(1, ZMAX + 1)}
    hits = []
    for x in range(1, ZMAX + 1):
        for y in range(x, ZMAX + 1):
            s = x ** n + y ** n
            if s in powers:
                hits.append((x, y, powers[s]))
    check(not hits, "no 1 <= x <= y < z <= %d with x^%d + y^%d = z^%d" % (ZMAX, n, n, n))

cubes = {z ** 3: z for z in range(1, ZMAX + 1)}
near = []
for x in range(1, ZMAX + 1):
    for y in range(x, ZMAX + 1):
        s = x ** 3 + y ** 3
        for d in (1, -1):                       # x^3 + y^3 - z^3 = d
            z = cubes.get(s - d)
            if z is not None and z > y:
                near.append((x, y, z, d))
near.sort(key=lambda r: r[2])
print("x^3 + y^3 - z^3 = +1 or -1 with x <= y < z <= %d:" % ZMAX)
for x, y, z, d in near:
    print("    %d^3 + %d^3 = %d^3 %s 1" % (x, y, z, "+" if d == 1 else "-"))
check((6, 8, 9, -1) in near and (9, 10, 12, 1) in near,
      "near misses: 6^3 + 8^3 = 9^3 - 1 and 9^3 + 10^3 = 12^3 + 1 are in the list (%d found)" % len(near))
check(1 ** 3 + 12 ** 3 == 1729 and 9 ** 3 + 10 ** 3 == 1729, "1729 = 1^3 + 12^3 = 9^3 + 10^3")

print()
print("%d checks, %d failed" % (count, len(failures)))
sys.exit(1 if failures else 0)
