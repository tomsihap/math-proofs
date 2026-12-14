# penney-game

**English** · [Français](README.fr.md)

**Status:** `proved` (known result: see below)

**Explanation card:** [read it online](https://tomsihap.github.io/math-proofs/problems/penney-game/) (source:
[`index.html`](index.html)), **Level:** 2 (High school). Interactive. To read it offline, see the root
[`README.md`](../../README.md#reading-the-cards).

**Source:** the Wikipedia article [Penney's game](https://en.wikipedia.org/wiki/Penney%27s_game), section "Analysis
of the three-bit game"
([revision of 28 November 2026](https://en.wikipedia.org/w/index.php?title=Penney%27s_game&oldid=1388524399)).

**This result is classical.** The game is due to Walter Penney (*Journal of Recreational Mathematics*, 1969, as the
article cites it). The table of best answers and the rule that gives them are in the Wikipedia article. The formula
for the odds is John Conway's. Y. Nishiyama and S. Humble,
["Winning Odds"](https://plus.maths.org/content/os/issue55/features/nishiyama/index) (*Plus Magazine*, 2010), work
out two of the four cases with the same arguments as here, state Conway's rule without a proof, and report that the
answers of the rule are the ones with the best odds. Nothing here is new and no priority is claimed: `proved`
describes our own complete write-up, for words of three letters.

## Statement

Two players choose two different words of three letters H (heads) and T (tails), the first player first. A fair coin
is tossed until one of the two words appears as three consecutive tosses, and its owner wins. The first player's word
is $s_1 s_2 s_3$.

**Theorem 1.** If the second player answers $\overline{s_2} s_1 s_2$, where $\overline{s_2}$ is the letter that is
not $s_2$, then the second player wins with probability greater than $1/2$, with the odds of the source's table:

| First player | Second player | Probability that the second player wins | Odds in favour of the second player |
|---|---|---|---|
| HHH | THH | 7/8 | 7 to 1 |
| HHT | THH | 3/4 | 3 to 1 |
| HTH | HHT | 2/3 | 2 to 1 |
| HTT | HHT | 2/3 | 2 to 1 |
| THH | TTH | 2/3 | 2 to 1 |
| THT | TTH | 2/3 | 2 to 1 |
| TTH | HTT | 3/4 | 3 to 1 |
| TTT | HTT | 7/8 | 7 to 1 |

**Theorem 2.** For each word of the first player, this answer gives the second player a strictly larger probability
of winning than each of the six other answers.

The statements of the article about longer words are cited, not proved here.

## Result

Both theorems are true. For Theorem 1, the games are sorted by their first tosses: each beginning either names the
winner, or consists of tosses in which no word can start, which can be removed. This gives four of the eight rows,
and exchanging heads and tails gives the four others. For Theorem 2, Conway's rule is proved for words of three
letters by a counting identity, and the 28 games of four words of the first player are listed with it; the exchange
gives the others. [`proof.md`](proof.md) gives the full proof, and [`index.html`](index.html) explains it step by
step, with figures. The card does not prove Conway's rule and leaves it to `proof.md`.

## Verification

Computation (a check, not a proof):

```bash
python3 problems/penney-game/scripts/verify.py
```

Standard library only, a few seconds. It computes the probabilities of all 56 games by three routes that do not use
the proof, checks the two theorems, the lemmas, the four cases, Conway's rule and the tables of `proof.md` (read from
the file), and runs controls that must fail. See the script header for the full list. Verdict on 14 December 2026:
`all checks passed`, exit code 0.

```bash
python3 problems/penney-game/scripts/crosscheck.py
```

An independent check, written without sight of the proof: every string of 18 tosses is scanned, the exact
distribution is computed after 400 tosses, the exact probabilities are solved with fractions, and false variants of
the claim are rejected. Verdict on 14 December 2026: `all checks passed`, exit code 0, a few seconds.

## Prior art

Checked on 14 December 2026. The details are in the last section of [`proof.md`](proof.md).

- The Wikipedia article named above gives the table and the rule without a proof.
- Nishiyama and Humble, "Winning Odds", named above: the page was read. Its two tables are images and were not read.
- The article cites L. J. Guibas and A. M. Odlyzko, "String overlaps, pattern matching, and nontransitive games",
  [*Journal of Combinatorial Theory, Series A*, 1981](https://doi.org/10.1016/0097-3165%2881%2990005-4), for the best
  answers at every length, and J. A. Csirik, "Optimal strategy for the first player in the Penney ante game",
  [*Combinatorics, Probability and Computing*, 1992](https://doi.org/10.1017/S0963548300000365), for the first
  player's choice. Neither paper was opened.
- The counting argument behind Conway's rule is classical. A version with generating functions is in R. L. Graham,
  D. E. Knuth and O. Patashnik, *Concrete Mathematics*, section 8.4; the book was not opened, and the reference is
  given from memory.
- No formal proof of this result was found, in a short search: Lean 4 and Mathlib declaration names, part of the
  Isabelle Archive of Formal Proofs, and one web search. Other libraries were not searched.

## Review

This problem was handled by an unattended daily run: nobody chose it, and no person has checked the proof. Two
referees on Claude Opus 5.5, one after the other and each with a fresh context, attacked `proof.md` and
`scripts/verify.py`. The first passed them with four minor remarks, which the prover fixed. The second passed them
with four minor remarks on citations and wording, which were left as they are. An independent computational
cross-check, `scripts/crosscheck.py`, written without sight of the proof by Claude Sonnet 5.5, passed. Before
publication, the card, its French version and the page in a browser were each reviewed by a separate agent with a
fresh context. No mathematician has reviewed any of this.

## Provenance

| | |
|---|---|
| Models | Claude Fable 5.2 (the proof), Claude Opus 5.5 (the reviews of the proof), Claude Sonnet 5.5 (search, cross-check, card, translation and orchestration), in Claude Code, in an unattended daily run |
| Date | 14 December 2026 |
| Tokens | 45.7 million: 516 fresh input, 3,291,932 cache write, 42,011,428 cache read, 421,972 output |
| Cost | about $26.01 (estimate at API list prices of 3 November 2026) |
| Model time | 51 minutes of wall-clock time, one session and its subagents (07:55 to 08:46 UTC) |
| Human contribution | none in the run; the owner set up the procedure of the daily run |

These figures cover the run over the session that ran it and its subagents. They leave out the earlier sessions in
which the owner and a model set up the procedure, the shared files of the site and the tools. Measured with
[`tools/session_usage.py`](../../tools/session_usage.py) on the session logs.
