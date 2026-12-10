# A307804: column recurrence and production matrix

**English** · [Français](proof.fr.md)

This is a written proof of the two statements conjectured by Mikhail Kurkov on [OEIS A307804](https://oeis.org/A307804),
in the generality of the Lean statement used by [lefttosolve.com](https://lefttosolve.com/p/oeis-a307804): an arbitrary
rational sequence $b$ with $b(1) = 1$, then the graph specialisation.

**This is a known result, not a new one.** See [Provenance](#provenance) for the earlier proofs and for what this
write-up owes to them.

## Setting

All series are formal power series in $x$ over $\mathbb{Q}$. Let $b(1), b(2), \dots$ be rational numbers with $b(1) = 1$, and

$$F(x) = \sum_{n \ge 1} b(n) \frac{x^n}{n!} = x + b(2)\frac{x^2}{2} + \cdots$$

For a series $P$, write $e_n(P) = n! [x^n] P$ for its $n$-th exponential coefficient, so that $e_n(F) = b(n)$ for
$n \ge 1$ and $e_0(F) = 0$. Three standard facts are used throughout:

- **(E1)** $e_n(P') = e_{n+1}(P)$.
- **(E2)** $e_n(PQ) = \sum_{i=0}^{n} \binom{n}{i} e_i(P) e_{n-i}(Q)$.
- **(E3)** $e_n(xP') = n e_n(P)$.

Since $F$ has zero constant term and linear coefficient $1$:

- **(E4)** $[x^n] F^k = 0$ for $n < k$, and $[x^k] F^k = 1$.

### Definitions

The triangle $T$ is defined by recurrence, not by a generating function:

$$T(0,k) = [k = 0], \qquad T(n+1, 0) = 0, \qquad T(n+1, k+1) = \sum_{i=0}^{n} \binom{n}{i} b(i+1) T(n-i, k).$$

The auxiliary sequence $c$ is

$$c(0) = 0, \qquad c(n) = n b(n+1) - \sum_{j=1}^{n-1} \binom{n+1}{j+1} b(n-j+1) c(j) \quad (n \ge 1).$$

Because $F(0) = 0$ and $F'(0) = 1$, the series $F$ has a unique compositional inverse $\bar F$, with
$\bar F(F(x)) = F(\bar F(x)) = x$. Put

$$R = F' \circ \bar F, \qquad d(n) = e_n(R).$$

By the formula $E_n^{(-1)} = D^n_{x=0} f'(f^{(-1)}(x))$ of [OEIS A356145](https://oeis.org/A356145), $d(n)$ is the
inverse refined Eulerian polynomial $E_n^{(-1)}$ evaluated at $a_k = b(k+1)$, which is how the OEIS entry phrases it.

## Theorem

Let $b$ be a rational sequence with $b(1) = 1$. Then:

- **(a)** $T(n,n) = 1$ for all $n \ge 0$.
- **(b)** For $0 < k < n$:
  $$T(n,k) = \frac{1}{n-k} \sum_{j=2}^{n-k+1} c(j-1) \binom{n}{j} T(n-j+1, k).$$
- **(c)** For all $n, k \ge 0$:
  $$T(n+1, k+1) = \sum_{j=k}^{n} \binom{j}{k} d(j-k) T(n, j).$$

In (b) the $k$-th column is computed from itself alone. Statement (c) says that $T$ has production matrix
$P(j, m) = \binom{j}{m-1} d(j-m+1)$ for $m \ge 1$ and $P(j,0) = 0$, in the sense $T(n+1, m) = \sum_j T(n,j) P(j,m)$.
The OEIS entry writes the same matrix as $\binom{n}{k} d(n-k)$ "starting from the first row", that is with the column
index shifted by one.

The hypothesis $b(1) = 1$ is used in three places: in (E4), hence in (a); in Lemma 2; and for the existence of
$\bar F$, hence of $d$.

## Proof

### Lemma 1 (the triangle is the exponential Riordan array of $F$)

Let $C_k = F^k / k!$. Then $T(n,k) = e_n(C_k)$ for all $n, k \ge 0$.

*Proof.* Induction on $k$. For $k = 0$, $C_0 = 1$ and $e_n(1) = [n = 0] = T(n, 0)$.

Assume the claim for $k$. Differentiating, $C_{k+1}' = F' F^k / k! = F' C_k$. For $n = 0$, $e_0(C_{k+1}) = 0 = T(0, k+1)$
by (E4). For $n + 1$, using (E1), (E2), $e_i(F') = b(i+1)$ and the induction hypothesis:

$$e_{n+1}(C_{k+1}) = e_n(F' C_k) = \sum_{i=0}^{n} \binom{n}{i} b(i+1) T(n-i, k) = T(n+1, k+1). \qquad \blacksquare$$

**Corollary.** By (E4), $T(n,k) = 0$ for $n < k$, and $T(n,n) = n! [x^n] F^n / n! = 1$. This is **(a)**.

### Lemma 2 (the meaning of $c$)

Let $G = \sum_{i \ge 1} c(i-1) \frac{x^i}{i!}$, so $e_0(G) = 0$ and $e_i(G) = c(i-1)$ for $i \ge 1$. Then

$$G F' = x F' - F.$$

*Proof.* Compare $e_m$ of both sides. For $m = 0$ both are $0$. For $m = n + 1$, the right side is
$(n+1) b(n+1) - b(n+1) = n b(n+1)$ by (E3). By (E2), the left side is

$$\sum_{i=1}^{n+1} \binom{n+1}{i} c(i-1) b(n+2-i) = \sum_{j=0}^{n} \binom{n+1}{j+1} b(n-j+1) c(j).$$

The $j = 0$ term vanishes because $c(0) = 0$. If $n = 0$ nothing is left, and $n b(n+1) = 0$ as well. If $n \ge 1$, the
$j = n$ term equals $b(1) c(n) = c(n)$, which is where this lemma uses $b(1) = 1$, and the remaining terms
$1 \le j \le n-1$ sum to $n b(n+1) - c(n)$ by the definition of $c$. The total is $n b(n+1)$. $\blacksquare$

In other words $G = x - F/F'$: the recurrence defining $c$ is this identity read coefficient by coefficient.

### Proof of (b)

Let $k \ge 1$. From $C_k' = F' C_{k-1}$ and $k C_k = F C_{k-1}$, then Lemma 2:

$$x C_k' - k C_k = (x F' - F) C_{k-1} = G F' C_{k-1} = G C_k'.$$

Take $e_n$. The left side gives $(n - k) T(n,k)$ by (E3) and Lemma 1. On the right, (E2), (E1) and Lemma 1 give

$$e_n(G C_k') = \sum_{j=0}^{n} \binom{n}{j} e_j(G) T(n-j+1, k).$$

The terms $j = 0$ and $j = 1$ vanish since $e_0(G) = 0$ and $e_1(G) = c(0) = 0$. The terms with $n - j + 1 < k$, that is
$j > n - k + 1$, vanish by the Corollary. Hence, for all $n, k \ge 1$,

$$(n - k) T(n,k) = \sum_{j=2}^{n-k+1} c(j-1) \binom{n}{j} T(n-j+1, k),$$

and dividing by $n - k \ne 0$ gives (b). $\blacksquare$

### Proof of (c)

Composition satisfies $(f \circ g) \circ h = f \circ (g \circ h)$ whenever $g$ and $h$ have zero constant term. With
$f = F'$, $g = \bar F$ and $h = F$ this gives $R \circ F = F' \circ (\bar F \circ F) = F'$. Writing
$R = \sum_{m \ge 0} \frac{d(m)}{m!} x^m$, this reads $F' = \sum_{m \ge 0} \frac{d(m)}{m!} F^m$. By (E4) the term $F^m$
has no coefficient below degree $m$, so each coefficient of this sum involves finitely many terms. The same holds after
multiplying every term by $F^k/k!$, and the product can be taken term by term. Therefore

$$C_{k+1}' = F' \frac{F^k}{k!} = \sum_{m \ge 0} \frac{d(m)}{m! k!} F^{m+k} = \sum_{m \ge 0} \binom{m+k}{k} d(m) C_{m+k} = \sum_{j \ge k} \binom{j}{k} d(j-k) C_j.$$

Take $e_n$, term by term, which is legitimate because only finitely many terms have a coefficient in degree $n$. By
(E1) and Lemma 1 the left side is $T(n+1, k+1)$. On the right, $e_n(C_j) = T(n,j)$ vanishes for $j > n$, so only
$k \le j \le n$ contribute:

$$T(n+1, k+1) = \sum_{j=k}^{n} \binom{j}{k} d(j-k) T(n,j).$$

For $k > n$ the sum is empty and the left side is $0$ by the Corollary, so (c) holds for all $n, k \ge 0$. $\blacksquare$

## Graph specialisation

A *2-regular digraph* on $n$ labelled nodes, with loops and multiple arcs allowed, is an $n \times n$ matrix with entries
in $\lbrace 0, 1, 2 \rbrace$ whose rows and columns all sum to $2$ (entry $(i,j)$ is the number of arcs $i \to j$). It
is *connected* when the underlying undirected graph is. The Lean statement uses the equivalent cut condition: every
nonempty proper subset $A$ of the nodes has an arc, in one direction or the other, between $A$ and its complement.
Let $b(n)$ be the number of connected ones, for $n \ge 1$.

- $b(1) = 1$: the only $1 \times 1$ matrix with row and column sum $2$ is $(2)$, and it is connected, vacuously for the
  cut condition since one node has no nonempty proper subset.
- So the Theorem applies to this $b$, which is the second half of the Lean statement. There, the entry
  `graphEntry n k` is defined as $e_n(F^k/k!)$, which is $T(n,k)$ by Lemma 1.

**Proposition (combinatorial meaning).** With this $b$, $T(n,k)$ is the number of 2-regular digraphs on $n$ labelled
nodes with exactly $k$ connected components. This is A307804.

*Proof.* Let $N(n,k)$ be that number. Clearly $N(0,k) = [k=0]$ and $N(n+1, 0) = 0$. Take a digraph on the nodes
$1, \dots, n+1$ with $k+1$ components. It gives a set $S$ of $i$ other nodes lying in the component of node $n+1$
($\binom{n}{i}$ choices), a digraph on $S$ and node $n+1$, and a digraph on the remaining $n-i$ nodes. There are no arcs
between different components, so every row and column sum is attained inside a component: both pieces are 2-regular,
the first is connected, and the second has $k$ components. Conversely, given $S$, a connected 2-regular digraph on $S$
and node $n+1$, and a 2-regular digraph with $k$ components on the other nodes, their disjoint union is 2-regular, the
first piece is exactly the component of node $n+1$, and there are $k+1$ components. The two constructions are inverse
to each other. Relabelling the nodes of each piece in increasing order shows there are $b(i+1)$ choices for the first
and $N(n-i,k)$ for the second. Hence $N$ satisfies the recurrence that defines $T$. $\blacksquare$

This Proposition is the exponential formula (Gilbert 1956, cited in the OEIS entry). It is not part of the Lean target.

## What is checked by computation

[`scripts/verify.py`](scripts/verify.py) checks, in exact rational arithmetic, for 8 random rational sequences with
$b(1)=1$ and all rows up to $n = 12$: Lemma 1, Lemma 2, $R \circ F = F'$ (with $R$ computed from the inverse series, as
in the Lean definition) and (a), (b), (c). It also checks $d(n)$ against the closed form
$(n-1)! [x^{n-1}] F''(x) (x/F(x))^n$ given in A356145, the Proposition by brute-force enumeration for $n \le 6$, the
first 10 rows of A307804, and (a), (b), (c) for the graph sequence on rows up to $n = 16$. For $n \ge 7$ the graph
sequence is derived from the total counts by the exponential formula, not counted directly. Three negative controls
confirm that the checks detect a false statement. Computation supports the proof but is not part of it.

## Correspondence with the Lean statement

| Lean (`statements/oeis-a307804.lean`) | Here |
|---|---|
| `table b n k` | $T(n,k)$ |
| `aux b n` | $c(n)$ |
| `F b`, `col b k`, `ec P n` | $F$, $C_k$, $e_n(P)$ |
| `rate b hb`, `inverseEuler b hb n` | $R$, $d(n)$ |
| `connectedCount n` | $b(n)$ of the graph specialisation, and $0$ at $n=0$ |
| `graphEntry n k` | $e_n(C_k)$ with that $b$ |

The Lean definitions ignore $b(0)$, as this write-up does. In Mathlib, `PowerSeries.subst a f` is the composition
$f \circ a$ and `substInvOfIsUnit` is the compositional inverse, which is two-sided here because the linear coefficient
of $F$ is a unit. So `rate` is $F' \circ \bar F$. This reading of the two Mathlib names was not compiled here; it is
the one the merged Lean proof relies on (`subst_substInvOfIsUnit_left`).

## Provenance

- The statements are conjectures of Mikhail Kurkov (OEIS A307804, 22 March 2025), marked true by him on 17 April 2026.
- (b) was proved by Marco Mantovanelli on [MathOverflow](https://mathoverflow.net/a/510377) (17 April 2026), by the
  same identity $G F' = xF' - F$ used here.
- (c) follows from the Sheffer calculus outlined by Tom Copeland on [MathOverflow](https://mathoverflow.net/a/490571)
  (5 April 2025). It is also the classical production matrix of an exponential Riordan array.
- A complete Lean 4 proof of the exact statement was merged in `lefttosolve2/open-math-agents` on 1 December 2026
  ([`proofs/oeis-a307804.lean`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a307804.lean)),
  by another contributor. It was read before writing this file, and it was not compiled here.

This write-up was produced by an LLM (Claude) on 10 December 2026, after reading the sources above. Its argument is the
standard one and claims no novelty. Its value is a self-contained human-readable proof with a reproducible check.
