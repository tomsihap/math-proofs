#!/usr/bin/env python3
"""Numerical verification for OEIS A088884 (the two conjectural comments).

For a natural number p, concat_rev(p) is the decimal concatenation of p with
its digit reversal, as in the Lean statement (statements/oeis-a088884.lean in
lefttosolve2/open-math-agents): p * 10^L + reverse(p), L = number of digits.

What it checks:

  1. Definition. concat_rev by the formula equals the string concatenation, and
     the first terms of the sequence match the OEIS data.
  2. Lemma 1 of proof.md: concat_rev(n) = 2n (mod 3) for every n < 10^6.
  3. Lemma 2 of proof.md: concat_rev(n) >= 20 for every 2 <= n < 10^6.
  4. Theorem 1: for the first 100000 primes p, if concat_rev(p) - 2 is prime
     and p != 3 then p % 6 == 5.
  5. Theorem 2: for the first 100000 primes p, concat_rev(p) - 2 and
     concat_rev(p) + 2 are not both prime.
  6. Corollary of proof.md (companion sequence A088883): for the same primes,
     if concat_rev(p) + 2 is prime then p % 6 == 1.
  7. Negative controls: the hypothesis p != 3 cannot be dropped, and the
     stronger claim p % 12 == 5 is false, so check 4 can fail.

This is a check, not a proof: the proof is in proof.md and in lean/.

Run:  python3 problems/oeis-a088884/scripts/verify.py
Python standard library only. Takes a few seconds.
"""

import sys

N_ALL = 10**6            # range for the lemmas
N_PRIMES = 100_000       # number of primes for the theorems
SIEVE_LIMIT = 1_299_709  # the 100000th prime

# First terms of A088884, from https://oeis.org/A088884
OEIS_TERMS = [3, 5, 11, 53, 107, 131, 149, 167, 179, 191, 311, 317, 389, 503,
              599, 947, 971, 1049]

MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    """Deterministic Miller-Rabin, valid for n < 3.3 * 10^24."""
    if n < 2:
        return False
    for q in MR_BASES:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def digits_le(n):
    """Little-endian decimal digits, [] for 0 (as Nat.digits 10 n)."""
    out = []
    while n > 0:
        out.append(n % 10)
        n //= 10
    return out


def of_digits_le(ds):
    """Value of a little-endian digit list (as Nat.ofDigits 10)."""
    value = 0
    for d in reversed(ds):
        value = 10 * value + d
    return value


def concat_rev(p):
    ds = digits_le(p)
    return p * 10 ** len(ds) + of_digits_le(ds[::-1])


def primes_up_to(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i in range(limit + 1) if sieve[i]]


def main():
    failures = []

    def check(name, ok):
        print(("ok   " if ok else "FAIL ") + name)
        if not ok:
            failures.append(name)

    # 1. Definition
    check("concat_rev matches string concatenation for 1 <= n < 10^5",
          all(concat_rev(n) == int(str(n) + str(n)[::-1]) for n in range(1, 10**5)))
    check("concat_rev(53) = 5335 (OEIS example), concat_rev(0) = 0",
          concat_rev(53) == 5335 and concat_rev(0) == 0)

    # 2 and 3. The lemmas
    check("Lemma 1: concat_rev(n) = 2n (mod 3) for n < 10^6",
          all(concat_rev(n) % 3 == 2 * n % 3 for n in range(N_ALL)))
    check("Lemma 2: concat_rev(n) >= 20 for 2 <= n < 10^6",
          all(concat_rev(n) >= 20 for n in range(2, N_ALL)))

    primes = primes_up_to(SIEVE_LIMIT)
    check("sieve gives exactly the first 100000 primes",
          len(primes) == N_PRIMES and primes[-1] == SIEVE_LIMIT)

    minus = [p for p in primes if is_prime(concat_rev(p) - 2)]   # terms of A088884
    plus = set(p for p in primes if is_prime(concat_rev(p) + 2))

    check("first terms match the OEIS data", minus[:len(OEIS_TERMS)] == OEIS_TERMS)

    # 4. Theorem 1
    check("Theorem 1: every term other than 3 is 5 mod 6 (%d terms)" % len(minus),
          all(p == 3 or p % 6 == 5 for p in minus))

    # 5. Theorem 2
    check("Theorem 2: concat_rev(p) - 2 and + 2 never both prime (both lists non-empty)",
          len(minus) > 0 and len(plus) > 0 and not any(p in plus for p in minus))

    # 6. Corollary
    check("Corollary: if concat_rev(p) + 2 is prime then p is 1 mod 6 (%d primes)" % len(plus),
          all(p % 6 == 1 for p in plus))

    # 7. Negative controls
    check("control: without p != 3, Theorem 1 fails (3 is a term, 3 % 6 = 3)",
          3 in minus and not all(p % 6 == 5 for p in minus))
    check("control: the stronger claim p % 12 == 5 is false",
          not all(p == 3 or p % 12 == 5 for p in minus))

    print()
    if failures:
        print("%d check(s) FAILED" % len(failures))
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
