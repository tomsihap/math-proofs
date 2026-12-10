#!/usr/bin/env python3
"""Exact numerical verification for OEIS A307804 (Kurkov's two conjectures).

What it checks, in exact rational arithmetic (no floating point):

  1. Definitions. `table`, `aux` and `inverse_euler` follow the Lean statement
     (statements/oeis-a307804.lean in lefttosolve2/open-math-agents): `table`
     and `aux` by their recurrences, `inverse_euler` as the exponential
     coefficients of F' composed with the compositional inverse of F.
  2. Bridge. table(b)[n][k] == n! [x^n] F(x)^k / k!  with F = sum b(n) x^n/n!.
  3. The three claims, for random rational sequences b with b(1) = 1, on all
     rows up to N (so (c) is checked for n, k < N):
       (a) T(n,n) = 1
       (b) (n-k) T(n,k) = sum_{j=2..n-k+1} c(j-1) C(n,j) T(n-j+1,k),  0 < k < n
       (c) T(n+1,k+1)  = sum_{j=k..n} C(j,k) d(j-k) T(n,j)
  4. The key series identities used in the proof: G F' = x F' - F, and
     R(F) = F' with R computed from the inverse series (not from this equation).
  5. d(n) against the closed form (n-1)! [x^(n-1)] F'' (x/F)^n given in OEIS
     A356145, and against its first polynomials.
  6. Graph specialisation. Brute-force enumeration of 2-regular digraphs
     (n <= 6) by number of weak components, against the OEIS data. For larger n
     the connected counts are derived from the total counts by the exponential
     formula, so they agree with the Lean `connectedCount` by direct count only
     for n <= 6, and with the OEIS rows for n <= 9. Then (a), (b), (c) again.
  7. Negative controls: the checks fail when they should (b(1) != 1, wrong c,
     wrong d).

This is evidence, not a proof. The proof is in ../proof.md.

Run:  python3 problems/oeis-a307804/scripts/verify.py
Python standard library only. Takes a few seconds.
"""

import random
import sys
from fractions import Fraction
from math import comb, factorial

# First rows of A307804, copied from https://oeis.org/A307804 (rows n = 0..9).
OEIS_ROWS = [
    [1],
    [0, 1],
    [0, 2, 1],
    [0, 14, 6, 1],
    [0, 201, 68, 12, 1],
    [0, 4704, 1285, 200, 20, 1],
    [0, 160890, 36214, 4815, 460, 30, 1],
    [0, 7538040, 1422288, 160594, 13755, 910, 42, 1],
    [0, 462869190, 74416131, 7151984, 535864, 33110, 1624, 56, 1],
    [0, 36055948320, 5016901734, 413347787, 26821368, 1490664, 70686, 2688, 72, 1],
]


# --- Definitions, as in the Lean statement -----------------------------------

def table(b, N):
    """T[n][k] for 0 <= n, k <= N.

    T(0,k) = [k = 0];  T(n+1,0) = 0;
    T(n+1,k+1) = sum_{i=0..n} C(n,i) b(i+1) T(n-i,k).
    """
    T = [[Fraction(0)] * (N + 1) for _ in range(N + 1)]
    T[0][0] = Fraction(1)
    for n in range(N):
        for k in range(N):
            T[n + 1][k + 1] = sum(
                comb(n, i) * b[i + 1] * T[n - i][k] for i in range(n + 1)
            )
    return T


def aux(b, N):
    """c[n] for 0 <= n <= N.  Needs b up to index N+1.

    c(0) = 0;  c(n) = n b(n+1) - sum_{j=1..n-1} C(n+1,j+1) b(n-j+1) c(j).
    """
    c = [Fraction(0)] * (N + 1)
    for n in range(1, N + 1):
        c[n] = n * b[n + 1] - sum(
            comb(n + 1, j + 1) * b[n - j + 1] * c[j] for j in range(1, n)
        )
    return c


# --- Truncated power series over Q (lists of ordinary coefficients) ----------

def s_mul(p, q, N):
    r = [Fraction(0)] * (N + 1)
    for i, pi in enumerate(p):
        if pi:
            for j in range(min(len(q), N + 1 - i)):
                r[i + j] += pi * q[j]
    return r


def s_deriv(p, N):
    """Derivative, returned with N+1 coefficients (the last one may be lost)."""
    d = [(i + 1) * p[i + 1] for i in range(len(p) - 1)]
    return (d + [Fraction(0)] * (N + 1))[: N + 1]


def s_powers(p, N):
    """[p^0, p^1, ..., p^N], each truncated at degree N."""
    one = [Fraction(1)] + [Fraction(0)] * N
    out = [one]
    for _ in range(N):
        out.append(s_mul(out[-1], p, N))
    return out


def egf_F(b, N):
    """F = sum_{n>=1} b(n) x^n / n!, truncated at degree N."""
    return [Fraction(0)] + [Fraction(b[n], factorial(n)) for n in range(1, N + 1)]


def reversion(F, N):
    """Compositional inverse of F (F[0] = 0, F[1] = 1), truncated at degree N.

    Solves Fbar(F(x)) = x by back-substitution, using [x^n] F^n = 1.
    """
    pw = s_powers(F[: N + 1], N)
    g = [Fraction(0)] * (N + 1)
    for n in range(1, N + 1):
        g[n] = (1 if n == 1 else 0) - sum(g[m] * pw[m][n] for m in range(1, n))
    return g


def s_compose(p, q_powers, N):
    """p(q(x)) truncated at degree N, given the powers of q (q has no constant term)."""
    return [sum(p[m] * q_powers[m][n] for m in range(N + 1)) for n in range(N + 1)]


def inverse_euler(b, N):
    """d[n] = n! [x^n] R for 0 <= n <= N, where R = F' o Fbar, as in Lean
    (`rate` substitutes the inverse series of F into the derivative of F).

    Returns (d, r) with r the ordinary coefficients of R. Needs b up to N+1.
    """
    F = egf_F(b, N + 1)
    dF = s_deriv(F, N)
    Fbar = reversion(F, N)
    r = s_compose(dF, s_powers(Fbar, N), N)
    return [factorial(n) * r[n] for n in range(N + 1)], r


# --- The three claims --------------------------------------------------------

def check_claims(b, N, c=None, d=None):
    """Return the list of failed checks for the sequence b, on rows up to N."""
    T = table(b, N)
    c = aux(b, N) if c is None else c
    d = inverse_euler(b, N)[0] if d is None else d
    bad = []
    for n in range(N + 1):
        if T[n][n] != 1:
            bad.append(("a", n, n))
    for n in range(1, N + 1):
        for k in range(1, n):
            rhs = sum(
                c[j - 1] * comb(n, j) * T[n - j + 1][k] for j in range(2, n - k + 2)
            )
            if (n - k) * T[n][k] != rhs:
                bad.append(("b", n, k))
    for n in range(N):
        for k in range(N):  # includes k > n, where both sides must be 0
            rhs = sum(comb(j, k) * d[j - k] * T[n][j] for j in range(k, n + 1))
            if T[n + 1][k + 1] != rhs:
                bad.append(("c", n, k))
    return bad


def check_bridge_and_identities(b, N):
    """Bridge T(n,k) = n![x^n] F^k/k!, and G F' = xF' - F, R(F) = F'."""
    T = table(b, N)
    F = egf_F(b, N + 1)
    pw = s_powers(F[: N + 1], N)
    bad = []
    for n in range(N + 1):
        for k in range(N + 1):
            if T[n][k] != factorial(n) * pw[k][n] / factorial(k):
                bad.append(("bridge", n, k))
    # G = sum_{i>=1} c(i-1) x^i / i!
    c = aux(b, N)
    G = [Fraction(0)] + [Fraction(c[i - 1], factorial(i)) for i in range(1, N + 1)]
    dF = s_deriv(F, N)
    lhs = s_mul(G, dF, N)
    x_dF = [Fraction(0)] + dF[:N]
    if lhs != [x_dF[i] - F[i] for i in range(N + 1)]:
        bad.append(("G F' = x F' - F",))
    # The inverse series is two-sided: Fbar(F) = x by construction, F(Fbar) = x is a check.
    x = [Fraction(0), Fraction(1)] + [Fraction(0)] * (N - 1)
    Fbar = reversion(F, N)
    if s_compose(F[: N + 1], s_powers(Fbar, N), N) != x:
        bad.append(("F(Fbar) = x",))
    # R(F) = F', with R = F' o Fbar computed independently of this equation.
    _, r = inverse_euler(b, N)
    if s_compose(r, pw, N) != dF:
        bad.append(("R(F) = F'",))
    return bad


def check_a356145(b, N):
    """d(n) = (n-1)! [x^(n-1)] F''(x) (x/F(x))^n for n > 0 (closed form given
    in A356145), d(0) = 1, and the first three polynomials of that entry."""
    d, _ = inverse_euler(b, N)
    F = egf_F(b, N + 2)
    d2F = s_deriv(s_deriv(F, N + 1), N)
    # x / F(x) = 1 / (1 + F_2 x + F_3 x^2 + ...)
    u = F[1: N + 2]
    inv = [Fraction(0)] * (N + 1)
    inv[0] = Fraction(1)
    for n in range(1, N + 1):
        inv[n] = -sum(u[i] * inv[n - i] for i in range(1, n + 1))
    bad = [] if d[0] == 1 else [("d0",)]
    p = [Fraction(1)] + [Fraction(0)] * N
    for n in range(1, N + 1):
        p = s_mul(p, inv, N)
        if d[n] != factorial(n - 1) * s_mul(d2F, p, N)[n - 1]:
            bad.append(("A356145 closed form", n))
    # First polynomials, a_k = b(k+1): E1 = a1, E2 = a2 - a1^2, E3 = a3 - 4 a1 a2 + 3 a1^3
    a1, a2, a3 = b[2], b[3], b[4]
    if N >= 3 and (d[1], d[2], d[3]) != (a1, a2 - a1 ** 2, a3 - 4 * a1 * a2 + 3 * a1 ** 3):
        bad.append(("A356145 polynomials",))
    return bad


# --- Graph specialisation ----------------------------------------------------

def brute_force_by_components(n):
    """Count n x n matrices over {0,1,2} with all row and column sums 2,
    by number of weak components of the digraph (arc i -> j with multiplicity G[i][j]).

    Returns counts[k] for 0 <= k <= n.
    """
    rows = []
    for i in range(n):
        r = [0] * n
        r[i] = 2
        rows.append(tuple(r))
        for j in range(i + 1, n):
            r = [0] * n
            r[i] = r[j] = 1
            rows.append(tuple(r))
    counts = [0] * (n + 1)
    cap = [2] * n
    chosen = []

    def components():
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i, r in enumerate(chosen):
            for j, v in enumerate(r):
                if v:
                    parent[find(i)] = find(j)
        return len({find(x) for x in range(n)})

    def rec(i):
        if i == n:
            counts[components()] += 1
            return
        for r in rows:
            if all(r[j] <= cap[j] for j in range(n)):
                for j in range(n):
                    cap[j] -= r[j]
                chosen.append(r)
                rec(i + 1)
                chosen.pop()
                for j in range(n):
                    cap[j] += r[j]

    if n == 0:
        counts[0] = 1
    else:
        rec(0)
    return counts


def all_counts(N):
    """a[n] = number of n x n nonnegative integer matrices with all row and
    column sums 2, for 0 <= n <= N. Fill rows one by one; the state is the
    number of columns with remaining capacity 2 and 1."""
    a = []
    for n in range(N + 1):
        states = {(n, 0): 1}
        for _ in range(n):
            nxt = {}

            def add(s, w):
                if w:
                    nxt[s] = nxt.get(s, 0) + w

            for (c2, c1), w in states.items():
                add((c2 - 1, c1), w * c2)                 # one column, entry 2
                add((c2 - 2, c1 + 2), w * comb(c2, 2))    # two columns of capacity 2
                add((c2 - 1, c1), w * c2 * c1)            # capacities 2 and 1
                add((c2, c1 - 2), w * comb(c1, 2))        # two columns of capacity 1
            states = nxt
        a.append(states.get((0, 0), 0))
    return a


def connected_counts(N):
    """b[n] = number of connected ones, from a[n] by removing the component of
    vertex 1:  a(n) = sum_{i=0..n-1} C(n-1,i) b(i+1) a(n-1-i).  b[0] = 0."""
    a = all_counts(N)
    b = [0] * (N + 1)
    for n in range(1, N + 1):
        b[n] = a[n] - sum(comb(n - 1, i) * b[i + 1] * a[n - 1 - i] for i in range(n - 1))
    return b


# --- Driver ------------------------------------------------------------------

def random_b(rng, N):
    """Random rational sequence with b(1) = 1 (index 0 unused)."""
    return [Fraction(0), Fraction(1)] + [
        Fraction(rng.randint(-9, 9), rng.randint(1, 5)) for _ in range(N)
    ]


def main():
    failures = []

    def report(name, bad):
        print(f"  [{'ok' if not bad else 'FAIL'}] {name}")
        if bad:
            failures.append((name, bad[:5]))

    rng = random.Random(307804)
    N = 12
    print(f"Random rational b with b(1) = 1, rows up to {N}:")
    for t in range(8):
        b = random_b(rng, N + 2)
        report(f"sample {t}: bridge and series identities", check_bridge_and_identities(b, N))
        report(f"sample {t}: claims (a), (b), (c)", check_claims(b, N))
        report(f"sample {t}: d(n) against A356145", check_a356145(b, N))

    print("Special case b(n) = 1 (F = e^x - 1, Stirling numbers of the second kind):")
    ones = [Fraction(0)] + [Fraction(1)] * (N + 2)
    d, _ = inverse_euler(ones, N)
    report("d = 1, 1, 0, 0, ...", [] if d == [1, 1] + [0] * (N - 1) else [d])
    report("claims (a), (b), (c)", check_claims(ones, N))

    print("Graph specialisation:")
    M = 6
    brute = [brute_force_by_components(n) for n in range(M + 1)]
    report(
        f"brute-force triangle (n <= {M}) equals the OEIS rows",
        [n for n in range(M + 1) if brute[n] != OEIS_ROWS[n]],
    )
    NG = 16
    bg = connected_counts(NG + 2)
    report(
        f"connected counts: transfer matrix equals brute force (n <= {M})",
        [n for n in range(1, M + 1) if bg[n] != brute[n][1]],
    )
    report("connectedCount(1) = 1", [] if bg[1] == 1 else [bg[1]])
    bq = [Fraction(v) for v in bg]
    Tg = table(bq, NG)
    report(
        "table(connectedCount) equals the OEIS rows (n <= 9)",
        [n for n in range(10) if [int(v) for v in Tg[n][: n + 1]] != OEIS_ROWS[n]],
    )
    report(f"claims (a), (b), (c), rows up to {NG}", check_claims(bq, NG))

    print("Negative controls (each must be detected as false):")
    b2 = random_b(rng, N + 2)
    b2[1] = Fraction(2)
    bad = check_claims(b2, N)
    report("b(1) = 2 breaks (a) and (b)", [] if {x[0] for x in bad} >= {"a", "b"} else [bad[:3]])
    b3 = random_b(rng, N + 2)
    c_wrong = aux(b3, N)
    c_wrong[3] += 1
    bad = check_claims(b3, N, c=c_wrong)
    report("a perturbed c(3) breaks (b)", [] if any(x[0] == "b" for x in bad) else ["undetected"])
    d_wrong = inverse_euler(b3, N)[0]
    d_wrong[2] += 1
    bad = check_claims(b3, N, d=d_wrong)
    report("a perturbed d(2) breaks (c)", [] if any(x[0] == "c" for x in bad) else ["undetected"])

    if failures:
        print("\nFAILED:")
        for name, bad in failures:
            print("  ", name, bad)
        return 1
    print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
