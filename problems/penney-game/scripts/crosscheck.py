#!/usr/bin/env python3
"""Cross-check of Penney's game for patterns of length 3, with a fair coin.

Source: https://en.wikipedia.org/wiki/Penney%27s_game

Run from the problem folder:  python3 scripts/crosscheck.py
Standard library only, a few seconds, exit code 0 only if every check passes.

What it checks, for each of the 8 patterns A and B = (not a2, a1, a2):
  * the exact probability that B appears first is above 1/2;
  * the odds are those of the table on the source page;
  * B is strictly better than every other pattern different from A.
(B = A is left out: the game asks for another sequence.)

How:
  1. No model of the game: every one of the 2^18 toss strings is scanned for
     the first appearance of each pattern. For each of the 56 ordered pairs
     this gives exact lower and upper bounds on the winning probability.
  2. Exact distribution after 400 tosses, in integers, for much tighter bounds.
  3. The exact values: linear equations on the last two tosses, solved with
     fractions. They must lie inside the bounds of 1 and 2.
  4. Controls: false variants of the claim that the same tests must reject.
"""

import sys
from fractions import Fraction
from itertools import product

PATTERNS = ["".join(p) for p in product("HT", repeat=3)]
PAIRS = [(a, b) for a in PATTERNS for b in PATTERNS if a != b]
HALF = Fraction(1, 2)

# Copied from the source page: A -> (B, odds in favour of B, to 1).
TABLE = {
    "HHH": ("THH", 7),
    "HHT": ("THH", 3),
    "HTH": ("HHT", 2),
    "HTT": ("HHT", 2),
    "THH": ("TTH", 2),
    "THT": ("TTH", 2),
    "TTH": ("HTT", 3),
    "TTT": ("HTT", 7),
}

failures = []


def check(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        failures.append(name)


def flip(c):
    return "T" if c == "H" else "H"


def rule(a):
    return flip(a[1]) + a[:2]


def brute_force(n=18):
    """Bounds on P(b first), from all strings of n tosses."""
    wins = {pair: 0 for pair in PAIRS}
    for tosses in product("HT", repeat=n):
        s = "".join(tosses)
        first = {}
        for p in PATTERNS:
            i = s.find(p)
            first[p] = i if i >= 0 else n
        for a, b in PAIRS:
            # Two different patterns of equal length never end together.
            if first[b] < first[a]:
                wins[a, b] += 1
    total = 2 ** n
    return {
        (a, b): (Fraction(wins[a, b], total), 1 - Fraction(wins[b, a], total))
        for a, b in PAIRS
    }


def long_run(a, b, n=400):
    """Bounds on P(b first) from the exact distribution after n tosses."""
    alive = {"": 1}
    won_a = won_b = 0
    for _ in range(n):
        following = {}
        won_a *= 2
        won_b *= 2
        for tail, count in alive.items():
            for c in "HT":
                s = tail + c
                if s == a:
                    won_a += count
                elif s == b:
                    won_b += count
                else:
                    key = s[-2:]
                    following[key] = following.get(key, 0) + count
        alive = following
    total = 2 ** n
    return Fraction(won_b, total), 1 - Fraction(won_a, total)


def exact(a, b):
    """P(b appears before a), solved over the histories of length <= 2."""
    states = [""] + ["".join(p) for k in (1, 2) for p in product("HT", repeat=k)]
    index = {s: i for i, s in enumerate(states)}
    size = len(states)
    rows = []
    for s in states:
        row = [Fraction(0)] * (size + 1)
        row[index[s]] += 1
        for c in "HT":
            t = s + c
            if t == b:
                row[size] += HALF
            elif t != a:
                row[index[t[-2:]]] -= HALF
        rows.append(row)
    for col in range(size):
        pivot = next(r for r in range(col, size) if rows[r][col] != 0)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        rows[col] = [x / rows[col][col] for x in rows[col]]
        for r in range(size):
            if r != col and rows[r][col] != 0:
                factor = rows[r][col]
                rows[r] = [x - factor * y for x, y in zip(rows[r], rows[col])]
    return rows[index[""]][size]


def beats_half(p, choose):
    return all(choose(a) != a and p[a, choose(a)] > HALF for a in PATTERNS)


def is_strict_best(p, choose):
    return all(
        choose(a) != a
        and all(
            p[a, choose(a)] > p[a, other]
            for other in PATTERNS
            if other not in (a, choose(a))
        )
        for a in PATTERNS
    )


def odds_match(p, table):
    return all(p[a, b] == Fraction(k, k + 1) for a, (b, k) in table.items())


def main():
    p = {pair: exact(*pair) for pair in PAIRS}

    short = brute_force()
    check("exact values inside the bounds of all 2^18 strings (56 pairs)",
          all(short[k][0] <= p[k] <= short[k][1] for k in PAIRS))
    far = {pair: long_run(*pair) for pair in PAIRS}
    check("exact values inside the 400-toss bounds, width below 1e-12",
          all(far[k][0] <= p[k] <= far[k][1]
              and far[k][1] - far[k][0] < Fraction(1, 10 ** 12) for k in PAIRS))
    check("P(b first) + P(a first) = 1",
          all(p[a, b] + p[b, a] == 1 for a, b in PAIRS))

    check("rule gives the B column of the source table",
          all(rule(a) == TABLE[a][0] for a in PATTERNS))
    check("B of the rule wins with probability > 1/2 (8 cases)",
          beats_half(p, rule))
    check("odds are those of the source table", odds_match(p, TABLE))
    check("B of the rule is strictly the best reply", is_strict_best(p, rule))

    # The same three facts from the bounds alone, without the equation solver.
    check("> 1/2 from the 400-toss lower bounds",
          all(far[a, rule(a)][0] > HALF for a in PATTERNS))
    check("strictly best from the 400-toss bounds",
          all(far[a, rule(a)][0] > far[a, o][1]
              for a in PATTERNS for o in PATTERNS if o not in (a, rule(a))))

    print("\n A    B    P(B wins)  odds")
    for a in PATTERNS:
        q = p[a, rule(a)]
        print(f" {a}  {rule(a)}  {str(q):>9}  {q / (1 - q)} to 1")

    print("\nControls (each false variant must be rejected):")
    variants = {
        "reply = (not a1, a1, a2)": lambda a: flip(a[0]) + a[:2],
        "reply = (a2, a1, a2)": lambda a: a[1] + a[:2],
        "reply = complement of A": lambda a: "".join(map(flip, a)),
        "reply = (not a2, a2, a3)": lambda a: flip(a[1]) + a[1:],
    }
    for name, choose in variants.items():
        check(f"control rejected as best reply: {name}",
              not is_strict_best(p, choose))
    check("control rejected: complement of A does not beat 1/2",
          not beats_half(p, variants["reply = complement of A"]))
    wrong = dict(TABLE, HTH=("HHT", 3))
    check("control rejected: table with 3 to 1 for HTH",
          not odds_match(p, wrong))

    print()
    if failures:
        print(f"{len(failures)} check(s) failed")
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
