# fermat-0-the-margin

**English** · [Français](README.fr.md)

**Status:** `proved` (known result: see below; Fermat's Last Theorem itself is cited, not proved here)

**Explanation card:** [read it online](https://tomsihap.github.io/math-proofs/problems/fermat-0-the-margin/) (source:
[`index.html`](index.html)), **Level:** 2 (High school). Interactive, with a 3D scene. To read it offline, see the
root [`README.md`](../../README.md#reading-the-cards).

**Source:** Euclid, *Elements*, Book X, Lemma 1 before Proposition 29
([edition of D. E. Joyce](https://mathcs.clarku.edu/~djoyce/elements/bookX/propX29.html)), and the note that Pierre
de Fermat wrote in the 1630s in the margin of the *Arithmetica* of Diophantus.

**Everything proved here is classical.** The formula for the Pythagorean triples goes back to Euclid, and the
argument used here, a line through a point of the circle, is a standard one. This repo makes no claim of priority:
`proved` describes our own complete write-up of the case of squares.

**This is episode 0 of a series on Fermat's Last Theorem.** The theorem was proved by Andrew Wiles, with a step
written with Richard Taylor ([Wiles 1995](https://doi.org/10.2307/2118559),
[Taylor and Wiles 1995](https://doi.org/10.2307/2118560)). The series explains it in episodes. It does not prove it
again: each episode has its own statement and its own status, and says which results it cites without proof.

## Statement

A *Pythagorean triple* is a triple $(a, b, c)$ of positive integers with $a^2 + b^2 = c^2$. It is *primitive* when
its three numbers have no common factor.

**Theorem 1.** The primitive Pythagorean triples with $b$ even are exactly the triples
$(m^2 - n^2, 2mn, m^2 + n^2)$ with $m > n \ge 1$ coprime integers, one even and one odd, and each of them comes from
exactly one such pair $(m, n)$. In a primitive triple exactly one of $a$ and $b$ is even, so every Pythagorean triple
is a multiple of one of these, up to exchanging $a$ and $b$.

**Corollary 2.** There are infinitely many primitive Pythagorean triples.

The file also proves statements that set up the rest of the series. The primitive Pythagorean triples correspond
one to one to the points with positive rational coordinates on the circle $x^2 + y^2 = 1$ (Proposition 3). For every
$n \ge 1$, the equation $x^n + y^n = z^n$ has a solution in positive integers if and only if the curve
$x^n + y^n = 1$ has a point with positive rational coordinates (Proposition 4). And on the curve $x^3 + y^3 = 1$, the line
of slope $t$ through $(1, 0)$ meets the curve at another rational point if and only if $-3(1 + 4t^3)$ is the square
of a rational number (Proposition 5).

## Result

Theorem 1 is proved in full in [`proof.md`](proof.md). The line of slope $t$ through the point $(-1, 0)$ of the
circle $x^2 + y^2 = 1$ meets the circle at exactly one other point, $\left(\frac{1 - t^2}{1 + t^2}, \frac{2t}{1 + t^2}\right)$,
which is rational when $t$ is. A triple $(a, b, c)$ gives the point $(a/c, b/c)$, whose slope is $\frac{b}{a + c}$:
written in lowest terms as $n/m$, it gives back the pair $(m, n)$. A count of remainders in the division by 4 shows
that the first two numbers of a primitive triple are never both odd.

What is **not** proved here: Fermat's Last Theorem, for any exponent. Proposition 5 shows where the method of the
circle stops for cubes; it is not a proof that $x^3 + y^3 = z^3$ has no solution. The searches of the verification
script for the exponents 3, 4 and 5 are evidence, not proof.

[`index.html`](index.html) explains the argument step by step: a 3D scene of the grid of whole numbers and of the
surface $x^n + y^n = z^n$, five figures to play with, and the history of the problem in thirteen dates, each with
its source.

## Verification

Computation (a check, not a proof):

```bash
python3 problems/fermat-0-the-margin/scripts/verify.py
```

Standard library only, exact arithmetic, a few seconds. It compares the formula of Theorem 1 with a search of all
the pairs $(a, b)$ for $c \le 5000$: there are 792 primitive triples with $b$ even, and each one comes from exactly
one pair $(m, n)$ of the formula. It checks Lemma 1 on the 1584 primitive triples with $c \le 5000$, recovers
$(m, n)$ from the slope $\frac{b}{a + c}$, checks Part 3 of Theorem 1 on the 2842 triples with $c \le 1500$ and the
identity of Proposition 5 on 5700 rational pairs, and runs two controls that must fail. It also runs the searches
that are evidence only: no solution of $x^n + y^n = z^n$ for $n = 3, 4, 5$ with $z \le 400$, and the sums of two
cubes that miss a cube by 1. See the script header for the full list. Verdict on 12 December 2026: 18 checks, 0
failed, exit code 0.

## Review

The owner of the repository chose the subject and the form of this episode, and followed the session. No person has
checked the proof.

- The proof was attacked by a referee on Claude Opus 5.5 (fresh context, asked to find errors). It found no error
  and no gap, and seven places where the wording was loose, two of them marked as major. All seven were corrected.
- The card was compared with the proof by a second Opus 5.5 referee. It found one false sentence (for the exponents
  from 3 on, a figure said that the curve has no rational point, when $(1, 0)$ and $(0, 1)$ are on it) and a step 5
  that stated its conclusion without proving it. Both were rewritten, and the rewritten passages were read again by
  a third Opus 5.5 referee.
- The French was compared with the English by a Claude Sonnet 5.5 referee. It found no sentence missing on either
  side, and about ten wordings to correct, which were.
- The dates and facts of the history section come from a Sonnet 5.5 research agent, and were then checked against
  the pages they cite by a Sonnet 5.5 fact-checker. Its six remarks (a source to add, a date to soften) were applied.
- The page was looked at in a browser in both languages, in light and dark, on a desktop and on a 375 px wide
  screen, with no console error.

No mathematician and no historian has reviewed any of this.

## Images

The images of the history section are in [`img/`](img/). They come from Wikimedia Commons and were reduced in size.
Each keeps its own licence.

| File | Subject | Author | Licence | Source |
|---|---|---|---|---|
| `plimpton-322.jpg` | the tablet Plimpton 322 | photograph, author unknown | public domain | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Plimpton_322.jpg) |
| `fermat.jpg` | portrait traditionally given as Pierre de Fermat | 17th century, author unknown | public domain | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pierre_de_Fermat.jpg) |
| `diophantus-1670-fermat-note.jpg` | a page of the 1670 edition of the *Arithmetica*, with Fermat's note | printed in Toulouse in 1670 | public domain | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Diophantus-II-8-Fermat.jpg) |
| `euler.jpg` | Leonhard Euler | painting by Jakob Emanuel Handmann, 1753 (Kunstmuseum Basel) | public domain | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Leonhard_Euler.jpg) |
| `germain.jpg` | Sophie Germain | portrait, author unknown | public domain | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Germain.jpeg) |
| `kummer.jpg` | Ernst Kummer | photograph taken before 1893, author unknown | public domain | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ernst_Eduard_Kummer_photo.jpg) |
| `wiles-1995.jpg` | Andrew Wiles in Boston in 1995 | photograph by Klaus Barner | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Andrew_Wiles,_Boston_1995.JPG) |

## Provenance

| | |
|---|---|
| Models | Claude Fable 5.2 (proof, script, 3D scene, card), Claude Opus 5.5 (referees), Claude Sonnet 5.5 (history research, translation of the proof, language referee), in Claude Code |
| Date | 12 December 2026 |
| Tokens | 24.8 million: 262 fresh input, 1,613,811 cache write, 22,864,437 cache read, 319,384 output |
| Cost | about $26.71 (estimate at API list prices of 3 November 2026) |
| Model time | 41 minutes of wall-clock time, one session and its subagents (06:35 to 07:16 UTC) |
| Human contribution | the subject (Fermat's Last Theorem in episodes), the form (a full-width 3D scene, a history section with sources) and the go-ahead; no mathematical content |

These figures cover the work on this episode: proof, script, 3D scene, card, history research, translation and
reviews, in one session and its subagents. They leave out the earlier part of the same session, a conversation that
set the direction of the series, and the last minutes, in which these figures were written and the work was
committed. Measured with [`tools/session_usage.py`](../../tools/session_usage.py) on the
session logs.
