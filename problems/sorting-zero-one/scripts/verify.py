#!/usr/bin/env python3
"""Numerical verification for the zero-one principle for sorting networks.

Statement of proof.md (Theorem): a comparator network on n wires sorts every
input made of zeros and ones (2^n inputs) if and only if it sorts every input,
whatever totally ordered set the values come from, repeated values allowed.
Corollary: it is also the same as sorting the n! arrangements of 1, 2, ..., n.

Conventions, as in proof.md. Wires are numbered 0, ..., n-1. A comparator
(i, j), i < j, replaces the values x, y of wires i and j by min(x, y) on wire i
and max(x, y) on wire j. A network is a list of comparators, applied from left
to right. min and max are computed from <= alone, by the definition of proof.md
(lo = x if x <= y else y), not with the built-in min, max or sorted.

What "every network" means below. For n <= 4 the script builds every
behaviour that a comparator network on n wires can have, of any length: it
starts from the table "input -> input" over all 4^n inputs with values in
0, 1, 2, 3, applies every comparator to every table found so far, and goes on
until no new table appears. The table of a network followed by a comparator is
computed from the table of the network, so every network of every length has
its table in the list. For n = 5 the same is done over the 32 inputs of zeros
and ones only, and one network is kept for each table.

What it checks:

  1. The example of proof.md: the network (0,1) (2,3) (0,2) (1,3) (1,2) sorts
     the 16 inputs of zeros and ones, the 24 arrangements of 1, 2, 3, 4 and the
     256 inputs with values in 1..4. Without its last comparator it turns
     (3, 1, 4, 2) into (1, 3, 2, 4); the threshold "x > 2" turns that input
     into (1, 0, 1, 0), which comes out as (0, 1, 0, 1). The table of the 16
     inputs of zeros and ones and the two traces are printed, with the numbers
     of inputs that are not sorted (4 of 16, 16 of 24, 104 of 256); on all of
     them the output is out of order between wires 1 and 2 only.
  2. Lemma 1 (the output is a rearrangement of the input): every table for
     n <= 4, and random networks on 2 to 10 wires.
  3. Lemma 2 (a comparator and a monotone map can be exchanged): all maps from
     0..p-1 to 0..q-1 with p <= 5, q <= 4. The monotone ones all satisfy the
     lemma, and every other map breaks it for some pair x, y.
  4. Lemma 3 (a network and a monotone map can be exchanged): every table for
     n <= 4 with every monotone map from 0..3 to itself; random networks on 2
     to 10 wires with random monotone maps into integers, fractions, words and
     pairs.
  5. Lemma 4 (a threshold map is monotone): every threshold on chains of
     integers, fractions, words and pairs.
  6. The Theorem and the Corollary for every network on n <= 4 wires: each
     table sorts all inputs of zeros and ones if and only if it sorts all 4^n
     inputs with values in 0..3, if and only if it sorts all n! arrangements.
  7. The Proposition, for every table for n <= 4 and every input a whose
     output b is not sorted: for every k with b[k] > b[k+1], the threshold at
     b[k+1] gives an input of zeros and ones whose output has a 1 on wire k and
     a 0 on wire k+1.
  8. n = 5: for every table over the inputs of zeros and ones, the network
     kept for it sorts the 120 arrangements of 1..5 if and only if it sorts
     the 32 inputs of zeros and ones (the arrangement that fails is the one
     built in the proof of the Corollary). The sorting ones also sort all 5^5
     inputs with values in 0..4.
  9. Sorting networks on 5 to 10 wires (bubble, odd-even transposition, and
     random ones, all accepted on inputs of zeros and ones only): each sorts
     random inputs with repeated values, as integers, fractions, words and
     pairs, and all arrangements of 1..n (every network for n <= 7, three of
     them for n = 8, none for n = 9, 10). Each of them with one comparator
     removed: if it fails on an input of zeros and ones, it fails on the
     arrangement built in the proof of the Corollary, and the Proposition
     (check 7) holds on that failure; if it does not, it sorts all arrangements
     (n <= 6) or 200 random ones (n >= 7).
 10. The count of the source: 2^n < n! exactly when n >= 4, for n <= 30.
 11. Negative controls, so that the checks above can fail:
     - gates that swap x and y only when x = y + 1 act as comparators on
       zeros and ones but not on integers: the example network built with them
       sorts the 16 inputs of zeros and ones and does not sort (3, 1, 4, 2).
       The test of check 6 (zeros and ones sorted, yet some input not sorted)
       reports the failure.
     - a map that is not monotone (the parity of x) cannot be exchanged with
       the network of the example.
     - a threshold placed at b[k] in place of b[k+1] gives an input of zeros
       and ones that the shortened network sorts.
     - testing fewer inputs is not enough: the shortened network sorts the 10
       inputs of zeros and ones that do not have exactly two ones.

This is a check, not a proof: the proof is in proof.md.

Run:  python3 problems/sorting-zero-one/scripts/verify.py
Python standard library only. Takes a few seconds. Exit code 0 on success,
1 if any check fails.
"""

import itertools
import math
import random
import sys
from fractions import Fraction

SEED = 20261212

NETWORK_5 = [(0, 1), (2, 3), (0, 2), (1, 3), (1, 2)]   # the example of proof.md
NETWORK_4 = NETWORK_5[:-1]                             # the same without (1, 2)
EXAMPLE_INPUT = (3, 1, 4, 2)

WORDS = ["apple", "bean", "cherry", "date", "elder", "fig", "grape", "hazel",
         "iris", "juniper", "kiwi", "lemon", "mango"]


# --------------------------------------------------------------------------
# Networks
# --------------------------------------------------------------------------

def apply_comparator(values, comparator):
    """min on wire i, max on wire j, from <= alone (definition of proof.md)."""
    i, j = comparator
    x, y = values[i], values[j]
    out = list(values)
    out[i] = x if x <= y else y
    out[j] = y if x <= y else x
    return tuple(out)


def run(network, values):
    values = tuple(values)
    for comparator in network:
        values = apply_comparator(values, comparator)
    return values


def trace(network, values):
    """The values on the wires at the start and after each comparator."""
    states = [tuple(values)]
    for comparator in network:
        states.append(apply_comparator(states[-1], comparator))
    return states


def is_sorted(values):
    return all(values[k] <= values[k + 1] for k in range(len(values) - 1))


def descents(values):
    """The k with values[k] > values[k+1], that is, not values[k] <= values[k+1]."""
    return [k for k in range(len(values) - 1) if not values[k] <= values[k + 1]]


def comparators(n):
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def zero_one_inputs(n):
    return list(itertools.product((0, 1), repeat=n))


def arrangements(n):
    return list(itertools.permutations(range(1, n + 1)))


def sorts_all(network, inputs):
    return all(is_sorted(run(network, a)) for a in inputs)


def threshold(t):
    """f_t of proof.md: 1 if x > t (that is, not x <= t), 0 if x <= t."""
    return lambda x: 0 if x <= t else 1


def same_values(a, b):
    """Same values with the same numbers of occurrences, without sorting."""
    b = list(b)
    for x in a:
        if x not in b:
            return False
        b.remove(x)
    return not b


def bubble_network(n):
    return [(i, i + 1) for top in range(n - 1, 0, -1) for i in range(top)]


def transposition_network(n):
    return [(i, i + 1) for r in range(n) for i in range(r % 2, n - 1, 2)]


def random_network(n, length, rng):
    all_comparators = comparators(n)
    return [rng.choice(all_comparators) for _ in range(length)]


def random_sorting_network(n, rng):
    """Random comparators, kept when they change the set of outputs of the
    inputs of zeros and ones, until all these outputs are sorted."""
    all_comparators = comparators(n)
    outputs = set(zero_one_inputs(n))
    network = []
    for _ in range(100000):
        if all(is_sorted(b) for b in outputs):
            return network
        comparator = rng.choice(all_comparators)
        new = {apply_comparator(b, comparator) for b in outputs}
        if new != outputs:
            network.append(comparator)
            outputs = new
    raise RuntimeError("no sorting network found")


def monotone_maps(p, q):
    """All maps f: 0..p-1 -> 0..q-1 with f(0) <= f(1) <= ... as tuples."""
    return list(itertools.combinations_with_replacement(range(q), p))


# Strictly increasing maps from the integers into other totally ordered sets.
ORDERED_TYPES = [
    ("integers", lambda v: 3 * v - 7),
    ("fractions", lambda v: Fraction(2 * v - 5, 7)),
    ("words", lambda v: WORDS[v]),
    ("pairs", lambda v: (v // 3, -5 + v % 3)),
]


# --------------------------------------------------------------------------
# Every behaviour of every network, by closure
# --------------------------------------------------------------------------

def all_tables(n, inputs):
    """Every table (output of each input, in the order of `inputs`) that a
    comparator network on n wires can have, with one network for each."""
    start = tuple(inputs)
    networks = {start: []}
    frontier = [start]
    while frontier:
        new_frontier = []
        for table in frontier:
            for comparator in comparators(n):
                new = tuple(apply_comparator(b, comparator) for b in table)
                if new not in networks:
                    networks[new] = networks[table] + [comparator]
                    new_frontier.append(new)
        frontier = new_frontier
    return networks


def main():
    rng = random.Random(SEED)
    failures = []

    def check(name, ok):
        print(("ok   " if ok else "FAIL ") + name)
        if not ok:
            failures.append(name)

    def show(values):
        return "(" + ", ".join(str(v) for v in values) + ")"

    # ----------------------------------------------------------------------
    # 1. The example of proof.md
    # ----------------------------------------------------------------------
    print("1. The example")
    zo4 = zero_one_inputs(4)
    arr4 = arrangements(4)
    all4 = list(itertools.product(range(1, 5), repeat=4))
    check("network (0,1)(2,3)(0,2)(1,3)(1,2) sorts the %d inputs of zeros and ones" % len(zo4),
          sorts_all(NETWORK_5, zo4))
    check("it sorts the %d arrangements of 1, 2, 3, 4 and the %d inputs with values in 1..4"
          % (len(arr4), len(all4)),
          sorts_all(NETWORK_5, arr4) and sorts_all(NETWORK_5, all4))

    print("     input          all five       without (1,2)")
    for a in zo4:
        short = run(NETWORK_4, a)
        print("     %s   %s   %s%s" % (show(a), show(run(NETWORK_5, a)), show(short),
                                      "" if is_sorted(short) else "   not sorted"))

    out = run(NETWORK_4, EXAMPLE_INPUT)
    check("without (1,2): %s comes out as (1, 3, 2, 4), not sorted" % show(EXAMPLE_INPUT),
          out == (1, 3, 2, 4) and not is_sorted(out) and descents(out) == [1])
    t = out[2]
    f = threshold(t)
    bits = tuple(f(x) for x in EXAMPLE_INPUT)
    bits_out = run(NETWORK_4, bits)
    check("threshold x > %d: the input becomes (1, 0, 1, 0) and comes out as (0, 1, 0, 1), not sorted" % t,
          t == 2 and bits == (1, 0, 1, 0) and bits_out == (0, 1, 0, 1) and not is_sorted(bits_out))
    trace_values = trace(NETWORK_4, EXAMPLE_INPUT)
    trace_bits = trace(NETWORK_4, bits)
    check("at every stage, the zeros and ones are the thresholds of the values",
          all(tuple(f(x) for x in s) == b for s, b in zip(trace_values, trace_bits)))
    print("     stage         values          x > %d" % t)
    for step, (s, b) in enumerate(zip(trace_values, trace_bits)):
        label = "input   " if step == 0 else "after %s" % ("(%d,%d)" % NETWORK_4[step - 1])
        print("     %-12s  %s    %s" % (label, show(s), show(b)))
    full_values = trace(NETWORK_5, EXAMPLE_INPUT)
    full_bits = trace(NETWORK_5, bits)
    check("with (1,2): %s comes out as (1, 2, 3, 4) and (1, 0, 1, 0) as (0, 0, 1, 1)" % show(EXAMPLE_INPUT),
          full_values[-1] == (1, 2, 3, 4) and full_bits[-1] == (0, 0, 1, 1)
          and all(tuple(f(x) for x in s) == b for s, b in zip(full_values, full_bits)))

    bad_zo = [a for a in zo4 if not is_sorted(run(NETWORK_4, a))]
    bad_arr = [a for a in arr4 if not is_sorted(run(NETWORK_4, a))]
    bad_all = [a for a in all4 if not is_sorted(run(NETWORK_4, a))]
    print("     without (1,2), not sorted: %d of %d inputs of zeros and ones: %s"
          % (len(bad_zo), len(zo4), " ".join(show(a) for a in bad_zo)))
    print("     without (1,2), not sorted: %d of %d arrangements of 1..4, %d of %d inputs with values in 1..4"
          % (len(bad_arr), len(arr4), len(bad_all), len(all4)))
    check("without (1,2): 4 inputs of zeros and ones fail, 16 arrangements, 104 inputs with values in 1..4",
          bad_zo == [(0, 1, 0, 1), (0, 1, 1, 0), (1, 0, 0, 1), (1, 0, 1, 0)]
          and len(bad_arr) == 16 and len(bad_all) == 104)
    check("every output that is not sorted is wrong on wires 1 and 2 only",
          all(descents(run(NETWORK_4, a)) == [1] for a in bad_all + bad_zo))

    # ----------------------------------------------------------------------
    # Tables of all networks for n <= 4 (used by checks 2, 4, 6, 7)
    # ----------------------------------------------------------------------
    tables = {}
    for n in (1, 2, 3, 4):
        inputs = list(itertools.product(range(4), repeat=n))
        tables[n] = (inputs, all_tables(n, inputs))
    print()
    print("   behaviours of all comparator networks: " + ", ".join(
        "%d for n = %d" % (len(tables[n][1]), n) for n in (1, 2, 3, 4)))

    # ----------------------------------------------------------------------
    # 2. Lemma 1
    # ----------------------------------------------------------------------
    print()
    print("2. Lemma 1: the output is a rearrangement of the input")
    ok = True
    for n in tables:
        inputs, found = tables[n]
        for table in found:
            if not all(same_values(a, b) for a, b in zip(inputs, table)):
                ok = False
    check("every network on n <= 4 wires, every input with values in 0..3", ok)
    ok = True
    runs = 0
    for n in range(2, 11):
        for _ in range(60):
            network = random_network(n, rng.randint(0, 3 * n), rng)
            for _ in range(10):
                a = tuple(rng.randint(0, n) for _ in range(n))
                runs += 1
                if not same_values(a, run(network, a)):
                    ok = False
    check("random networks on 2 to 10 wires (%d runs)" % runs, ok)

    # ----------------------------------------------------------------------
    # 3. Lemma 2
    # ----------------------------------------------------------------------
    print()
    print("3. Lemma 2: a comparator and a monotone map")

    def commutes_with_comparator(g, p):
        for x in range(p):
            for y in range(p):
                lo, hi = (x, y) if x <= y else (y, x)
                glo, ghi = (g[x], g[y]) if g[x] <= g[y] else (g[y], g[x])
                if g[lo] != glo or g[hi] != ghi:
                    return False
        return True

    ok_monotone = ok_other = True
    n_monotone = n_other = 0
    for p in range(1, 6):
        for q in range(1, 5):
            monotone = set(monotone_maps(p, q))
            for g in itertools.product(range(q), repeat=p):
                if g in monotone:
                    n_monotone += 1
                    if not commutes_with_comparator(g, p):
                        ok_monotone = False
                else:
                    n_other += 1
                    if commutes_with_comparator(g, p):
                        ok_other = False
    check("the %d monotone maps 0..p-1 -> 0..q-1 (p <= 5, q <= 4) satisfy Lemma 2" % n_monotone,
          ok_monotone)
    check("the %d other maps all break it for some x, y" % n_other, ok_other)

    # ----------------------------------------------------------------------
    # 4. Lemma 3
    # ----------------------------------------------------------------------
    print()
    print("4. Lemma 3: a network and a monotone map")
    ok = True
    cases = 0
    for n in tables:
        inputs, found = tables[n]
        maps = monotone_maps(4, 4)
        for table in found:
            output = dict(zip(inputs, table))
            for g in maps:
                for a in inputs:
                    cases += 1
                    if output[tuple(g[x] for x in a)] != tuple(g[x] for x in output[a]):
                        ok = False
    check("every network on n <= 4 wires, every monotone map 0..3 -> 0..3, every input (%d cases)"
          % cases, ok)
    ok = True
    cases = 0
    for n in range(2, 11):
        for _ in range(40):
            network = random_network(n, rng.randint(1, 3 * n), rng)
            for name, convert in ORDERED_TYPES:
                g = sorted(rng.randint(0, 12) for _ in range(n + 1))   # monotone 0..n -> 0..12
                a = tuple(rng.randint(0, n) for _ in range(n))
                cases += 1
                left = run(network, tuple(convert(g[x]) for x in a))
                right = tuple(convert(g[x]) for x in run(network, a))
                if left != right:
                    ok = False
    check("random networks on 2 to 10 wires, random monotone maps into integers, fractions, words, pairs "
          "(%d cases)" % cases, ok)

    # ----------------------------------------------------------------------
    # 5. Lemma 4
    # ----------------------------------------------------------------------
    print()
    print("5. Lemma 4: a threshold map is monotone")
    ok = True
    cases = 0
    for name, convert in ORDERED_TYPES:
        chain = [convert(v) for v in range(13)]
        if any(not (chain[k] <= chain[k + 1] and chain[k] != chain[k + 1]) for k in range(12)):
            ok = False
        for t in chain:
            ft = threshold(t)
            for x in chain:
                for y in chain:
                    if x <= y:
                        cases += 1
                        if not ft(x) <= ft(y):
                            ok = False
    check("chains of 13 integers, fractions, words, pairs: f_t(x) <= f_t(y) whenever x <= y (%d cases)"
          % cases, ok)

    # ----------------------------------------------------------------------
    # 6 and 7. Theorem, Corollary and Proposition, n <= 4
    # ----------------------------------------------------------------------
    print()
    print("6. Theorem and Corollary, every network on n <= 4 wires")
    ok_theorem = ok_corollary = ok_step = True
    sorting_count = {}
    step_cases = 0
    for n in tables:
        inputs, found = tables[n]
        index = {a: k for k, a in enumerate(inputs)}
        zo_idx = [index[a] for a in zero_one_inputs(n)]
        arr_idx = [index[tuple(v - 1 for v in a)] for a in arrangements(n)]
        sorting_count[n] = 0
        for table in found:
            s_zo = all(is_sorted(table[k]) for k in zo_idx)
            s_all = all(is_sorted(b) for b in table)
            s_arr = all(is_sorted(table[k]) for k in arr_idx)
            if s_zo != s_all:
                ok_theorem = False
            if s_arr != s_zo:
                ok_corollary = False
            if s_all:
                sorting_count[n] += 1
            for a, b in zip(inputs, table):
                for k in descents(b):
                    step_cases += 1
                    ft = threshold(b[k + 1])
                    image = table[index[tuple(ft(x) for x in a)]]
                    if not (image[k] == 1 and image[k + 1] == 0
                            and image == tuple(ft(x) for x in b)):
                        ok_step = False
    check("sorts all inputs of zeros and ones  <=>  sorts all 4^n inputs with values in 0..3", ok_theorem)
    check("sorts all n! arrangements  <=>  sorts all inputs of zeros and ones", ok_corollary)
    print("     behaviours that sort: " + ", ".join(
        "%d of %d for n = %d" % (sorting_count[n], len(tables[n][1]), n) for n in (1, 2, 3, 4)))
    check("for each n <= 4 exactly one behaviour sorts", all(c == 1 for c in sorting_count.values()))
    print()
    print("7. The Proposition, every network on n <= 4 wires")
    check("output b with b[k] > b[k+1]: the threshold at b[k+1] gives zeros and ones that come out "
          "with 1 on wire k and 0 on wire k+1 (%d cases)" % step_cases, ok_step)

    # ----------------------------------------------------------------------
    # 8. n = 5
    # ----------------------------------------------------------------------
    print()
    print("8. Five wires")
    n = 5
    zo5 = zero_one_inputs(n)
    arr5 = arrangements(n)
    all5 = list(itertools.product(range(n), repeat=n))
    found5 = all_tables(n, zo5)
    ok_fail = ok_sort = True
    n_sorting = 0
    for table, network in found5.items():
        if all(is_sorted(b) for b in table):
            n_sorting += 1
            if not (sorts_all(network, arr5) and sorts_all(network, all5)):
                ok_sort = False
        else:
            # the arrangement of the proof of the Corollary, for the first input that fails
            a = next(a for a, b in zip(zo5, table) if not is_sorted(b))
            zeros = [w for w in range(n) if a[w] == 0]
            ones = [w for w in range(n) if a[w] == 1]
            p = [0] * n
            for rank, w in enumerate(zeros + ones):
                p[w] = rank + 1
            if is_sorted(run(network, p)):
                ok_fail = False
    print("     %d behaviours on the 32 inputs of zeros and ones, %d of them sorting"
          % (len(found5), n_sorting))
    check("each of the %d that do not sort fails on the arrangement built in the Corollary"
          % (len(found5) - n_sorting), ok_fail)
    check("the sorting one sorts the 120 arrangements and the %d inputs with values in 0..4" % len(all5),
          ok_sort and n_sorting == 1)

    # ----------------------------------------------------------------------
    # 9. Sorting networks on 5 to 10 wires
    # ----------------------------------------------------------------------
    print()
    print("9. Sorting networks on 5 to 10 wires, and the same with one comparator removed")
    ok_sorting = ok_types = ok_pruned = ok_pruned_step = True
    n_networks = n_on_arrangements = n_pruned = n_pruned_bad = n_type_runs = n_step = 0
    for n in range(5, 11):
        zo = zero_one_inputs(n)
        networks = [bubble_network(n), transposition_network(n)]
        networks += [random_sorting_network(n, rng) for _ in range(6 if n <= 8 else 2)]
        arr = arrangements(n) if n <= 8 else None
        for position, network in enumerate(networks):
            if not sorts_all(network, zo):
                ok_sorting = False        # the network was meant to be a sorting network
                continue
            n_networks += 1
            # (a) => (b): arrangements and inputs with repeated values
            if arr is not None and (n <= 7 or position < 3):
                n_on_arrangements += 1
                if not sorts_all(network, arr):
                    ok_sorting = False
            for _ in range(150):
                a = tuple(rng.randint(0, rng.randint(1, 12)) for _ in range(n))
                for name, convert in ORDERED_TYPES:
                    n_type_runs += 1
                    values = tuple(convert(v) for v in a)
                    result = run(network, values)
                    if not (is_sorted(result) and same_values(values, result)):
                        ok_types = False
            # one comparator removed
            for drop in range(len(network)):
                pruned = network[:drop] + network[drop + 1:]
                n_pruned += 1
                bad = next((a for a in zo if not is_sorted(run(pruned, a))), None)
                if bad is None:
                    samples = arr if (arr is not None and n <= 6) else \
                        [tuple(rng.sample(range(1, n + 1), n)) for _ in range(200)]
                    if not sorts_all(pruned, samples):
                        ok_pruned = False
                    continue
                n_pruned_bad += 1
                zeros = [w for w in range(n) if bad[w] == 0]
                ones = [w for w in range(n) if bad[w] == 1]
                p = [0] * n
                for rank, w in enumerate(zeros + ones):
                    p[w] = rank + 1
                b = run(pruned, p)
                if is_sorted(b):
                    ok_pruned = False     # the Corollary would be false
                for k in descents(b):
                    n_step += 1
                    ft = threshold(b[k + 1])
                    image = run(pruned, tuple(ft(x) for x in p))
                    if not (image[k] == 1 and image[k + 1] == 0):
                        ok_pruned_step = False
    check("%d sorting networks, accepted on zeros and ones only; %d of them (n <= 8) run on all "
          "arrangements of 1..n, and sort them" % (n_networks, n_on_arrangements), ok_sorting)
    check("they sort random inputs with repeated values: integers, fractions, words, pairs (%d runs)"
          % n_type_runs, ok_types)
    check("%d networks with one comparator removed, %d of them failing on zeros and ones: "
          "these fail on the arrangement of the Corollary, the others sort the arrangements tried"
          % (n_pruned, n_pruned_bad), ok_pruned)
    check("the Proposition on these failures (%d cases)" % n_step, ok_pruned_step)

    # ----------------------------------------------------------------------
    # 10. The count of the source
    # ----------------------------------------------------------------------
    print()
    print("10. Numbers of tests")
    print("     n      2^n       n!")
    for n in range(1, 9):
        print("     %d   %6d   %6d" % (n, 2 ** n, math.factorial(n)))
    check("2^n < n! exactly when n >= 4, for 1 <= n <= 30",
          all((2 ** n < math.factorial(n)) == (n >= 4) for n in range(1, 31)))

    # ----------------------------------------------------------------------
    # 11. Negative controls
    # ----------------------------------------------------------------------
    print()
    print("11. Negative controls")

    def run_plus_one(network, values):
        """Gates that swap x (wire i) and y (wire j) only when x = y + 1."""
        values = list(values)
        for i, j in network:
            if values[i] == values[j] + 1:
                values[i], values[j] = values[j], values[i]
        return tuple(values)

    gate_zo = all(is_sorted(run_plus_one(NETWORK_5, a)) for a in zo4)
    gate_all = all(is_sorted(run_plus_one(NETWORK_5, a)) for a in all4)
    gate_out = run_plus_one(NETWORK_5, EXAMPLE_INPUT)
    print("     gates that swap only when x = y + 1: %s comes out as %s"
          % (show(EXAMPLE_INPUT), show(gate_out)))
    check("control: with gates that swap only when x = y + 1, the 16 inputs of zeros and ones are sorted "
          "and (3, 1, 4, 2) is not: the test of check 6 fails, as it must",
          gate_zo and not gate_all and not is_sorted(gate_out)
          and all(run_plus_one(NETWORK_5, a) == run(NETWORK_5, a) for a in zo4))

    parity = lambda x: x % 2
    left = run(NETWORK_5, tuple(parity(x) for x in EXAMPLE_INPUT))
    right = tuple(parity(x) for x in run(NETWORK_5, EXAMPLE_INPUT))
    check("control: the parity of x is not monotone, and Lemma 3 fails for it: %s is not %s"
          % (show(left), show(right)), left != right)

    wrong = threshold(out[1])                       # threshold at b[k], not at b[k+1]
    wrong_bits = tuple(wrong(x) for x in EXAMPLE_INPUT)
    check("control: threshold x > %d (at b[k], not b[k+1]) gives %s, which the shortened network sorts"
          % (out[1], show(wrong_bits)), is_sorted(run(NETWORK_4, wrong_bits)))

    not_two_ones = [a for a in zo4 if sum(a) != 2]
    check("control: the shortened network sorts the %d inputs of zeros and ones without exactly two ones, "
          "and it is not a sorting network" % len(not_two_ones),
          len(not_two_ones) == 10 and sorts_all(NETWORK_4, not_two_ones)
          and not sorts_all(NETWORK_4, zo4))

    print()
    if failures:
        print("%d check(s) FAILED" % len(failures))
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
