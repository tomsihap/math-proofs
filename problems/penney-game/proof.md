# Penney's game with words of three tosses

**English** · [Français](proof.fr.md)

## Statement

The Wikipedia article [Penney's game](https://en.wikipedia.org/wiki/Penney%27s_game) describes the game as follows
([revision of 28 November 2026](https://en.wikipedia.org/w/index.php?title=Penney%27s_game&oldid=1388524399)):

> Player A selects a sequence of heads and tails (of length 3 or larger), and shows this sequence to player B.
> Player B then selects another sequence of heads and tails of the same length. Subsequently, a fair coin is tossed
> until either player A's or player B's sequence appears as a consecutive subsequence of the coin toss outcomes.
> The player whose sequence appears first wins.

Its section "Analysis of the three-bit game" then states:

> For the three-bit sequence game, the second player can optimize their odds by choosing sequences according to:

| 1st player's choice | 2nd player's choice | Odds in favour of 2nd player |
|---|---|---|
| HHH | THH | 7 to 1 |
| HHT | THH | 3 to 1 |
| HTH | HHT | 2 to 1 |
| HTT | HHT | 2 to 1 |
| THH | TTH | 2 to 1 |
| THT | TTH | 2 to 1 |
| TTH | HTT | 3 to 1 |
| TTT | HTT | 7 to 1 |

> An easy way to remember the sequence is for the second player to start with the opposite of the middle choice of
> the first player, then follow it with the first player's first two choices.

This is a classical result. Nothing here is new: this file is a complete write-up of a proof, and the sources are
credited in the last section.

This file is about sequences of length 3 only. With the definitions of the next section, it proves the following
two statements.

**Theorem 1 (the table of the source).** A fair coin is used. The first player chooses a word $s_1 s_2 s_3$ of
three letters H and T, and the second player answers with the word $\overline{s_2} s_1 s_2$, where
$\overline{s_2}$ is the letter that is not $s_2$. Then the second player wins with probability greater than
$1/2$. For the eight choices of the first player, the answer, the probability that the second player wins and the
odds in favour of the second player are:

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

**Theorem 2 (the best answer).** For each of the eight choices of the first player, the answer of Theorem 1 gives
the second player a strictly larger probability of winning than each of the six other answers.

Theorem 1 is the table of the source and its rule. Theorem 2 makes precise what the source means by "can optimize
their odds": among the seven words the second player may choose, the one of the table is a best one. It adds that
the best answer is the only one, which the source does not say.

**What is not proved here.** For sequences longer than 3, the same article says that the second player still has
an advantage, that the best answers are obtained by putting one letter in front of the first letters of the first
player's sequence (it cites Guibas and Odlyzko, 1981), and that the first player has a best choice (it cites
Csirik, 1992). These statements are cited, not proved here: every proof below is for length 3.

## Setting

**Words.** A word is a finite list of letters H (heads) and T (tails), written without commas. A word $x$ of
length $n$ is written $x = x_1 x_2 \dots x_n$, and $x_i$ is its letter at place $i$. There is one word of length
0, the empty word.

**Tosses.** A word of length $n$ stands for the results of the first $n$ tosses. The coin is fair and the tosses
are independent: each of the $2^n$ words of length $n$ has probability $1/2^n$. So the probability that the first
$n$ tosses form a word of a given set is the number of words of the set divided by $2^n$, which is called below
the proportion of these words among the words of length $n$.

**Patterns.** Throughout, $A$ and $B$ are two different words of length 3, the patterns: $A$ is the word of the
first player and $B$ the word of the second player.

**Occurrences.** A pattern $P$ occurs in a word $x$ of length $n$ at position $i$, where $1 \le i \le n-2$, if
$x_i x_{i+1} x_{i+2} = P$. Since $A$ and $B$ are different, at most one of them occurs at a given position. An
occurrence in $x$ is an occurrence of $A$ or of $B$. If $x$ has an occurrence, its first occurrence is the one at
the smallest position.

**Winner.** A word is undecided if it has no occurrence. Otherwise it is won by the pattern of its first
occurrence: won by $A$, or won by $B$. This is the rule of the game: the two patterns have the same length, so the
occurrence that is completed first is the one that starts first.

**Fact E (a decided game stays decided).** Let $x$ be a word of length $n$ and $y$ a word of length at least $n$
whose first $n$ letters are those of $x$. If $x$ is won by $A$, then $y$ is won by $A$, and likewise for $B$.

*Proof.* An occurrence in $y$ at a position $i$ with $i + 2 \le n$ uses letters of $x$ only, so it is an occurrence
in $x$ of the same pattern at the same position, and every occurrence in $x$ is an occurrence in $y$. Let $i_0$ be
the position of the first occurrence in $x$. It is an occurrence in $y$. An occurrence in $y$ at a position
$i < i_0$ would have $i + 2 < i_0 + 2 \le n$, so it would be an occurrence in $x$ before the first one. Hence the
first occurrence in $y$ is the first occurrence in $x$. $\blacksquare$

**The proportions.** For $n \ge 0$, let $a_n$, $b_n$ and $u_n$ be the proportions, among the $2^n$ words of length
$n$, of the words won by $A$, of the words won by $B$ and of the undecided words. Every word is of exactly one of
the three kinds, so

$$a_n + b_n + u_n = 1.$$

For $n \le 2$ no pattern fits in the word: $a_n = b_n = 0$ and $u_n = 1$. By Fact E, if $x$ of length $n$ is won
by $A$, the two words $x\mathrm{H}$ and $x\mathrm{T}$ of length $n+1$ are won by $A$, and different words $x$ give
different words of length $n+1$. So the number of words of length $n+1$ won by $A$ is at least twice the number of
words of length $n$ won by $A$, that is, $a_{n+1} \ge a_n$. In the same way $b_{n+1} \ge b_n$. A sequence that
never decreases and stays below 1 has a limit:

$$a = \lim_{n \to \infty} a_n, \qquad b = \lim_{n \to \infty} b_n.$$

**The probability of winning.** The coin is tossed until the game is decided. The first player wins exactly when,
for some $n$, the first $n$ tosses form a word won by $A$; by Fact E this then holds for every larger $n$. The
probability that it holds for a given $n$ is $a_n$: it is the probability that the first player has won within $n$
tosses. The probability that the first player wins is the limit $a$ of these numbers, and the probability that the
second player wins is $b$. The probability that the game is still undecided after $n$ tosses is $u_n$; Lemma 1
shows that it tends to 0.

For a reader who knows probability on infinite sequences of tosses: the event "the first player wins" is the union
over $n$ of the events "the first $n$ tosses form a word won by $A$". These events grow with $n$ and have
probabilities $a_n$, so the probability of their union is $\lim a_n$, by the continuity of a probability along an
increasing sequence of events. The number $a$ defined above is that probability.

When the patterns must be named, the same numbers are written $a_n(A, B)$, $b_n(A, B)$, $a(A, B)$ and $b(A, B)$:
the first word in the brackets is the pattern of the first player.

**Odds.** "Odds of $r$ to 1 in favour of the second player" means $b = r \cdot a$. When $a + b = 1$, this is the
same as $b = r/(r+1)$: odds of 7, 3 and 2 to 1 are the probabilities $7/8$, $3/4$ and $2/3$.

**Exchange.** For a word $x$, the word $\overline{x}$ is $x$ with every H replaced by T and every T replaced by H.

## Lemmas

**Lemma 1 (the game ends).** Let $n \ge 0$, and let $q$ be the quotient of the division of $n$ by 3, so that
$3q \le n < 3q + 3$. Then

$$u_n \le \left(\frac{3}{4}\right)^{q}.$$

Hence $u_n$ tends to 0 when $n$ tends to infinity, and $a + b = 1$.

*Proof.* Cut the first $3q$ letters of a word of length $n$ into $q$ blocks of three letters: places 1 to 3, places
4 to 6, and so on. If the word is undecided, no block is $A$ or $B$, because a block equal to a pattern is an
occurrence of it. There are 8 words of length 3, so each block of an undecided word is one of the 6 words of length
3 other than $A$ and $B$, and the last $n - 3q$ letters are free. So there are at most $6^q \cdot 2^{n-3q}$
undecided words of length $n$, and

$$u_n \le \frac{6^q \cdot 2^{n-3q}}{2^n} = \frac{6^q}{8^q} = \left(\frac{3}{4}\right)^{q}.$$

When $n$ grows, $q$ grows without bound and $(3/4)^q$ tends to 0, so $u_n$ tends to 0. Then
$a + b = \lim (a_n + b_n) = \lim (1 - u_n) = 1$. $\blacksquare$

**Lemma 2 (exchanging heads and tails).** For every $n$,

$$a_n(\overline{A}, \overline{B}) = a_n(A, B), \qquad b_n(\overline{A}, \overline{B}) = b_n(A, B).$$

Hence $a(\overline{A}, \overline{B}) = a(A, B)$ and $b(\overline{A}, \overline{B}) = b(A, B)$.

*Proof.* A pattern $P$ occurs in $x$ at position $i$ exactly when $\overline{P}$ occurs in $\overline{x}$ at
position $i$. So $x$ is won by $A$ in the game of $A$ against $B$ exactly when $\overline{x}$ is won by
$\overline{A}$ in the game of $\overline{A}$ against $\overline{B}$, and the same holds with $B$ and
$\overline{B}$. The exchange sends the words of length $n$ to the words of length $n$, and applying it twice gives
back the word one started from, so it pairs the words of length $n$ won by $A$ in the first game with the words of
length $n$ won by $\overline{A}$ in the second game: there are as many of the ones as of the others. The same
holds for $B$ and $\overline{B}$. The limits follow. $\blacksquare$

**Lemma 3 (shift).** Let $x$ be a word of length $n$ and $r$ an integer with $0 \le r \le n$. Suppose that $x$ has
no occurrence at the positions $1, 2, \dots, r$. Let $z$ be the word $x$ without its first $r$ letters. Then $x$ is
won by $A$ exactly when $z$ is won by $A$, and $x$ is won by $B$ exactly when $z$ is won by $B$.

*Proof.* The letter of $z$ at place $i$ is the letter of $x$ at place $r + i$. So a pattern occurs in $z$ at
position $i$ exactly when it occurs in $x$ at position $r + i$. As $x$ has no occurrence at a position $r$ or
less, its occurrences are exactly the occurrences of $z$, each moved $r$ places to the right. So $x$ has an
occurrence exactly when $z$ has one, and then the first occurrence of $x$ and the first occurrence of $z$ are
occurrences of the same pattern. $\blacksquare$

## Proof of Theorem 1

**Four rows are enough.** The answer of the rule to the word $\overline{s_1} \overline{s_2} \overline{s_3}$ is
$s_2 \overline{s_1} \overline{s_2}$, which is the exchange of $\overline{s_2} s_1 s_2$: the rule sends
$\overline{A}$ to $\overline{B}$ when it sends $A$ to $B$. The last four rows of the table are the exchanges of the
first four: THH and TTH are the exchanges of HTT and HHT, THT and TTH those of HTH and HHT, TTH and HTT those of
HHT and THH, TTT and HTT those of HHH and THH. By Lemma 2 the probabilities are the same in a row and in its
exchange. So it is enough to prove the rows HHH, HHT, HTH and HTT.

In each of the four cases below, the proof finds $a$, the probability that the first player wins. Lemma 1 then
gives $b = 1 - a$.

### HHH against THH

Here $A$ is HHH and $B$ is THH.

**Claim.** A word of length at least 3 is won by $A$ exactly when it starts with HHH.

*Proof.* If $x$ starts with HHH, then $A$ occurs at position 1, the smallest position there is, so $x$ is won by
$A$. Conversely, let $x$ be won by $A$, and let $i$ be the position of its first occurrence, an occurrence of HHH.
Suppose that $i \ge 2$. Then $x_i x_{i+1}$ is HH, and the letter $x_{i-1}$ exists. If $x_{i-1}$ is H, then
$x_{i-1} x_i x_{i+1}$ is HHH: $A$ occurs at position $i - 1$. If $x_{i-1}$ is T, then $x_{i-1} x_i x_{i+1}$ is
THH: $B$ occurs at position $i - 1$. Both contradict the choice of $i$. So $i = 1$, and $x$ starts with HHH.
$\blacksquare$

For $n \ge 3$, exactly $2^{n-3}$ words of length $n$ start with HHH, so $a_n = 1/8$. Hence $a = 1/8$ and
$b = 7/8 = 7a$: the odds are 7 to 1 in favour of the second player.

### HHT against THH

Here $A$ is HHT and $B$ is THH.

**Claim 1.** A word that starts with HH is not won by $B$.

*Proof.* Let $x$ start with HH, and suppose that $B$ occurs in $x$ at a position $i$. Then $x_i$ is T. Let $j$ be
the smallest place with $x_j$ equal to T. Then $j \le i$, and $j \ge 3$ because $x_1$ and $x_2$ are H. The letters
$x_{j-2}$ and $x_{j-1}$ come before the first T, so they are H, and $x_{j-2} x_{j-1} x_j$ is HHT: $A$ occurs at
position $j - 2$, and $j - 2 < i$. So no occurrence of $B$ is the first occurrence of $x$. $\blacksquare$

**Claim 2.** A word of length at least 2 that does not start with HH is not won by $A$.

*Proof.* Let $x$ be such a word, and suppose that $A$ occurs in $x$ at a position $i$. Then $x_i x_{i+1}$ is HH.
Let $j$ be the smallest place with $x_j x_{j+1}$ equal to HH. Then $j \le i$, and $j \ge 2$ because $x$ does not
start with HH. The letter $x_{j-1}$ is T: if it were H, then $x_{j-1} x_j$ would be HH, against the choice of $j$.
So $x_{j-1} x_j x_{j+1}$ is THH: $B$ occurs at position $j - 1$, and $j - 1 < i$. So no occurrence of $A$ is the
first occurrence of $x$. $\blacksquare$

Let $n \ge 2$. By Claim 2 the words of length $n$ won by $A$ start with HH, and there are $2^{n-2}$ words of length
$n$ that start with HH: $a_n \le 1/4$. By Claim 1 the words of length $n$ won by $B$ do not start with HH, and
there are $2^n - 2^{n-2}$ such words: $b_n \le 3/4$. In the limit, $a \le 1/4$ and $b \le 3/4$. Since $a + b = 1$
by Lemma 1, $a = 1 - b \ge 1/4$. Hence $a = 1/4$ and $b = 3/4 = 3a$: the odds are 3 to 1.

### HTH against HHT

Here $A$ is HTH and $B$ is HHT. Both patterns start with H.

Let $n \ge 3$. Every word $x$ of length $n$ starts with T, with HH, with HTH or with HTT, and with only one of the
four: either $x_1$ is T; or $x_1$ is H and $x_2$ is H; or $x_1 x_2$ is HT and $x_3$ is H or T. Count the words won
by $A$ in each class.

- *Words that start with T.* Write $x = \mathrm{T}y$, where $y$ has length $n - 1$. There is no occurrence at
  position 1, since both patterns start with H. By Lemma 3 with $r = 1$, $x$ is won by $A$ exactly when $y$ is.
  As $y$ can be any word of length $n - 1$, this class has $2^{n-1} a_{n-1}$ words won by $A$.
- *Words that start with HH.* None is won by $A$. Indeed, suppose that $A$ occurs in $x$ at a position $i$. Then
  $x_{i+1}$ is T. Let $j$ be the smallest place with $x_j$ equal to T. Then $j \le i + 1$, and $j \ge 3$ because
  $x_1$ and $x_2$ are H. The letters $x_{j-2}$ and $x_{j-1}$ come before the first T, so $x_{j-2} x_{j-1} x_j$ is
  HHT: $B$ occurs at position $j - 2$, and $j - 2 < i$. So no occurrence of $A$ is the first occurrence.
- *Words that start with HTH.* All are won by $A$, which occurs at position 1. There are $2^{n-3}$ of them.
- *Words that start with HTT.* Write $x = \mathrm{HTT}y$, where $y$ has length $n - 3$. There is no occurrence at
  position 1, where the three letters are HTT, which is not a pattern, nor at positions 2 and 3, where the letter
  is T. By Lemma 3 with $r = 3$, $x$ is won by $A$ exactly when $y$ is. This class has $2^{n-3} a_{n-3}$ words won
  by $A$.

Adding the four classes, $2^n a_n = 2^{n-1} a_{n-1} + 2^{n-3} + 2^{n-3} a_{n-3}$, that is,

$$a_n = \frac{a_{n-1}}{2} + \frac{1}{8} + \frac{a_{n-3}}{8} \qquad (n \ge 3).$$

When $n$ tends to infinity, $a_n$, $a_{n-1}$ and $a_{n-3}$ all tend to $a$. So $a = a/2 + 1/8 + a/8$, that is,
$3a/8 = 1/8$. Hence $a = 1/3$ and $b = 2/3 = 2a$: the odds are 2 to 1.

### HTT against HHT

Here $A$ is HTT and $B$ is HHT. Both patterns start with H.

For $n \ge 0$, let $h_n$ be the proportion, among the $2^n$ words of length $n$, of the words that start with H and
are won by $A$.

Let $n \ge 3$. A word of length $n$ that starts with H starts with HH, with HTT or with HTH, and with only one of
the three.

- *Words that start with HH.* None is won by $A$: the second letter of $A$ is T, and the argument is word for word
  the one of the case HTH against HHT.
- *Words that start with HTT.* All are won by $A$, which occurs at position 1. There are $2^{n-3}$ of them.
- *Words that start with HTH.* Write $x = \mathrm{HT}z$, where $z$ has length $n - 2$ and starts with H. There is
  no occurrence at position 1, where the three letters are HTH, which is not a pattern, nor at position 2, where
  the letter is T. By Lemma 3 with $r = 2$, $x$ is won by $A$ exactly when $z$ is. As $z$ can be any word of
  length $n - 2$ that starts with H, this class has $2^{n-2} h_{n-2}$ words won by $A$.

Hence $2^n h_n = 2^{n-3} + 2^{n-2} h_{n-2}$, that is,

$$h_n = \frac{1}{8} + \frac{h_{n-2}}{4} \qquad (n \ge 3).$$

Now let $n \ge 1$. A word of length $n$ that starts with T is $x = \mathrm{T}y$ with $y$ of length $n - 1$; as
before, there is no occurrence at position 1, and by Lemma 3 with $r = 1$ the word $x$ is won by $A$ exactly when
$y$ is. So $2^{n-1} a_{n-1}$ words of length $n$ start with T and are won by $A$. The other words won by $A$ start
with H. Hence $2^n a_n = 2^{n-1} a_{n-1} + 2^n h_n$, that is,

$$a_n = \frac{a_{n-1}}{2} + h_n \qquad (n \ge 1).$$

So $h_n = a_n - a_{n-1}/2$ tends to $h = a - a/2 = a/2$ when $n$ tends to infinity. In the limit, the first
relation gives $h = 1/8 + h/4$, that is, $3h/4 = 1/8$ and $h = 1/6$. Hence $a = 2h = 1/3$ and $b = 2/3 = 2a$: the
odds are 2 to 1.

### Conclusion

The four rows HHH, HHT, HTH, HTT of the table are proved, with $b = 7/8$, $3/4$, $2/3$, $2/3$, and the four others
follow by Lemma 2. Each of these probabilities is greater than $1/2$. $\blacksquare$

## Conway's rule for words of length 3

Theorem 2 needs the probability $b$ for every pair of patterns. One formula gives them all. It is due to John
Conway, and it is stated and proved here for words of length 3.

**Leading numbers.** Let $X$ and $Y$ be words of length 3, equal or not. For $j = 1, 2, 3$, put $e_j(X, Y) = 1$ if
the last $j$ letters of $X$ are, in the same order, the first $j$ letters of $Y$, and $e_j(X, Y) = 0$ otherwise.
The leading number of $X$ and $Y$ is

$$c(X, Y) = 4 e_3(X, Y) + 2 e_2(X, Y) + e_1(X, Y).$$

Conway writes it $XY$. It measures how an occurrence of $X$ can be continued into an occurrence of $Y$. Two facts
are used below. First, $e_3(X, X) = 1$, so $c(X, X) \ge 4$. Second, if $X$ and $Y$ are different, then
$e_3(X, Y) = 0$, so $c(X, Y) \le 3$.

Example with HHH and THH. The last letters of HHH are H, HH, HHH and its first letters are the same, so
$c(\mathrm{HHH}, \mathrm{HHH}) = 4 + 2 + 1 = 7$. The first letters of THH are T, TH, THH, and none of them is
H, HH or HHH, so $c(\mathrm{HHH}, \mathrm{THH}) = 0$. The last letters of THH are H, HH, THH: only the third is
among T, TH, THH, so $c(\mathrm{THH}, \mathrm{THH}) = 4$; the first two are among H, HH, HHH, so
$c(\mathrm{THH}, \mathrm{HHH}) = 2 + 1 = 3$.

**Games decided at a given toss.** For $m \ge 0$ and $X$ one of the two patterns, let $f_m(X)$ be the proportion,
among the $2^m$ words of length $m$, of the words whose first occurrence is an occurrence of $X$ at position
$m - 2$: the game is decided by the last letter of the word, in favour of $X$. For $m \le 2$ there is no such
word, and $f_m(X) = 0$.

**Fact F.** For every $m \ge 1$, $f_m(A) = a_m - a_{m-1}$ and $f_m(B) = b_m - b_{m-1}$.

*Proof.* For $m \le 2$ all these numbers are 0. Let $m \ge 3$, and let $x$ be a word of length $m$ won by $A$, with
its first occurrence at position $i$, so $i \le m - 2$. If $i = m - 2$, then $x$ is one of the words counted by
$f_m(A)$. If $i \le m - 3$, the first occurrence uses only the first $m - 1$ letters of $x$, and these letters
form a word won by $A$: its occurrences are the occurrences of $x$ at positions $m - 3$ or less, and the first of
them is at position $i$. Conversely, by Fact E and its proof, if the first $m - 1$ letters of a word of length $m$
form a word won by $A$, the word is won by $A$ and its first occurrence is at a position $m - 3$ or less. So the
words of length $m$ won by $A$ are of two kinds, and no word is of both: the words counted by $f_m(A)$, in number
$2^m f_m(A)$, and the words obtained by adding one letter to a word of length $m - 1$ won by $A$, in number
$2 \cdot 2^{m-1} a_{m-1}$. Hence $2^m a_m = 2^m f_m(A) + 2^m a_{m-1}$. The same proof holds for $B$.
$\blacksquare$

**Lemma 4 (the counting identity).** Let $Y$ be one of the two patterns $A$, $B$. For every $n \ge 0$,

$$u_n = \sum_{j=1}^{3} 2^j \left( e_j(A, Y) f_{n+j}(A) + e_j(B, Y) f_{n+j}(B) \right).$$

*Proof.* Let $W$ be the set of the words $x$ of length $n + 3$ whose first $n$ letters form an undecided word and
whose last three letters are $Y$. Such a word is an undecided word of length $n$ followed by $Y$, and every
undecided word of length $n$ gives one. So $W$ has $2^n u_n$ words.

Let $x$ be a word of $W$. The pattern $Y$ occurs in $x$ at position $n + 1$, so $x$ has a first occurrence, at a
position $i \le n + 1$. An occurrence at a position $i \le n - 2$ would use only the first $n$ letters, which form
an undecided word. So $i$ is $n - 1$, $n$ or $n + 1$: write $i = n + j - 2$ with $j$ equal to 1, 2 or 3. The last
letter of the first occurrence is then at place $n + j$. For $j = 1, 2, 3$ and $X$ one of the two patterns, let
$W(j, X)$ be the set of the words of $W$ whose first occurrence is an occurrence of $X$ at position $n + j - 2$.
Every word of $W$ is in exactly one of these six sets.

**Claim.** The set $W(j, X)$ has $e_j(X, Y) \cdot 2^{n+j} f_{n+j}(X)$ words.

*Proof of the claim.* If $n + j \le 2$, there is no position $n + j - 2$ in a word: $W(j, X)$ is empty, and
$f_{n+j}(X) = 0$. Suppose from now on that $n + j \ge 3$.

Let $x$ be a word of $W(j, X)$. Its first occurrence fills the places $n + j - 2$, $n + j - 1$, $n + j$ with the
letters of $X$, and the final $Y$ fills the places $n + 1$, $n + 2$, $n + 3$. The $j$ places $n + 1, \dots, n + j$
are in both: they hold the last $j$ letters of $X$, and they hold the first $j$ letters of $Y$. So
$e_j(X, Y) = 1$. This shows that $W(j, X)$ is empty when $e_j(X, Y) = 0$, as claimed.

Suppose now that $e_j(X, Y) = 1$, and let $t$ be the word made of the last $3 - j$ letters of $Y$ (the empty word
if $j = 3$). Call $V$ the set of the words of length $n + j$ whose first occurrence is an occurrence of $X$ at
position $n + j - 2$; it has $2^{n+j} f_{n+j}(X)$ words.

- If $x$ is in $W(j, X)$, let $y$ be the word made of its first $n + j$ letters. The occurrences of $y$ are the
  occurrences of $x$ at positions $n + j - 2$ or less, so the first occurrence of $y$ is that of $x$: $y$ is in
  $V$. Moreover $x$ is $y$ followed by $t$, because the last $3 - j$ letters of $x$ are those of $Y$.
- If $y$ is in $V$, let $x$ be $y$ followed by $t$, a word of length $n + 3$. Its places $n + 1, \dots, n + j$
  hold the last $j$ letters of $y$, which are the last $j$ letters of $X$, and so, since $e_j(X, Y) = 1$, the
  first $j$ letters of $Y$; its last $3 - j$ places hold the last $3 - j$ letters of $Y$. So the last three
  letters of $x$ are $Y$. An occurrence in the first $n$ letters of $x$ would be an occurrence in $y$ at a
  position $n - 2$ or less, before the first occurrence of $y$, which is at position $n + j - 2$. So the first
  $n$ letters of $x$ form an undecided word, and $x$ is in $W$. The occurrences of $x$ at positions $n + j - 2$ or
  less are those of $y$, so the first occurrence of $x$ is that of $y$: $x$ is in $W(j, X)$. And $y$ is the word
  made of the first $n + j$ letters of $x$.

The two constructions undo each other, so $W(j, X)$ and $V$ have the same number of words. $\blacksquare$

Adding the numbers of words of the six sets gives

$$2^n u_n = \sum_{j=1}^{3} \left( e_j(A, Y) 2^{n+j} f_{n+j}(A) + e_j(B, Y) 2^{n+j} f_{n+j}(B) \right).$$

Dividing by $2^n$ gives the lemma. $\blacksquare$

**Proposition (Conway's rule for length 3).** For two different patterns $A$ and $B$ of length 3,

$$a \cdot \left( c(A, A) - c(A, B) \right) = b \cdot \left( c(B, B) - c(B, A) \right).$$

Both brackets are at least 1, and

$$b = \frac{c(A, A) - c(A, B)}{\left( c(A, A) - c(A, B) \right) + \left( c(B, B) - c(B, A) \right)}.$$

In words: the odds in favour of the second player are $c(A, A) - c(A, B)$ to $c(B, B) - c(B, A)$.

*Proof.* Let $M \ge 0$ and $j$ be 1, 2 or 3. By Fact F,

$$\sum_{n=0}^{M} f_{n+j}(A) = \sum_{m=j}^{M+j} \left( a_m - a_{m-1} \right) = a_{M+j} - a_{j-1} = a_{M+j},$$

because $j - 1 \le 2$ and $a_0 = a_1 = a_2 = 0$. In the same way the sum of the $f_{n+j}(B)$ is $b_{M+j}$. Adding
the identities of Lemma 4 for $n = 0, 1, \dots, M$ therefore gives, for $Y = A$ and for $Y = B$,

$$\sum_{n=0}^{M} u_n = \sum_{j=1}^{3} 2^j \left( e_j(A, Y) a_{M+j} + e_j(B, Y) b_{M+j} \right).$$

When $M$ tends to infinity, $a_{M+j}$ tends to $a$ and $b_{M+j}$ tends to $b$, so the right-hand side tends to

$$\sum_{j=1}^{3} 2^j \left( e_j(A, Y) a + e_j(B, Y) b \right) = 2 c(A, Y) a + 2 c(B, Y) b,$$

since the sum of the $2^j e_j(X, Y)$ is $2 c(X, Y)$. The left-hand side does not depend on $Y$. So its limit $U$,
the sum of all the $u_n$, satisfies

$$U = 2 c(A, A) a + 2 c(B, A) b \qquad \text{and} \qquad U = 2 c(A, B) a + 2 c(B, B) b.$$

Subtracting, $a \cdot (c(A, A) - c(A, B)) = b \cdot (c(B, B) - c(B, A))$.

Since $c(A, A) \ge 4$ and $c(A, B) \le 3$, the first bracket is at least 1, and so is the second for the same
reason. Write $d_A$ and $d_B$ for the two brackets. Lemma 1 gives $a = 1 - b$, so $(1 - b) d_A = b d_B$, that is,
$b = d_A / (d_A + d_B)$. $\blacksquare$

**Theorem 1 again.** For HHH against THH the example above gives $d_A = 7 - 0$ and $d_B = 4 - 3$, so $b = 7/8$.
The three other rows are in the table of the next section: the Proposition gives a second proof of Theorem 1.

## Proof of Theorem 2

**All the games.** The table gives, for each of the words HHH, HHT, HTH, HTT of the first player and each of the
seven answers, the four leading numbers and the probability $b$ that the second player wins, by the Proposition.
Each leading number is obtained as in the example above, by comparing the last letters of one word with the first
letters of the other. The rows of Theorem 1 are in bold.

| $A$ | $B$ | $c(A, A)$ | $c(A, B)$ | $c(B, B)$ | $c(B, A)$ | $b$ |
|---|---|---|---|---|---|---|
| HHH | HHT | 7 | 3 | 4 | 0 | 1/2 |
| HHH | HTH | 7 | 1 | 5 | 1 | 3/5 |
| HHH | HTT | 7 | 1 | 4 | 0 | 3/5 |
| **HHH** | **THH** | 7 | 0 | 4 | 3 | **7/8** |
| HHH | THT | 7 | 0 | 5 | 0 | 7/12 |
| HHH | TTH | 7 | 0 | 4 | 1 | 7/10 |
| HHH | TTT | 7 | 0 | 7 | 0 | 1/2 |
| HHT | HHH | 4 | 0 | 7 | 3 | 1/2 |
| HHT | HTH | 4 | 2 | 5 | 1 | 1/3 |
| HHT | HTT | 4 | 2 | 4 | 0 | 1/3 |
| **HHT** | **THH** | 4 | 1 | 4 | 3 | **3/4** |
| HHT | THT | 4 | 1 | 5 | 0 | 3/8 |
| HHT | TTH | 4 | 1 | 4 | 1 | 1/2 |
| HHT | TTT | 4 | 1 | 7 | 0 | 3/10 |
| HTH | HHH | 5 | 1 | 7 | 1 | 2/5 |
| **HTH** | **HHT** | 5 | 1 | 4 | 2 | **2/3** |
| HTH | HTT | 5 | 1 | 4 | 0 | 1/2 |
| HTH | THH | 5 | 2 | 4 | 1 | 1/2 |
| HTH | THT | 5 | 2 | 5 | 2 | 1/2 |
| HTH | TTH | 5 | 0 | 4 | 1 | 5/8 |
| HTH | TTT | 5 | 0 | 7 | 0 | 5/12 |
| HTT | HHH | 4 | 0 | 7 | 1 | 2/5 |
| **HTT** | **HHT** | 4 | 0 | 4 | 2 | **2/3** |
| HTT | HTH | 4 | 0 | 5 | 1 | 1/2 |
| HTT | THH | 4 | 1 | 4 | 1 | 1/2 |
| HTT | THT | 4 | 1 | 5 | 2 | 1/2 |
| HTT | TTH | 4 | 3 | 4 | 1 | 1/4 |
| HTT | TTT | 4 | 3 | 7 | 0 | 1/8 |

**The largest value in each group.**

- Against HHH, the answer THH gives $7/8$; the six others give at most $7/10$.
- Against HHT, the answer THH gives $3/4$; the six others give at most $1/2$.
- Against HTH, the answer HHT gives $2/3$; the six others give at most $5/8$, and $5/8 = 15/24$ is less than
  $2/3 = 16/24$.
- Against HTT, the answer HHT gives $2/3$; the six others give at most $1/2$.

In each group the largest value is reached once, at the answer of Theorem 1.

**The four other words.** The words THH, THT, TTH, TTT are the exchanges $\overline{A}$ of the words $A$ equal to
HTT, HTH, HHT, HHH. When $B$ runs over the seven words other than $A$, the word $\overline{B}$ runs over the seven
words other than $\overline{A}$, and $b(\overline{A}, \overline{B}) = b(A, B)$ by Lemma 2. So the largest value of
$b$ against $\overline{A}$ is reached once, at $\overline{B_0}$, where $B_0$ is the answer of the rule to $A$; and
$\overline{B_0}$ is the answer of the rule to $\overline{A}$, as seen at the start of the proof of Theorem 1.
$\blacksquare$

## Remarks

These remarks are not needed for the two theorems.

**No word is the best one.** Four rows of Theorem 1 form a circle: THH beats HHT with probability $3/4$, HHT beats
HTT with probability $2/3$, HTT beats TTH with probability $3/4$, and TTH beats THH with probability $2/3$. Whatever
the first player chooses, the second player has a better word: the game has no best word.

**The rule needs the reversed letter.** Putting $s_2$ itself in front of $s_1 s_2$ gives no advantage. For HHH it
gives HHH again, which is not allowed. For HHT, HTH and HTT it gives HHH, THT and THT, and the table shows
$b = 1/2$ in the three cases. The four other words follow by Lemma 2.

**Equal chances.** The source works out one game with a tree of probabilities, HTT against THT, and finds $1/2$.
It is a row of the table above.

**How long the game lasts.** In the proof of the Proposition, $U$ is the sum of the probabilities $u_n$ that the
game is still undecided after $n$ tosses, over all $n \ge 0$. For a reader who knows expectations: this sum is
the mean number of tosses of the game, because the game lasts more than $n$ tosses exactly when it is undecided
after $n$ tosses. The proof gives $U = 2 c(A, A) a + 2 c(B, A) b$. For the first four rows of Theorem 1 this is
7, $13/2$, 6 and $16/3$ tosses.

**Checked by computation only.** The two facts of this paragraph are computed by the script and are not proved in
this file. With words of two letters the second player has no such rule: against HT, each of the three answers
wins with probability at most $1/2$. And the coin must be fair: with a coin that shows heads two times out of
three, THH beats HHH with probability $19/27$, not $7/8$.

## Numerical check

[`scripts/verify.py`](scripts/verify.py) computes the proportions $a_n$, $b_n$, $u_n$ and the probabilities $a$,
$b$ for the 56 ordered pairs of patterns, by three routes that do not use the proof. It searches every word of
length 16 for the two patterns, letter by letter. It computes the exact values of $a_n$, $b_n$, $u_n$ up to
$n = 240$ with fractions, which encloses each probability between $a_n$ and $1 - b_n$, two numbers less than
$10^{-9}$ apart. And it solves, with fractions, the equations that give the probability of reaching one pattern
before the other from each pair of last letters. With these numbers it checks the table of Theorem 1, the two
facts and the
four lemmas, every claim and every recurrence of the four cases, the counting identity of Lemma 4 (also by listing
the words), Conway's rule, the table of the 28 games and Theorem 2. It also plays 40000 games for each row with a
random generator. Its last checks are controls that must fail: words of length 2, the rule without the reversed
letter, a table with a wrong entry, a coin that is not fair, and Lemma 4 without its overlap terms. It is a check,
not a proof: the proof is the text above.

## Prior art

Checked on 2026-12-14.

- The source is the Wikipedia article [Penney's game](https://en.wikipedia.org/wiki/Penney%27s_game), in the
  revision linked at the top. It gives the table and the rule without a proof. It gives an intuitive explanation,
  and a method (a tree of probabilities, reduced by hand) that it applies to one game, HTT against THT, with the
  result $1/2$; the four cases of the proof of Theorem 1 above follow the same idea of sorting the games by their
  first tosses. It names Walter Penney as the inventor of the game (*Journal of Recreational Mathematics*, October
  1969, p. 241).
- Conway's rule. The article lists in its references Y. Nishiyama and S. Humble,
  ["Winning Odds"](https://plus.maths.org/content/os/issue55/features/nishiyama/index), *Plus Magazine*, issue 55,
  2010. That page was read for this write-up. It describes Conway's leading numbers and the formula for the odds
  of the second player, $(AA - AB)/(BB - BA)$, with the example HHH against THH (leading numbers 7, 0, 4, 3, odds
  7 to 1), and it gives the probabilities $7/8$, $3/4$ and $2/3$ of the first three rows. It works out the rows
  HHH and HHT directly, with the arguments used above for these two cases (the toss before the first HHH; a first
  T that lets THH come before HHT), and it states Conway's rule without a proof. It also says, without a proof,
  that its table 2 gives the odds of every match of two words of length 3, computed with Conway's rule, and that
  taking the best odds for the second player gives its table 1, whose answers, it says, all follow the rule of
  the source: this is the content of Theorem 2, apart from the fact that the best answer is the only one. The two
  tables are images and were not read. The leading numbers of this file are the same; the Proposition is that
  formula for length 3.
- L. J. Guibas and A. M. Odlyzko, "String overlaps, pattern matching, and nontransitive games", *Journal of
  Combinatorial Theory, Series A*, volume 30, issue 2, 1981, pp. 183-208,
  [doi:10.1016/0097-3165(81)90005-4](https://doi.org/10.1016/0097-3165%2881%2990005-4). The article cites it for
  the best answers of the second player at every length at least 3 (pp. 195-200). The paper could not be opened for
  this write-up (three addresses were tried); it is cited as the article cites it. The link was checked: the
  record of this DOI at Crossref has this title, these authors, this journal and these pages.
- J. A. Csirik, "Optimal strategy for the first player in the Penney ante game", *Combinatorics, Probability and
  Computing*, volume 1, issue 4, 1992, pp. 311-321,
  [doi:10.1017/S0963548300000365](https://doi.org/10.1017/S0963548300000365), cited by the article for the first
  player's best choice at length 4 or more and for the fact that the two answers $\mathrm{H} s_1 \dots s_{k-1}$
  and $\mathrm{T} s_1 \dots s_{k-1}$ are never equally good. Not opened; the link was checked in the same way.
- The argument of Lemma 4 (follow an undecided game by one of the patterns, and sort the words by the toss at
  which the game was decided) is the classical way to such identities. A version with generating functions is in
  R. L. Graham, D. E. Knuth and O. Patashnik, *Concrete Mathematics*, section 8.4; the book was not opened for
  this write-up, and the reference is given from memory.
- Formal proofs. No formal proof of this result was found. What was searched, on 2026-12-14: the names of the
  declarations of Lean 4 and Mathlib, through [Loogle](https://loogle.lean-lang.org/), for "Penney" (no
  declaration); the lists of entries of the Isabelle
  [Archive of Formal Proofs](https://www.isa-afp.org/topics/) under "Probability theory" (35 entries), "Games and
  economics" (23) and "Combinatorics" (57), for "Penney", "coin" and "toss" (no entry); and one web search for a
  formalization of Penney's game in Lean, Isabelle or Coq (nothing found). Other libraries and the rest of the
  archive were not searched.

The result is classical and no priority is claimed. The proofs above were written for this file; they prove the
case of length 3 and nothing about longer sequences.
