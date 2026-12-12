#!/usr/bin/env python3
"""Direct computational cross-check of the zero-one principle for sorting networks.

Statement (https://en.wikipedia.org/wiki/Sorting_network, "Zero-one principle"):
if a sorting network correctly sorts all 2^n sequences of zeros and ones, then it
also sorts arbitrary ordered inputs.

No lemma of any proof is used: networks are simply run on inputs.  A comparator
(i, j) puts the smaller value on wire i and the larger on wire j.  "Sorts" means
the output is non-decreasing from wire 0 to wire n-1.  Comparators with i > j
(non-standard orientation) are included in the enumeration.

Because a comparator network only compares values, the inputs of length n over
{0..n-1} (all n^n tuples, ties included) represent every weak order pattern of n
items of any totally ordered type; the script checks all of them.

Checks:
  A. exhaustive: every comparator network (both orientations) of any length for
     n = 1..4, of length <= 5 for n = 5, and every standard network (i < j) of
     any length for n = 5: "sorts all 0/1 inputs" iff "sorts all n^n inputs"
     (hence the statement for each);
  B. random networks and known sorters (odd-even transposition, insertion,
     Batcher) with one comparator deleted, n = 2..7, against all n^n inputs;
  C. known sorters for larger n on random inputs of other ordered types
     (negative/huge integers, floats with infinities, fractions, strings,
     tuples, booleans), with many repeated values;
  D. negative controls: broken networks must fail; testing only some 0/1 inputs
     or only sorted-by-weight-subset inputs must be shown insufficient; a
     non-comparator gadget that sorts all 0/1 inputs must fail on integers (so
     the input runner can detect a failure); partial orders are outside the
     statement and must fail.

Python standard library only.  Run:  python3 crosscheck.py
Exit status 0 only if every check passes.
"""
import itertools
import random
import sys
from fractions import Fraction

FAILURES = []


def check(cond, label):
    if not cond:
        FAILURES.append(label)
        print("FAIL:", label)


def run(net, seq):
    w = list(seq)
    for i, j in net:
        a, b = w[i], w[j]
        if b < a:
            w[i], w[j] = b, a
    return w


def sorts(net, seq):
    # compare with the true sorted multiset: order and preservation of values
    return run(net, seq) == sorted(seq)


def sorts_all(net, inputs):
    return all(sorts(net, s) for s in inputs)


def binary(n):
    return list(itertools.product((0, 1), repeat=n))


def patterns(n):
    return list(itertools.product(range(n), repeat=n))


# ---------- known sorters ----------
def transposition(n):
    return [(i, i + 1) for r in range(n) for i in range(r % 2, n - 1, 2)]


def insertion(n):
    return [(j - 1, j) for i in range(1, n) for j in range(i, 0, -1)]


def batcher(n):
    """Batcher merge-exchange (Knuth, Algorithm 5.2.2M), any n >= 2."""
    net = []
    if n < 2:
        return net
    t = (n - 1).bit_length()
    p = 1 << (t - 1)
    while p > 0:
        q, r, d = 1 << (t - 1), 0, p
        while True:
            for i in range(n - d):
                if i & p == r:
                    net.append((i, i + d))
            if q == p:
                break
            d, q, r = q - p, q >> 1, p
        p >>= 1
    return net


# ---------- A. exhaustive ----------
def image_tables(n, base):
    """Tables to apply a comparator to a *set* of base-ary inputs of length n,
    the set being a bitmask (bit k = tuple whose digit at wire w is k's digit w)."""
    tables = {}
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            groups = {}
            for k in range(base ** n):
                d = k // base ** i % base - k // base ** j % base
                if d > 0:
                    groups[d] = groups.get(d, 0) | (1 << k)
            moved = 0
            for m in groups.values():
                moved |= m
            tables[i, j] = (~moved, [(m, d * (base ** j - base ** i)) for d, m in groups.items()])
    return tables


def apply_set(table, state):
    keep, groups = table
    out = state & keep
    for mask, shift in groups:
        part = state & mask
        out |= part << shift if shift >= 0 else part >> -shift
    return out


def unsorted_mask(n, base):
    m = 0
    for k in range(base ** n):
        digits = [k // base ** w % base for w in range(n)]
        if digits != sorted(digits):
            m |= 1 << k
    return m


def exhaustive(n, max_len, standard_only=False):
    """Breadth-first over the joint image sets (0/1 inputs, all n^n inputs).
    A network sorts a family of inputs iff its image set has no unsorted tuple
    (swaps keep the multiset), and extensions depend only on the image set.  So
    if the search closes, it covers comparator networks of EVERY length."""
    t2, tn = image_tables(n, 2), image_tables(n, max(n, 1))
    bad2, badn = unsorted_mask(n, 2), unsorted_mask(n, n)
    comps = [c for c in t2 if c[0] < c[1] or not standard_only]
    start = ((1 << 2 ** n) - 1, (1 << n ** n) - 1)
    seen = {start}
    frontier = [start]
    good = depth = 0
    while True:
        for bv, pv in frontier:
            z, g = not bv & bad2, not pv & badn
            good += z
            if z != g:
                check(False, "exhaustive n=%d depth=%d zero-one=%s general=%s" % (n, depth, z, g))
        if depth == max_len:
            return len(seen), good, False
        nxt = []
        for bv, pv in frontier:
            for c in comps:
                st = (apply_set(t2[c], bv), apply_set(tn[c], pv))
                if st not in seen:
                    seen.add(st)
                    nxt.append(st)
        if not nxt:
            return len(seen), good, True
        frontier = nxt
        depth += 1


# ---------- B. random and damaged networks ----------
def randomized(rng):
    total = good = bad = 0
    for n in range(2, 8):
        bins, pats = binary(n), patterns(n)
        nets = []
        for base in (transposition(n), insertion(n), batcher(n)):
            check(sorts_all(base, bins), "known sorter fails on 0/1, n=%d" % n)
            check(sorts_all(base, pats), "known sorter fails on patterns, n=%d" % n)
            nets.append(base)
            nets += [base[:k] + base[k + 1:] for k in range(len(base))]
        for _ in range(600 if n <= 5 else 120):
            length = rng.randrange(0, 2 * n * (n - 1) // 2 + 3)
            net = [tuple(rng.sample(range(n), 2)) for _ in range(length)]
            nets.append(net)
            nets.append(net + batcher(n)[: rng.randrange(len(batcher(n)) + 1)])
        for net in nets:
            z = sorts_all(net, bins)
            g = sorts_all(net, pats)
            check(z == g, "random n=%d net=%s zero-one=%s general=%s" % (n, net, z, g))
            total += 1
            good += z
            bad += not z
    check(good > 0 and bad > 0, "random sample is one-sided")
    return total, good, bad


# ---------- C. other ordered types ----------
def other_types(rng):
    pools = {
        "ints": [-10**30, -7, -1, 0, 1, 2, 10**30],
        "floats": [float("-inf"), -2.5, 0.0, 1e-300, 3.14, float("inf")],
        "fractions": [Fraction(1, 3), Fraction(333, 1000), Fraction(-5, 2), Fraction(2, 6), 1],
        "strings": ["", "a", "A", "aa", "b", "Z", "é", "10", "9"],
        "tuples": [(), (0,), (0, 0), (0, 1), (1,), (1, -1)],
        "bools": [False, True],
    }
    count = 0
    for n in range(2, 17):
        nets = [transposition(n), insertion(n), batcher(n)]
        for net in nets:
            # premise must hold before the conclusion is tested
            check(sorts_all(net, binary(n)), "sorter fails on 0/1, n=%d" % n)
            for name, pool in pools.items():
                for _ in range(40):
                    s = [rng.choice(pool) for _ in range(n)]
                    check(sorts(net, s), "%s n=%d input=%r" % (name, n, s))
                    count += 1
            for _ in range(60):
                s = [rng.random() for _ in range(n)]
                check(sorts(net, s), "distinct floats n=%d" % n)
                count += 1
    return count


# ---------- D. negative controls ----------
def controls():
    for n in range(2, 8):
        check(not sorts_all([], binary(n)), "empty network passed 0/1 n=%d" % n)
        check(not sorts_all([], patterns(n)), "empty network passed general n=%d" % n)
        reverse = [(j, i) for i, j in batcher(n)]
        check(not sorts_all(reverse, patterns(n)), "reversed sorter passed n=%d" % n)

    # The hypothesis "all 2^n" cannot be weakened: for each n there must be a
    # network sorting every 0/1 input except some, which fails in general; and
    # testing only the inputs with at most one 1 does not suffice.
    for n in range(4, 8):
        few = [s for s in binary(n) if sum(s) <= 1]
        # bubble the maximum to the end once: handles every input with one 1
        net = [(i, i + 1) for i in range(n - 1)]
        check(sorts_all(net, few), "control premise n=%d" % n)
        check(not sorts_all(net, patterns(n)), "weak hypothesis not refuted n=%d" % n)

    # A network failing exactly one 0/1 input still fails in general.
    near = None
    for length in range(1, 6):
        for net in itertools.product([(0, 1), (1, 2), (2, 3), (0, 2), (1, 3), (0, 3)], repeat=length):
            if sum(not sorts(net, s) for s in binary(4)) == 1:
                near = list(net)
                break
        if near:
            break
    check(near is not None, "no near-sorter found")
    if near:
        check(not sorts_all(near, patterns(4)), "near-sorter sorts everything")

    # A non-comparator device that is correct on every 0/1 input but not in
    # general (outputs indicator of v >= 1 counts): shows the test on general
    # inputs is not implied for arbitrary devices.
    def fake(seq):
        ones = sum(1 for v in seq if v == 1)
        return [0] * (len(seq) - ones) + [1] * ones

    for n in range(3, 6):  # for n = 2 the general inputs are only 0/1
        check(all(fake(s) == sorted(s) for s in binary(n)), "fake premise n=%d" % n)
        check(any(fake(s) != sorted(s) for s in patterns(n)), "fake not detected n=%d" % n)

    # Partial order (sets under inclusion) is not an ordered input in the sense
    # of the statement: a 0/1-valid sorter need not output a chain.
    a, b = frozenset([1]), frozenset([2])
    out = run(batcher(2), [b, a])
    check(not out[0] <= out[1], "partial order control")


def main():
    rng = random.Random(20261212)
    for n, max_len in ((1, 99), (2, 99), (3, 99), (4, 99), (5, 5)):
        states, good, closed = exhaustive(n, max_len)
        print("A n=%d: %d distinct behaviours (%d sorting), %s, %d general inputs"
              % (n, states, good, "all lengths" if closed else "length<=%d" % max_len, n ** n))
        if n <= 4:
            check(closed and good > 0, "exhaustive n=%d incomplete" % n)
    states, good, closed = exhaustive(5, 99, standard_only=True)
    print("A n=5 standard comparators (i<j): %d distinct behaviours (%d sorting), all lengths"
          % (states, good))
    check(closed and good > 0, "exhaustive n=5 standard incomplete")
    # the bitmask runner must agree with the direct runner
    t = image_tables(3, 3)
    for c in t:
        for k in range(27):
            seq = [k // 3 ** w % 3 for w in range(3)]
            out = sum(v * 3 ** w for w, v in enumerate(run([c], seq)))
            check(apply_set(t[c], 1 << k) == 1 << out, "bitmask runner %s %s" % (c, seq))
    total, good, bad = randomized(rng)
    print("B: %d networks (%d sorting, %d not), all n^n inputs, n=2..7" % (total, good, bad))
    print("C: %d runs on other ordered types, n=2..16" % other_types(rng))
    controls()
    print("D: negative controls done")
    if FAILURES:
        print("%d FAILURE(S)" % len(FAILURES))
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
