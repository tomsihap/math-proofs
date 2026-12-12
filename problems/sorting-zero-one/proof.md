# The zero-one principle for sorting networks

**English** · [Français](proof.fr.md)

## Statement

The Wikipedia article [Sorting network](https://en.wikipedia.org/wiki/Sorting_network), in its section "Zero-one
principle", states the result as follows
([revision of 15 August 2026](https://en.wikipedia.org/w/index.php?title=Sorting_network&oldid=1369584670)):

> The zero-one principle states that, if a sorting network can correctly sort all $2^n$ sequences of zeros and ones,
> then it is also valid for arbitrary ordered inputs.

This is a classical result, with a classical proof. Nothing here is new: this file is a complete write-up of that
proof, and the sources are credited in the last section.

In the sentence of the source, "sorting network" stands for a network of comparators on $n$ wires of which it is
not yet known whether it sorts, and "valid for arbitrary ordered inputs" means that it sorts every list of $n$
values that can be compared with one another, whether or not some values are equal. With the definitions of the
next section, the precise statement proved here is the following.

**Theorem (zero-one principle).** Let $N$ be a comparator network on $n$ wires. The following two properties are
equivalent.

- (a) $N$ sorts each of the $2^n$ inputs whose values are zeros and ones.
- (b) $N$ sorts every input: for every totally ordered set $S$, every list of $n$ elements of $S$, with or without
  repeated values, comes out sorted.

That (a) implies (b) is the sentence of the source. That (b) implies (a) is its converse, and it is immediate.

**Corollary.** Properties (a) and (b) are also equivalent to:

- (c) $N$ sorts each of the $n!$ arrangements of the integers $1, 2, \dots, n$.

## Setting

**Totally ordered set.** A totally ordered set is a set $S$ with a relation $\le$ such that, for all $x$, $y$, $z$
in $S$:

- $x \le x$;
- if $x \le y$ and $y \le x$, then $x = y$;
- if $x \le y$ and $y \le z$, then $x \le z$;
- $x \le y$ or $y \le x$ (any two elements can be compared).

The integers, the real numbers and the words in dictionary order are totally ordered sets. So is the set
$\lbrace 0, 1 \rbrace$ with $0 \le 0$, $0 \le 1$ and $1 \le 1$. Write $x < y$, or $y > x$, when $x \le y$ and
$x \ne y$.

**Fact O.** For $x$, $y$ in $S$, saying that $x \le y$ is false is the same as saying that $x > y$.

*Proof.* If $x \le y$ is false, then $y \le x$ because any two elements can be compared. Also $x \ne y$: if $x$
and $y$ were equal, $x \le y$ would be $x \le x$, which is true. So $y < x$. Conversely, if $y < x$, then
$y \le x$ and $x \ne y$; if $x \le y$ were true, the second rule would give $x = y$. So $x \le y$ is false.
$\blacksquare$

**Minimum and maximum.** For $x$, $y$ in $S$, put $\min(x, y) = x$ and $\max(x, y) = y$ if $x \le y$; otherwise put
$\min(x, y) = y$ and $\max(x, y) = x$.

**Fact M.** If $u \le v$, then $\min(u, v) = \min(v, u) = u$ and $\max(u, v) = \max(v, u) = v$.

*Proof.* The definition gives $\min(u, v) = u$ and $\max(u, v) = v$ at once. For $\min(v, u)$ and $\max(v, u)$ there
are two cases. If $v \le u$, then $u = v$ by the second rule, and the definition gives $\min(v, u) = v = u$ and
$\max(v, u) = u = v$. If $v \le u$ is false, the definition gives $\min(v, u) = u$ and $\max(v, u) = v$.
$\blacksquare$

**Inputs.** Fix an integer $n \ge 1$, the number of wires. The wires are numbered $0, 1, \dots, n-1$. An input with
values in $S$ is a list $a = (a_0, a_1, \dots, a_{n-1})$ of elements of $S$: the wire $k$ carries the value $a_k$.
The same value may appear on several wires. There are $2^n$ inputs with values in $\lbrace 0, 1 \rbrace$, since
each of the $n$ wires carries 0 or 1.

**Comparator.** A comparator is a pair $(i, j)$ of wire numbers with $0 \le i < j \le n-1$. It turns an input $a$
into the list $a'$ given by

$$a'_i = \min(a_i, a_j), \qquad a'_j = \max(a_i, a_j),$$

and $a'_k = a_k$ for every other wire $k$. In words: it looks at the values of the wires $i$ and $j$ and exchanges
them when they are in the wrong order.

**Comparator network.** A comparator network on $n$ wires is a finite list of comparators $C_1, C_2, \dots, C_m$,
with $m \ge 0$. For an input $a$, the output $N(a)$ is the list obtained from $a$ by applying $C_1$, then $C_2$, and
so on up to $C_m$. With $m = 0$, $N(a) = a$. A network is a list of pairs of wire numbers and nothing else: the
same network takes inputs with values in any totally ordered set.

**Sorted.** A list $b = (b_0, \dots, b_{n-1})$ is sorted if $b_k \le b_{k+1}$ for every $k$ with $0 \le k \le n-2$.
The network $N$ sorts the input $a$ if $N(a)$ is sorted. By Lemma 1 below, $N(a)$ always carries the values of
$a$, each on as many wires as in $a$. So to say that $N$ sorts $a$ is to say that $N(a)$ is the list $a$ put in order, from the
smallest value to the largest, which is what "correctly sort" means in the source.

**Monotone map.** Let $S$ and $T$ be totally ordered sets. A map $f$ from $S$ to $T$ is monotone if $x \le y$
implies $f(x) \le f(y)$. It may send different elements to the same element. For an input $a$ with values in $S$,
write $f(a) = (f(a_0), \dots, f(a_{n-1}))$: it is an input with values in $T$.

**Threshold.** For an element $t$ of $S$, the threshold map $f_t$ from $S$ to $\lbrace 0, 1 \rbrace$ is defined by
$f_t(x) = 0$ if $x \le t$, and $f_t(x) = 1$ otherwise, that is, by Fact O, if $x > t$. It replaces every value by
the answer to the question "is it greater than $t$?": 1 for yes, 0 for no.

## Lemmas

**Lemma 1 (a network only moves values).** For every comparator network $N$ on $n$ wires and every input $a$, there
is a permutation $\pi$ of the wire numbers $0, \dots, n-1$ such that $N(a) _k = a _{\pi(k)}$ for every wire $k$.

*Proof.* For one comparator $(i, j)$ and an input $a$: if $a_i \le a_j$, the output is $a$ itself, and $\pi$ is the
identity. Otherwise the output $a'$ has $a'_i = a_j$, $a'_j = a_i$ and $a'_k = a_k$ elsewhere, and $\pi$ is the
permutation that exchanges $i$ and $j$.

For a network $C_1, \dots, C_m$, by induction on $m$. For $m = 0$, $N(a) = a$ and $\pi$ is the identity. For
$m \ge 1$, let $N'$ be the network $C_1, \dots, C_{m-1}$ and $b = N'(a)$. By induction there is a permutation $\pi$
with $b_k = a _{\pi(k)}$ for every $k$, and by the case of one comparator there is a permutation $\rho$ with
$N(a) _k = C_m(b) _k = b _{\rho(k)}$ for every $k$. Then $N(a) _k = a _{\pi(\rho(k))}$, and the map that sends $k$ to
$\pi(\rho(k))$ is a permutation. $\blacksquare$

**Lemma 2 (a comparator and a monotone map).** Let $f$ be a monotone map from $S$ to $T$. For all $x$, $y$ in $S$,

$$f(\min(x, y)) = \min(f(x), f(y)), \qquad f(\max(x, y)) = \max(f(x), f(y)).$$

*Proof.* If $x \le y$, put $u = x$ and $v = y$. Otherwise $y \le x$, because any two elements can be compared; put
$u = y$ and $v = x$. In both cases $u \le v$, and the pair $(x, y)$ is $(u, v)$ or $(v, u)$. By Fact M,
$\min(x, y) = u$ and $\max(x, y) = v$.

Since $f$ is monotone, $f(u) \le f(v)$, and the pair $(f(x), f(y))$ is $(f(u), f(v))$ or $(f(v), f(u))$. By Fact M
in $T$, $\min(f(x), f(y)) = f(u)$ and $\max(f(x), f(y)) = f(v)$.

Hence $f(\min(x, y)) = f(u) = \min(f(x), f(y))$ and $f(\max(x, y)) = f(v) = \max(f(x), f(y))$. $\blacksquare$

**Lemma 3 (a network and a monotone map).** Let $f$ be a monotone map from $S$ to $T$, let $N$ be a comparator
network on $n$ wires and let $a$ be an input with values in $S$. Then

$$N(f(a)) = f(N(a)).$$

In words: replacing every value by its image and then running the network gives the same list as running the
network and then replacing every value by its image.

*Proof.* First for one comparator $C = (i, j)$: the claim is $C(f(a)) = f(C(a))$. On the wire $i$, by Lemma 2,

$$C(f(a))_i = \min(f(a_i), f(a_j)) = f(\min(a_i, a_j)) = f(C(a)_i).$$

On the wire $j$, in the same way, $C(f(a))_j = \max(f(a_i), f(a_j)) = f(\max(a_i, a_j)) = f(C(a)_j)$. On every other
wire $k$, both lists carry $f(a_k)$.

Now for a network $C_1, \dots, C_m$, by induction on $m$. For $m = 0$, both sides are $f(a)$. For $m \ge 1$, let
$N'$ be the network $C_1, \dots, C_{m-1}$, so that $N(c) = C_m(N'(c))$ for every input $c$. Then

$$N(f(a)) = C_m(N'(f(a))) = C_m(f(N'(a))) = f(C_m(N'(a))) = f(N(a)).$$

The second equality is the induction hypothesis, and the third is the case of one comparator, applied to the
input $N'(a)$. $\blacksquare$

**Lemma 4 (a threshold map is monotone).** For every $t$ in $S$, the map $f_t$ is monotone.

*Proof.* Let $x \le y$ in $S$. If $x \le t$, then $f_t(x) = 0$, and $0 \le f_t(y)$ whether $f_t(y)$ is 0 or 1. If
$x \le t$ is false, then $f_t(x) = 1$. In that case $y \le t$ is false too: otherwise $x \le y$ and $y \le t$ would
give $x \le t$ by the third rule. So $f_t(y) = 1$, and $f_t(x) \le f_t(y)$. $\blacksquare$

## Proof of the Theorem

**Proposition (from an input that fails to zeros and ones that fail).** Let $N$ be a comparator network on $n$
wires, $a$ an input with values in a totally ordered set $S$, and $b = N(a)$. Suppose that $b_k > b_{k+1}$ for some
$k$ with $0 \le k \le n-2$. Put $t = b_{k+1}$. Then $f_t(a)$ is an input of zeros and ones, and its output
$N(f_t(a))$ carries 1 on the wire $k$ and 0 on the wire $k+1$. In particular $N$ does not sort $f_t(a)$.

*Proof.* The map $f_t$ is monotone by Lemma 4, so Lemma 3 gives $N(f_t(a)) = f_t(b)$. On the wire $k+1$ this list
carries $f_t(b_{k+1}) = 0$, because $b_{k+1} \le t$: indeed $t = b_{k+1}$ and $b_{k+1} \le b_{k+1}$. On the wire $k$
it carries $f_t(b_k) = 1$, because $b_k > b_{k+1} = t$, which by Fact O says that $b_k \le t$ is false. Since
$1 \le 0$ is false, the list $N(f_t(a))$ is not sorted. $\blacksquare$

**Proof that (a) implies (b).** Suppose that $N$ sorts every input of zeros and ones. Let $S$ be a totally ordered
set and $a$ an input with values in $S$, and put $b = N(a)$. Suppose that $b$ is not sorted. By the definition of
"sorted", there is a $k$ with $0 \le k \le n-2$ for which $b_k \le b_{k+1}$ is false, that is, $b_k > b_{k+1}$ by
Fact O. The Proposition then gives an input of zeros and ones that $N$ does not sort, against the assumption. So
$b$ is sorted. $\blacksquare$

**Proof that (b) implies (a).** The set $\lbrace 0, 1 \rbrace$ is a totally ordered set, so (a) is the case
$S = \lbrace 0, 1 \rbrace$ of (b). $\blacksquare$

## Proof of the Corollary

An arrangement of $1, 2, \dots, n$ is an input in which each of these integers appears on exactly one wire. There
are $n!$ of them.

**(b) implies (c).** An arrangement is an input with values in the integers, a totally ordered set.

**(c) implies (a).** Suppose that $N$ sorts every arrangement, and let $a$ be an input of zeros and ones. Let $z$ be
the number of wires on which $a$ carries 0, so $0 \le z \le n$. Build an arrangement $p$ as follows: the wires where
$a$ carries 0, taken in increasing order of their numbers, receive $1, 2, \dots, z$; the wires where $a$ carries 1,
taken in increasing order of their numbers, receive $z+1, \dots, n$. Then $p_w \le z$ on the wires $w$ where
$a_w = 0$, and $p_w > z$ on the wires where $a_w = 1$. With the threshold map $f_z$ on the integers, this says
$f_z(p_w) = a_w$ for every wire $w$, that is, $f_z(p) = a$.

By (c), the list $c = N(p)$ is sorted: $c_k \le c_{k+1}$ for every $k$. The map $f_z$ is monotone by Lemma 4, so
$f_z(c_k) \le f_z(c_{k+1})$ for every $k$: the list $f_z(c)$ is sorted. By Lemma 3,

$$N(a) = N(f_z(p)) = f_z(N(p)) = f_z(c).$$

So $N$ sorts $a$.

**(a) implies (b)** is the Theorem. The three properties are therefore equivalent. $\blacksquare$

## The example

Take $n = 4$ and the network $E_5$ made of the five comparators

$$(0, 1), \quad (2, 3), \quad (0, 2), \quad (1, 3), \quad (1, 2),$$

and let $E_4$ be the same network without its last comparator $(1, 2)$. All the numbers of this section are
computed by [`scripts/verify.py`](scripts/verify.py).

**The 16 inputs of zeros and ones.** Lists are written without commas: 0110 is the input $(0, 1, 1, 0)$.

| Input | Output of $E_5$ | Output of $E_4$ |
|---|---|---|
| 0000 | 0000 | 0000 |
| 0001 | 0001 | 0001 |
| 0010 | 0001 | 0001 |
| 0011 | 0011 | 0011 |
| 0100 | 0001 | 0001 |
| 0101 | 0011 | 0101, not sorted |
| 0110 | 0011 | 0101, not sorted |
| 0111 | 0111 | 0111 |
| 1000 | 0001 | 0001 |
| 1001 | 0011 | 0101, not sorted |
| 1010 | 0011 | 0101, not sorted |
| 1011 | 0111 | 0111 |
| 1100 | 0011 | 0011 |
| 1101 | 0111 | 0111 |
| 1110 | 0111 | 0111 |
| 1111 | 1111 | 1111 |

**The network $E_5$.** It sorts the 16 inputs of zeros and ones. By the Theorem it sorts every input. The script
confirms it on the 24 arrangements of 1, 2, 3, 4 and on the 256 inputs with values in 1, 2, 3, 4.

**The network $E_4$.** It does not sort the input $a = (3, 1, 4, 2)$: the output is $b = (1, 3, 2, 4)$, with
$b_1 = 3 > b_2 = 2$. The Proposition, with $k = 1$ and $t = b_2 = 2$, replaces each value $x$ by 1 if $x > 2$ and by
0 otherwise. The input becomes $f_2(a) = (1, 0, 1, 0)$, and its output is $(0, 1, 0, 1)$, with 1 on the wire 1 and
0 on the wire 2: an input of zeros and ones that $E_4$ does not sort. Lemma 3 can be read at every stage of the
network: each list of the right column is the list of the middle column passed through $f_2$.

| Stage | Values | After the threshold $x > 2$ |
|---|---|---|
| input | 3, 1, 4, 2 | 1, 0, 1, 0 |
| after $(0, 1)$ | 1, 3, 4, 2 | 0, 1, 1, 0 |
| after $(2, 3)$ | 1, 3, 2, 4 | 0, 1, 0, 1 |
| after $(0, 2)$ | 1, 3, 2, 4 | 0, 1, 0, 1 |
| after $(1, 3)$ | 1, 3, 2, 4 | 0, 1, 0, 1 |

The fifth comparator $(1, 2)$ of $E_5$ turns these two lists into $(1, 2, 3, 4)$ and $(0, 0, 1, 1)$.

In all, $E_4$ fails on 4 of the 16 inputs of zeros and ones (0101, 0110, 1001 and 1010), on 16 of the 24
arrangements of 1, 2, 3, 4, and on 104 of the 256 inputs with values in 1, 2, 3, 4. For all these inputs, an
output of $E_4$ that is not sorted is out of order between the wires 1 and 2 only.

## Remarks

These remarks are not needed for the Theorem or the Corollary.

**How many tests.** The source compares the $2^n$ inputs of zeros and ones with the $n!$ arrangements, and says
that $2^n$ is smaller than $n!$ for all $n \ge 4$. Indeed $2^4 = 16 < 24 = 4!$, and if $2^n < n!$ for some
$n \ge 4$, then $2^{n+1} = 2 \cdot 2^n < 2 \cdot n! \le (n+1) \cdot n! = (n+1)!$. For $n = 1, 2, 3$ it is the other
way round: 2, 4, 8 against 1, 2, 6. For $n = 8$ the two numbers are 256 and 40320.

**Comparators are what makes it work.** The proof uses one property of the comparator, Lemma 2. A gate without
that property need not obey the principle. For instance, with integer values, a gate that exchanges the values
$x$ of the wire $i$ and $y$ of the wire $j$ only when $x = y + 1$ acts on zeros and ones exactly as a comparator
does. The network $E_5$
built with such gates sorts the 16 inputs of zeros and ones, and leaves $(3, 1, 4, 2)$ as it is.

**The choice of the threshold matters.** In the Proposition the threshold is the smaller of the two values that
are out of order. For $E_4$ and $a = (3, 1, 4, 2)$, the threshold at the larger one, $t = b_1 = 3$, gives the input
$(0, 0, 1, 0)$, which $E_4$ sorts.

**Fewer zeros and ones are not enough.** $E_4$ sorts the 10 inputs of zeros and ones that do not have exactly two
ones, and it is not a sorting network.

## Numerical check

[`scripts/verify.py`](scripts/verify.py) checks the four lemmas, the Proposition, the Theorem and the Corollary by
computation, and prints the numbers of the example. For $n \le 4$ it covers every comparator network, of any
length, against every input with values in 0, 1, 2, 3: it builds all the behaviours such a network can have
(1, 2, 11 and 261 of them for $n = 1, 2, 3, 4$), and for each $n$ exactly one of them sorts. For $n = 5$ it builds
the 43337 behaviours on inputs of zeros and ones and tests one network for each. For 5 to 10 wires it tests sorting
networks, and the same networks with one comparator removed. Its last checks are the controls quoted in the
remarks. It is a check, not a proof: the proof is the text above.

## Prior art

Checked on 2026-12-12.

- The source is the Wikipedia article [Sorting network](https://en.wikipedia.org/wiki/Sorting_network), section
  "Zero-one principle". It gives a sketch of the proof with the same two ingredients as here: a comparator can be
  exchanged with a monotone map (Lemma 2, then Lemma 3 by induction), and a threshold map turns an input that is
  not sorted into zeros and ones that are not sorted. The sketch takes two values that the network leaves in the
  wrong order and thresholds at the smaller one; the Proposition above does the same with two neighbouring wires of
  the output.
- For this section the article cites T. H. Cormen, C. E. Leiserson and R. L. Rivest, *Introduction to Algorithms*,
  1st edition, MIT Press and McGraw-Hill, 1990, pp. 640-641.
- For sorting networks in general the article cites D. E. Knuth, *The Art of Computer Programming, Volume 3:
  Sorting and Searching*, 2nd edition, Addison-Wesley, 1997, Section 5.3.4, "Networks for Sorting", pp. 219-247.

Neither book was opened for this write-up: the two references are given as the article gives them. The result is
classical and no priority is claimed. The statement about the $n!$ arrangements (the Corollary) is implicit in the
source, which presents the $2^n$ inputs of zeros and ones as a replacement for the test of all arrangements.
