#!/usr/bin/env python3
"""Numerical verification for Penney's game with patterns of length 3.

Statement of proof.md. Two players choose two different words of three letters
H (heads) and T (tails), A first and then B. A fair coin is tossed until one of
the two words appears as three consecutive tosses; the player whose word
appears first wins.
  Theorem 1: if A chooses s1 s2 s3 and B answers (not s2) s1 s2, then B wins
  with probability 7/8, 3/4, 2/3, 2/3, 2/3, 2/3, 3/4, 7/8 when A's word is
  HHH, HHT, HTH, HTT, THH, THT, TTH, TTT (odds 7, 3, 2, 2, 2, 2, 3, 7 to 1).
  Theorem 2: for each word of A, this answer is the only one, among the seven
  possible answers, that gives B the largest probability of winning.

Conventions, as in proof.md. A word x1...xn stands for the first n tosses; the
2^n words of length n are equally likely. A pattern occurs at position i if
the letters i, i+1, i+2 spell it. A word is won by the pattern whose
occurrence comes first; it is undecided if neither pattern occurs in it.
a_n, b_n, u_n are the proportions of words of length n won by A, won by B and
undecided. The probability that A wins is the limit of a_n.

How the numbers are obtained, by three routes that do not use the proof:

  (i)   Brute force: every word of length 16 is searched for the two patterns,
        letter by letter, which gives a_n, b_n, u_n for n <= 16 from the
        definition alone.
  (ii)  Forward computation: the exact distribution of the game after n tosses
        (fractions), for n up to 240, keeping for the undecided words only
        their last two letters. It is compared with (i) for n <= 16. Since
        a_n <= P(A wins) <= 1 - b_n, it encloses each winning probability in
        an interval of width u_240 < 10^-9.
  (iii) Exact limit: the probability of reaching A before B from each state
        (the last two letters), by solving h(s) = h(sH)/2 + h(sT)/2 with
        fractions. It must fall in every interval of (ii).

What it checks:

  1. The game is well defined and ends (Fact E, Lemma 1): a word won by a
     pattern stays won by it when a letter is added; a_n + b_n + u_n = 1, a_n
     and b_n never decrease, u_n <= (3/4)^floor(n/3), for the 56 ordered
     pairs; routes (i) and (ii) agree for n <= 16; the exact limits of (iii)
     lie in the intervals of (ii) and P(A wins) + P(B wins) = 1.
  2. Theorem 1, the table of the source: in each of the 8 rows the answer is
     (not s2) s1 s2, B's probability is exactly r/(r+1) for the odds "r to 1"
     of the source, and it is above 1/2. A simulation with a seeded random
     generator (40000 games per row) agrees within 4 standard errors.
  3. Lemma 2 (exchanging H and T): a_n(A, B) = a_n(A', B') for n <= 16, where
     X' is X with H and T exchanged; the rule commutes with the exchange.
  4. The four cases of the proof of Theorem 1, on every word of length <= 16:
     - HHH against THH: a word is won by HHH exactly when it starts with HHH;
     - HHT against THH: no word starting with HH is won by THH, no other
       word is won by HHT;
     - HTH against HHT and HTT against HHT: the claims made on words starting
       with T, HH, HTH, HTT, and the recurrences
       a_n = a_(n-1)/2 + 1/8 + a_(n-3)/8  and
       h_n = 1/8 + h_(n-2)/4,  a_n = a_(n-1)/2 + h_n   (n <= 240), where h_n
       is the proportion of words that start with H and are won by HTT.
  5. Lemma 3 (shift), on every word of length <= 12 and every pair: if no
     occurrence starts in the first r letters, the word and the word without
     its first r letters have the same winner.
  6. Lemma 4 (the counting identity behind Conway's rule) and the Proposition,
     for the 56 ordered pairs (A, B), with Y the first word of the pair; as
     (B, A) is also one of the 56 pairs, both choices of Y are covered:
     - Fact F by brute force for m <= 12: the proportion f_m(X) of words whose
       first occurrence is X at the last three letters is a_m - a_(m-1);
     - by brute force for n <= 9: the words of length n+3 whose first n
       letters are undecided and whose last three letters are Y, sorted by the
       place and the owner of their first occurrence, are as many as the lemma
       says;
     - with exact fractions for n <= 230:
       u_n = sum over j = 1, 2, 3 of 2^j (e_j(A,Y) f_(n+j)(A) + e_j(B,Y) f_(n+j)(B)),
       and the same summed over n = 0..M;
     - the conclusion a (c(A,A) - c(A,B)) = b (c(B,B) - c(B,A)) with the exact
       limits, and c(A,A) - c(A,B) >= 1 for every pair. In the messages below
       AA, AB, BB, BA stand for c(A,A), c(A,B), c(B,B), c(B,A).
  7. Theorem 2 and the tables of proof.md. The three tables are read from
     proof.md itself (the file next to this folder), not from a copy: the
     table quoted from the source and the table of Theorem 1 are the table
     checked in 2; the leading numbers and the 28 probabilities of the table
     "All the games" are those computed here, and its rows in bold are the
     rows of the rule. For each word of A the largest of the seven
     probabilities is reached once, at the answer of the rule. The full
     8 x 8 table is printed.
  8. The numbers of the remarks: the cycle THH > HHT > HTT > TTH > THH, the
     pair HTT against THT (equal chances), the best of the six other answers,
     and the mean number of tosses.
  9. Negative controls, so that the checks above can fail:
     - with words of length 2, the first player has a choice (HT) against
       which no answer wins with probability above 1/2;
     - the rule without the reversal, s2 s1 s2, never gives B an advantage;
     - a table with one wrong odds (3 to 1 in the row HTH) is rejected by the
       test of check 2;
     - with a coin that shows heads 2 times out of 3, THH against HHH wins
       with probability 19/27, not 7/8;
     - Lemma 4 without its overlap terms (j = 3 alone) is false.

This is a check, not a proof: the proof is in proof.md.

Run:  python3 problems/penney-game/scripts/verify.py
It reads problems/penney-game/proof.md (check 7) and nothing else.
Python standard library only. Takes a few seconds. Exit code 0 on success,
1 if any check fails.
"""

import itertools
import os
import random
import re
import sys
from fractions import Fraction

SEED = 20261214
HALF = Fraction(1, 2)

N_BRUTE = 16      # route (i): all words of this length
N_EXACT = 240     # route (ii): exact distribution up to this number of tosses

# The table of the source: A's word, B's word, odds "r to 1" in favour of B.
SOURCE_TABLE = [
    ("HHH", "THH", 7),
    ("HHT", "THH", 3),
    ("HTH", "HHT", 2),
    ("HTT", "HHT", 2),
    ("THH", "TTH", 2),
    ("THT", "TTH", 2),
    ("TTH", "HTT", 3),
    ("TTT", "HTT", 7),
]

PROOF_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "proof.md")


def tables_of_proof():
    """The three tables of proof.md, read from the file itself, so that the
    checks below are made on the text of the proof and not on a copy of it:
      - quoted: rows (A, B, r) of the table quoted from the source;
      - theorem: rows (A, B, probability, r) of the table of Theorem 1;
      - games: rows (A, B, c(A,A), c(A,B), c(B,B), c(B,A), probability, bold)
        of the table of the section "All the games"."""
    word = r"\*{0,2}([HT]{3})\*{0,2}"
    quoted, theorem, games = [], [], []
    try:
        with open(PROOF_FILE, encoding="utf-8") as handle:
            lines = handle.read().splitlines()
    except OSError:
        return quoted, theorem, games
    for line in lines:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 3:
            continue
        m = [re.fullmatch(word, c) for c in cells[:2]]
        if not (m[0] and m[1]):
            continue
        a, b = m[0].group(1), m[1].group(1)
        rest = cells[2:]
        odds = re.fullmatch(r"(\d+) to 1", rest[-1])
        try:
            if len(rest) == 1 and odds:
                quoted.append((a, b, int(odds.group(1))))
            elif len(rest) == 2 and odds:
                theorem.append((a, b, Fraction(rest[0]), int(odds.group(1))))
            elif len(rest) == 5:
                bold = [c.startswith("**") and c.endswith("**") for c in (cells[0], cells[1], cells[6])]
                games.append((a, b) + tuple(int(c) for c in rest[:4])
                             + (Fraction(rest[4].strip("*")), all(bold) if all(bold) or not any(bold) else None))
        except (ValueError, ZeroDivisionError):
            continue          # a cell that is not a number: the row is not counted, and check 7 fails
    return quoted, theorem, games


SWAP = str.maketrans("HT", "TH")


# --------------------------------------------------------------------------
# Words and the game, from the definitions of proof.md
# --------------------------------------------------------------------------

def words(n):
    return ["".join(letters) for letters in itertools.product("HT", repeat=n)]


def exchange(word):
    """H and T exchanged."""
    return word.translate(SWAP)


def rule(a):
    """The answer of the source: the opposite of the middle choice, then the
    first two choices."""
    return exchange(a[1]) + a[0] + a[1]


def first_occurrence(word, pattern):
    """Smallest position i (from 1) at which the pattern occurs, or None."""
    k = len(pattern)
    for i in range(len(word) - k + 1):
        if word[i:i + k] == pattern:
            return i + 1
    return None


def starts_of_occurrences(word, patterns):
    k = len(patterns[0])
    return [i + 1 for i in range(len(word) - k + 1) if word[i:i + k] in patterns]


def winner(word, a, b):
    """'A', 'B' or None (undecided), by the definition: the first occurrence."""
    ia = first_occurrence(word, a)
    ib = first_occurrence(word, b)
    if ia is None and ib is None:
        return None
    if ib is None or (ia is not None and ia < ib):
        return "A"
    return "B"


def leading(x, y):
    """Conway's leading number: 4, 2, 1 for j = 3, 2, 1 when the last j
    letters of x are the first j letters of y."""
    return sum(2 ** (j - 1) for j in range(1, len(x) + 1) if x[-j:] == y[:j])


def overlap(x, y, j):
    return 1 if x[-j:] == y[:j] else 0


# --------------------------------------------------------------------------
# Route (ii): exact distribution after n tosses
# --------------------------------------------------------------------------

def finite_game(a, b, n_max, p_heads=HALF, first=""):
    """Lists A[n], B[n], U[n], n = 0..n_max: the probabilities that the first
    n tosses are won by a, won by b, undecided. With `first`, only the words
    that start with `first` are counted (so the three no longer add up to 1
    once n >= 1)."""
    k = len(a)
    undecided = {"": Fraction(1)}     # last k-1 letters -> probability
    won_a, won_b = Fraction(0), Fraction(0)
    list_a, list_b, list_u = [won_a], [won_b], [Fraction(1)]
    for n in range(1, n_max + 1):
        new = {}
        for tail, weight in undecided.items():
            for letter, p in (("H", p_heads), ("T", 1 - p_heads)):
                if n <= len(first) and first[n - 1] != letter:
                    continue
                last = tail + letter
                if last == a:
                    won_a += weight * p
                elif last == b:
                    won_b += weight * p
                else:
                    key = last[-(k - 1):]
                    new[key] = new.get(key, Fraction(0)) + weight * p
        undecided = new
        list_a.append(won_a)
        list_b.append(won_b)
        list_u.append(sum(undecided.values(), Fraction(0)))
    return list_a, list_b, list_u


# --------------------------------------------------------------------------
# Route (iii): exact limit, by a linear system
# --------------------------------------------------------------------------

def solve(matrix, rhs):
    """Gauss-Jordan elimination with fractions; the matrix must be invertible."""
    n = len(matrix)
    rows = [list(matrix[i]) + [rhs[i]] for i in range(n)]
    for col in range(n):
        pivot = next(r for r in range(col, n) if rows[r][col] != 0)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        inv = 1 / rows[col][col]
        rows[col] = [v * inv for v in rows[col]]
        for r in range(n):
            if r != col and rows[r][col] != 0:
                factor = rows[r][col]
                rows[r] = [v - factor * w for v, w in zip(rows[r], rows[col])]
    return [rows[i][n] for i in range(n)]


def reach_first(target, other, p_heads=HALF):
    """Exact probability that `target` occurs before `other`. Unknowns: h(s)
    for every word s shorter than the patterns (the letters tossed so far, or
    the last ones); h(s) = p h(s H) + (1 - p) h(s T), with h = 1 on target,
    h = 0 on other."""
    k = len(target)
    states = [w for n in range(k) for w in words(n)]
    index = {s: i for i, s in enumerate(states)}
    matrix = [[Fraction(0)] * len(states) for _ in states]
    rhs = [Fraction(0)] * len(states)
    for s in states:
        i = index[s]
        matrix[i][i] += 1
        for letter, p in (("H", p_heads), ("T", 1 - p_heads)):
            last = s + letter
            if last == target:
                rhs[i] += p
            elif last == other:
                pass
            else:
                if len(last) == k:
                    last = last[1:]
                matrix[i][index[last]] -= p
    return solve(matrix, rhs)[index[""]]


def main():
    failures = []

    def check(name, ok):
        print(("ok   " if ok else "FAIL ") + name)
        if not ok:
            failures.append(name)

    patterns = words(3)
    pairs = [(a, b) for a in patterns for b in patterns if a != b]

    # ----------------------------------------------------------------------
    # Routes (i), (ii), (iii)
    # ----------------------------------------------------------------------
    all_words = words(N_BRUTE)
    first = {p: [first_occurrence(w, p) or 10 ** 6 for w in all_words] for p in patterns}

    brute = {}        # (a, b) -> (list a_n, list b_n, list u_n), n = 0..N_BRUTE
    for a, b in pairs:
        if (b, a) in brute:
            list_b, list_a, list_u = brute[(b, a)]
            brute[(a, b)] = (list_a, list_b, list_u)
            continue
        ends_a = [0] * (N_BRUTE + 1)      # ends_a[n]: words won by a, decided at toss n
        ends_b = [0] * (N_BRUTE + 1)
        for ia, ib in zip(first[a], first[b]):
            if ia < ib:
                ends_a[ia + 2] += 1
            elif ib < ia:
                ends_b[ib + 2] += 1
        list_a, list_b, list_u = [], [], []
        ca = cb = 0
        for n in range(N_BRUTE + 1):
            ca += ends_a[n]
            cb += ends_b[n]
            list_a.append(Fraction(ca, 2 ** N_BRUTE))
            list_b.append(Fraction(cb, 2 ** N_BRUTE))
            list_u.append(1 - list_a[-1] - list_b[-1])
        brute[(a, b)] = (list_a, list_b, list_u)

    exact = {pair: finite_game(pair[0], pair[1], N_EXACT) for pair in pairs}
    limit = {pair: reach_first(pair[0], pair[1]) for pair in pairs}   # P(first word wins)

    def p_a(a, b):
        return limit[(a, b)]

    def p_b(a, b):
        return limit[(b, a)]

    # ----------------------------------------------------------------------
    # 1. The game ends
    # ----------------------------------------------------------------------
    print("1. The game is well defined and ends (Lemma 1)")
    ok_sum = ok_mono = ok_bound = True
    for pair in pairs:
        la, lb, lu = exact[pair]
        for n in range(N_EXACT + 1):
            if la[n] + lb[n] + lu[n] != 1:
                ok_sum = False
            if n and (la[n] < la[n - 1] or lb[n] < lb[n - 1] or lu[n] > lu[n - 1]):
                ok_mono = False
            if lu[n] > Fraction(3, 4) ** (n // 3):
                ok_bound = False
    check("a_n + b_n + u_n = 1 for the 56 ordered pairs, n <= %d" % N_EXACT, ok_sum)
    check("a_n and b_n never decrease, u_n never increases", ok_mono)
    check("u_n <= (3/4)^floor(n/3)", ok_bound)
    check("brute force on the %d words of length %d agrees with the exact distribution, n <= %d"
          % (len(all_words), N_BRUTE, N_BRUTE),
          all(brute[pair][i][n] == exact[pair][i][n]
              for pair in pairs for i in range(3) for n in range(N_BRUTE + 1)))
    # a direct count on short words, straight from winner()
    ok = True
    for n in range(0, 11):
        ws = words(n)
        for a, b in pairs:
            results = [winner(w, a, b) for w in ws]
            if (Fraction(results.count("A"), 2 ** n) != exact[(a, b)][0][n]
                    or Fraction(results.count("B"), 2 ** n) != exact[(a, b)][1][n]):
                ok = False
    check("the same from the function winner() on every word of length <= 10", ok)
    ok = True
    for n in range(0, 10):
        for w in words(n):
            for a, b in pairs:
                res = winner(w, a, b)
                if res is not None and not (winner(w + "H", a, b) == res == winner(w + "T", a, b)):
                    ok = False
    check("Fact E: a word of length <= 9 won by a pattern stays won by it when H or T is added", ok)
    worst = max(exact[pair][2][N_EXACT] for pair in pairs)
    print("     largest u_%d over the 56 pairs: about %.3e" % (N_EXACT, float(worst)))
    check("the exact limit lies between a_n and 1 - b_n for every n <= %d (width u_%d < 10^-9)"
          % (N_EXACT, N_EXACT),
          worst < Fraction(1, 10 ** 9)
          and all(exact[pair][0][n] <= limit[pair] <= 1 - exact[pair][1][n]
                  for pair in pairs for n in range(N_EXACT + 1)))
    check("P(A wins) + P(B wins) = 1 for the 56 pairs (the two limits are computed separately)",
          all(p_a(a, b) + p_b(a, b) == 1 for a, b in pairs))

    # ----------------------------------------------------------------------
    # 2. Theorem 1
    # ----------------------------------------------------------------------
    print()
    print("2. Theorem 1: the table of the source")

    def table_holds(table):
        """The test of Theorem 1 on a table of rows (A, B, r)."""
        if sorted(row[0] for row in table) != sorted(patterns):
            return False
        for a, b, r in table:
            if b != rule(a) or b == a:
                return False
            if p_b(a, b) != Fraction(r, r + 1) or not p_b(a, b) > HALF:
                return False
            if p_b(a, b) != r * p_a(a, b):
                return False
        return True

    print("     A's word   B's word   P(B wins)   odds for B")
    for a, b, r in SOURCE_TABLE:
        print("     %s        %s        %-9s   %s to 1" % (a, b, p_b(a, b), p_b(a, b) / p_a(a, b)))
    check("the 8 rows: B's word is (not s2) s1 s2, P(B wins) = r/(r+1) > 1/2 for the odds r to 1",
          table_holds(SOURCE_TABLE))

    rng = random.Random(SEED)
    games = 40000
    ok = True
    line = []
    for a, b, r in SOURCE_TABLE:
        wins = 0
        for _ in range(games):
            last = ""
            while True:
                last = (last + ("H" if rng.random() < 0.5 else "T"))[-3:]
                if last == b:
                    wins += 1
                    break
                if last == a:
                    break
        p = r / (r + 1.0)
        sigma = (p * (1 - p) / games) ** 0.5
        line.append("%.4f" % (wins / games))
        if abs(wins / games - p) > 4 * sigma:
            ok = False
    print("     simulated frequencies of a win of B: " + " ".join(line))
    check("simulation, %d games per row: within 4 standard errors of r/(r+1)" % games, ok)

    # ----------------------------------------------------------------------
    # 3. Lemma 2
    # ----------------------------------------------------------------------
    print()
    print("3. Lemma 2: exchanging H and T")
    check("a_n(A, B) = a_n(A', B') for the 56 pairs, n <= %d (brute force)" % N_BRUTE,
          all(brute[(a, b)][0] == brute[(exchange(a), exchange(b))][0] for a, b in pairs))
    ok = True
    for n in range(3, 11):
        for w in words(n):
            for a, b in pairs:
                if winner(w, a, b) != winner(exchange(w), exchange(a), exchange(b)):
                    ok = False
    check("word by word: x and x' have the same winner, lengths 3 to 10", ok)
    check("the rule commutes with the exchange, and the 8 rows are 4 pairs of exchanged rows",
          all(rule(exchange(a)) == exchange(rule(a)) for a in patterns)
          and all((exchange(a), exchange(b), r) in SOURCE_TABLE for a, b, r in SOURCE_TABLE))

    # ----------------------------------------------------------------------
    # 4. The four cases of the proof of Theorem 1
    # ----------------------------------------------------------------------
    print()
    print("4. The four cases of the proof of Theorem 1 (every word of length <= %d)" % N_BRUTE)
    short_words = [w for n in range(0, N_BRUTE + 1) for w in words(n)]

    ok = all((winner(w, "HHH", "THH") == "A") == w.startswith("HHH") for w in short_words)
    check("HHH against THH: a word is won by HHH exactly when it starts with HHH", ok)
    check("so a_n = 1/8 for 3 <= n <= %d" % N_EXACT,
          all(exact[("HHH", "THH")][0][n] == Fraction(1, 8) for n in range(3, N_EXACT + 1)))

    ok1 = all(winner(w, "HHT", "THH") != "B" for w in short_words if w.startswith("HH"))
    ok2 = all(winner(w, "HHT", "THH") != "A" for w in short_words
              if len(w) >= 2 and not w.startswith("HH"))
    check("HHT against THH: no word starting with HH is won by THH", ok1)
    check("HHT against THH: no word of length >= 2 that does not start with HH is won by HHT", ok2)
    la, lb, lu = exact[("HHT", "THH")]
    check("so a_n <= 1/4 and b_n <= 3/4 (n <= %d)" % N_EXACT,
          all(la[n] <= Fraction(1, 4) and lb[n] <= Fraction(3, 4) for n in range(N_EXACT + 1)))

    for a, b, third in (("HTH", "HHT", "HTT"), ("HTT", "HHT", "HTH")):
        ok_t = ok_hh = ok_won = ok_shift = True
        for w in short_words:
            res = winner(w, a, b)
            if w.startswith("T") and (res == "A") != (winner(w[1:], a, b) == "A"):
                ok_t = False
            if w.startswith("HH") and res == "A":
                ok_hh = False
            if w.startswith(a) and res != "A":
                ok_won = False
            if w.startswith(third):
                rest = w[3:] if third == "HTT" else w[2:]
                if (res == "A") != (winner(rest, a, b) == "A"):
                    ok_shift = False
        check("%s against %s: T y is won by %s exactly when y is" % (a, b, a), ok_t)
        check("%s against %s: no word starting with HH is won by %s" % (a, b, a), ok_hh)
        check("%s against %s: every word starting with %s is won by %s" % (a, b, a, a), ok_won)
        if third == "HTT":
            check("%s against %s: HTT y is won by %s exactly when y is" % (a, b, a), ok_shift)
        else:
            check("%s against %s: HT z, with z starting with H, is won by %s exactly when z is"
                  % (a, b, a), ok_shift)

    la = exact[("HTH", "HHT")][0]
    check("HTH against HHT: a_n = a_(n-1)/2 + 1/8 + a_(n-3)/8 for 3 <= n <= %d" % N_EXACT,
          all(la[n] == la[n - 1] / 2 + Fraction(1, 8) + la[n - 3] / 8 for n in range(3, N_EXACT + 1)))
    la = exact[("HTT", "HHT")][0]
    lh = finite_game("HTT", "HHT", N_EXACT, first="H")[0]      # h_n of proof.md
    lh_brute = [Fraction(sum(1 for w in words(n) if w.startswith("H") and winner(w, "HTT", "HHT") == "A"),
                         2 ** n) for n in range(0, 13)]
    check("HTT against HHT: h_n (words starting with H and won by HTT), brute force = exact, n <= 12",
          lh_brute == lh[:13])
    check("HTT against HHT: h_n = 1/8 + h_(n-2)/4 for 3 <= n <= %d" % N_EXACT,
          all(lh[n] == Fraction(1, 8) + lh[n - 2] / 4 for n in range(3, N_EXACT + 1)))
    check("HTT against HHT: a_n = a_(n-1)/2 + h_n for 1 <= n <= %d" % N_EXACT,
          all(la[n] == la[n - 1] / 2 + lh[n] for n in range(1, N_EXACT + 1)))
    check("limits: a = 1/8, 1/4, 1/3, 1/3 for HHH, HHT, HTH, HTT against the answer of the rule; "
          "h_n is within 10^-9 of 1/6 at n = %d" % N_EXACT,
          [p_a(a, rule(a)) for a in ("HHH", "HHT", "HTH", "HTT")]
          == [Fraction(1, 8), Fraction(1, 4), Fraction(1, 3), Fraction(1, 3)]
          and abs(lh[N_EXACT] - Fraction(1, 6)) < Fraction(1, 10 ** 9))

    # ----------------------------------------------------------------------
    # 5. Lemma 3 (shift)
    # ----------------------------------------------------------------------
    print()
    print("5. Lemma 3: removing letters in which no occurrence starts")
    ok = True
    cases = 0
    for n in range(0, 13):
        for w in words(n):
            for a, b in pairs:
                if a > b:
                    continue
                starts = starts_of_occurrences(w, (a, b))
                top = (starts[0] - 1) if starts else n
                for r in range(1, top + 1):
                    cases += 1
                    if winner(w, a, b) != winner(w[r:], a, b):
                        ok = False
    check("every word of length <= 12, every pair, every r below the first occurrence (%d cases)"
          % cases, ok)

    # ----------------------------------------------------------------------
    # 6. Lemma 4 (Conway's rule for length 3)
    # ----------------------------------------------------------------------
    print()
    print("6. Lemma 4: the counting identity, and Conway's rule")
    ok = True
    cases = 0
    by_length = {n: words(n) for n in range(0, 13)}

    def decided_exactly_at_end(w, a, b):
        """The owner of the first occurrence if it ends at the last letter."""
        starts = starts_of_occurrences(w, (a, b))
        if starts and starts[0] == len(w) - 2:
            return "A" if w.endswith(a) else "B"
        return None

    exact_end = {}
    for a, b in pairs:
        for n in range(0, 13):
            results = [decided_exactly_at_end(w, a, b) for w in by_length[n]]
            exact_end[(a, b, n)] = (results.count("A"), results.count("B"))
    check("Fact F, brute force, m <= 12: f_m(A) = a_m - a_(m-1) and f_m(B) = b_m - b_(m-1)",
          all(Fraction(exact_end[(a, b, m)][col], 2 ** m)
              == exact[(a, b)][col][m] - exact[(a, b)][col][m - 1]
              for a, b in pairs for m in range(1, 13) for col in (0, 1)))
    for a, b in pairs:
        for n in range(0, 10):
            # words of length n+3: first n letters undecided, last three letters = a
            counts = {}
            total = 0
            for w in by_length[n]:
                if winner(w, a, b) is not None:
                    continue
                x = w + a
                total += 1
                start = starts_of_occurrences(x, (a, b))[0]
                j = start + 2 - n                    # the first occurrence ends at n + j
                owner = "A" if x[start - 1:start + 2] == a else "B"
                counts[(j, owner)] = counts.get((j, owner), 0) + 1
            if total != exact[(a, b)][2][n] * 2 ** n:
                ok = False
            for j in (1, 2, 3):
                for owner, x_word, col in (("A", a, 0), ("B", b, 1)):
                    cases += 1
                    expected = overlap(x_word, a, j) * exact_end[(a, b, n + j)][col]
                    if counts.get((j, owner), 0) != expected:
                        ok = False
    check("brute force, n <= 9: the words (undecided, then A) split as the lemma says (%d counts)"
          % cases, ok)

    ok_id = ok_sum = True
    for a, b in pairs:
        la, lb, lu = exact[(a, b)]
        fa = [Fraction(0)] + [la[m] - la[m - 1] for m in range(1, N_EXACT + 1)]
        fb = [Fraction(0)] + [lb[m] - lb[m - 1] for m in range(1, N_EXACT + 1)]
        partial = Fraction(0)
        for n in range(0, N_EXACT - 9):
            rhs = sum(2 ** j * (overlap(a, a, j) * fa[n + j] + overlap(b, a, j) * fb[n + j])
                      for j in (1, 2, 3))
            if lu[n] != rhs:
                ok_id = False
            partial += lu[n]
            total = sum(2 ** j * (overlap(a, a, j) * la[n + j] + overlap(b, a, j) * lb[n + j])
                        for j in (1, 2, 3))
            if partial != total:
                ok_sum = False
    check("exact, n <= %d: u_n = sum_j 2^j (e_j(A,A) f_(n+j)(A) + e_j(B,A) f_(n+j)(B))" % (N_EXACT - 10),
          ok_id)
    check("exact: u_0 + ... + u_M = sum_j 2^j (e_j(A,A) a_(M+j) + e_j(B,A) b_(M+j)), M <= %d"
          % (N_EXACT - 10), ok_sum)
    check("a (AA - AB) = b (BB - BA) for the 56 pairs, with the exact limits",
          all(p_a(a, b) * (leading(a, a) - leading(a, b)) == p_b(a, b) * (leading(b, b) - leading(b, a))
              for a, b in pairs))
    check("AA >= 4 and AB <= 3, so AA - AB >= 1, for the 56 pairs",
          all(leading(a, a) >= 4 and leading(a, b) <= 3 for a, b in pairs))

    def conway(a, b):
        """P(B wins) by Conway's rule."""
        up = leading(a, a) - leading(a, b)
        down = leading(b, b) - leading(b, a)
        return Fraction(up, up + down)

    check("Conway's rule gives the exact limit for the 56 pairs",
          all(conway(a, b) == p_b(a, b) for a, b in pairs))

    # ----------------------------------------------------------------------
    # 7. Theorem 2 and the table of proof.md
    # ----------------------------------------------------------------------
    print()
    print("7. Theorem 2: the best answer, and the table of proof.md")
    print("     P(B wins); rows: A's word, columns: B's word")
    print("            " + "  ".join("%-5s" % b for b in patterns))
    for a in patterns:
        cells = ["  -  " if a == b else "%-5s" % p_b(a, b) for b in patterns]
        print("     %s    " % a + "  ".join(cells))
    quoted, theorem, games = tables_of_proof()
    print("     the table of proof.md (read from the file): A, B, c(A,A), c(A,B), c(B,B), c(B,A), P(B wins)")
    for a, b, aa, ab, bb, ba, p, bold in games:
        print("     %s  %s  %d  %d  %d  %d   %s%s" % (a, b, aa, ab, bb, ba, p, "   (rule)" if bold else ""))
    check("proof.md was read: 8 rows quoted from the source, 8 rows in Theorem 1, 28 rows in 'All the games'",
          (len(quoted), len(theorem), len(games)) == (8, 8, 28))
    check("the table quoted from the source in proof.md is the table checked in 2",
          quoted == SOURCE_TABLE)
    check("the table of Theorem 1 in proof.md: same rows, probabilities r/(r+1), equal to the exact limits",
          [(a, b, r) for a, b, p, r in theorem] == SOURCE_TABLE
          and all(p == Fraction(r, r + 1) == p_b(a, b) for a, b, p, r in theorem))
    check("the table of the games in proof.md has the 28 games with A in HHH, HHT, HTH, HTT, each once",
          sorted((r[0], r[1]) for r in games)
          == sorted((a, b) for a, b in pairs if a in ("HHH", "HHT", "HTH", "HTT")))
    check("its leading numbers c(A,A), c(A,B), c(B,B), c(B,A) are the computed ones",
          len(games) == 28
          and all((leading(a, a), leading(a, b), leading(b, b), leading(b, a)) == (aa, ab, bb, ba)
                  for a, b, aa, ab, bb, ba, p, bold in games))
    check("its probabilities are (AA - AB)/((AA - AB) + (BB - BA)) and are the exact limits",
          len(games) == 28
          and all(p == Fraction(aa - ab, aa - ab + bb - ba) == p_b(a, b)
                  for a, b, aa, ab, bb, ba, p, bold in games))
    check("its rows in bold are exactly the four rows of the rule",
          len(games) == 28 and all(bold == (b == rule(a)) for a, b, aa, ab, bb, ba, p, bold in games))

    def best_answers(a, candidates):
        top = max(p_b(a, b) for b in candidates if b != a)
        return [b for b in candidates if b != a and p_b(a, b) == top]

    check("for each of the 8 words of A, the largest P(B wins) is reached once, at the answer of the rule",
          all(best_answers(a, patterns) == [rule(a)] for a in patterns))
    check("the same read in the intervals [b_n, 1 - a_n] at n = %d: the interval of the rule's answer "
          "lies above the six others" % N_EXACT,
          all(exact[(a, rule(a))][1][N_EXACT] > 1 - exact[(a, b)][0][N_EXACT]
              for a, b in pairs if b != rule(a)))

    # ----------------------------------------------------------------------
    # 8. The numbers of the remarks
    # ----------------------------------------------------------------------
    print()
    print("8. Remarks")
    cycle = ["THH", "HHT", "HTT", "TTH"]
    check("the cycle: THH beats HHT (3/4), HHT beats HTT (2/3), HTT beats TTH (3/4), TTH beats THH (2/3)",
          [p_b(cycle[(i + 1) % 4], cycle[i]) for i in range(4)]
          == [Fraction(3, 4), Fraction(2, 3), Fraction(3, 4), Fraction(2, 3)]
          and all(rule(cycle[(i + 1) % 4]) == cycle[i] for i in range(4)))
    check("HTT against THT (the example of the source's tree): 1/2",
          p_b("HTT", "THT") == HALF)
    second = {a: max(p_b(a, b) for b in patterns if b not in (a, rule(a))) for a in patterns[:4]}
    check("the best of the six other answers: 7/10 against HHH, 1/2 against HHT, 5/8 against HTH, "
          "1/2 against HTT",
          [second[a] for a in patterns[:4]]
          == [Fraction(7, 10), Fraction(1, 2), Fraction(5, 8), Fraction(1, 2)])
    mean = {}
    for a, b, r in SOURCE_TABLE:
        mean[(a, b)] = 2 * (p_a(a, b) * leading(a, a) + p_b(a, b) * leading(b, a))
    print("     mean number of tosses, by Lemma 4: " + ", ".join(
        "%s/%s %s" % (a, b, mean[(a, b)]) for a, b, r in SOURCE_TABLE))
    ok = True
    for a, b, r in SOURCE_TABLE:
        partial = sum(exact[(a, b)][2][:N_EXACT - 9], Fraction(0))
        if not (partial <= mean[(a, b)] and mean[(a, b)] - partial < Fraction(1, 10 ** 6)):
            ok = False
        if mean[(a, b)] != 2 * (p_b(a, b) * leading(b, b) + p_a(a, b) * leading(a, b)):
            ok = False
    check("u_0 + u_1 + ... approaches 2 (a AA + b BA) = 2 (b BB + a AB) from below, for the 8 rows", ok)

    # ----------------------------------------------------------------------
    # 9. Negative controls
    # ----------------------------------------------------------------------
    print()
    print("9. Negative controls")
    patterns2 = words(2)
    best2 = {a: max(reach_first(b, a) for b in patterns2 if b != a) for a in patterns2}
    print("     length 2, best P(B wins) against each word of A: " + ", ".join(
        "%s %s" % (a, best2[a]) for a in patterns2))
    check("control: with words of length 2, no answer to HT wins with probability above 1/2 "
          "(the test 'every word of A has a winning answer' fails, as it must)",
          best2["HT"] == HALF and best2["TH"] == HALF
          and not all(best2[a] > HALF for a in patterns2))

    def plain(a):
        return a[1] + a[0] + a[1]             # the rule without the reversal

    values = [(a, plain(a), None if plain(a) == a else p_b(a, plain(a))) for a in patterns]
    print("     answer s2 s1 s2: " + ", ".join(
        "%s/%s %s" % (a, b, "same word" if p is None else p) for a, b, p in values))
    check("control: the answer s2 s1 s2 (middle choice not reversed) never has probability above 1/2",
          all(p is None or p <= HALF for a, b, p in values))

    wrong = [row if row[0] != "HTH" else ("HTH", "HHT", 3) for row in SOURCE_TABLE]
    check("control: a table with 3 to 1 in the row HTH is rejected by the test of check 2",
          not table_holds(wrong))
    wrong = [row if row[0] != "HHT" else ("HHT", "TTH", 3) for row in SOURCE_TABLE]
    check("control: a table with the answer TTH in the row HHT is rejected by the test of check 2",
          not table_holds(wrong))

    biased = reach_first("THH", "HHH", Fraction(2, 3))
    check("control: with heads 2 times out of 3, THH beats HHH with probability %s, not 7/8" % biased,
          biased == Fraction(19, 27) and biased != Fraction(7, 8))

    la, lb, lu = exact[("HHH", "THH")]
    bad = [n for n in range(0, 20) if lu[n] != 8 * (la[n + 3] - la[n + 2])]
    check("control: Lemma 4 without the overlap terms (u_n = 8 f_(n+3)(A)) is false for HHH against THH "
          "(first at n = %s)" % (bad[0] if bad else "-"), bool(bad))

    print()
    if failures:
        print("%d check(s) FAILED" % len(failures))
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
