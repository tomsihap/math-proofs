# A307804 : récurrence par colonne et matrice de production

[English](proof.md) · **Français**

Ceci est une preuve rédigée des deux énoncés conjecturés par Mikhail Kurkov sur
[OEIS A307804](https://oeis.org/A307804), dans la généralité de l'énoncé Lean utilisé par
[lefttosolve.com](https://lefttosolve.com/p/oeis-a307804) : une suite rationnelle arbitraire $b$ avec $b(1) = 1$,
puis la spécialisation aux graphes.

**C'est un résultat connu, pas un résultat nouveau.** Voir [Provenance](#provenance) pour les preuves antérieures et
pour ce que cette rédaction leur doit.

## Cadre

Toutes les séries sont des séries formelles en $x$ sur $\mathbb{Q}$. Soient $b(1), b(2), \dots$ des nombres rationnels
avec $b(1) = 1$, et

$$F(x) = \sum_{n \ge 1} b(n) \frac{x^n}{n!} = x + b(2)\frac{x^2}{2} + \cdots$$

Pour une série $P$, on note $e_n(P) = n! [x^n] P$ son $n$-ième coefficient exponentiel, de sorte que $e_n(F) = b(n)$
pour $n \ge 1$ et $e_0(F) = 0$. Trois faits classiques servent tout au long de la preuve :

- **(E1)** $e_n(P') = e_{n+1}(P)$.
- **(E2)** $e_n(PQ) = \sum_{i=0}^{n} \binom{n}{i} e_i(P) e_{n-i}(Q)$.
- **(E3)** $e_n(xP') = n e_n(P)$.

Comme $F$ a un terme constant nul et un coefficient linéaire égal à $1$ :

- **(E4)** $[x^n] F^k = 0$ pour $n < k$, et $[x^k] F^k = 1$.

### Définitions

Le triangle $T$ est défini par récurrence, et non par une série génératrice :

$$T(0,k) = [k = 0], \qquad T(n+1, 0) = 0, \qquad T(n+1, k+1) = \sum_{i=0}^{n} \binom{n}{i} b(i+1) T(n-i, k).$$

La suite auxiliaire $c$ est

$$c(0) = 0, \qquad c(n) = n b(n+1) - \sum_{j=1}^{n-1} \binom{n+1}{j+1} b(n-j+1) c(j) \quad (n \ge 1).$$

Comme $F(0) = 0$ et $F'(0) = 1$, la série $F$ a un unique inverse pour la composition $\bar F$, avec
$\bar F(F(x)) = F(\bar F(x)) = x$. On pose

$$R = F' \circ \bar F, \qquad d(n) = e_n(R).$$

D'après la formule $E_n^{(-1)} = D^n_{x=0} f'(f^{(-1)}(x))$ de [OEIS A356145](https://oeis.org/A356145), $d(n)$ est le
polynôme eulérien raffiné inverse $E_n^{(-1)}$ évalué en $a_k = b(k+1)$ ; c'est ainsi que la fiche OEIS le formule.

## Théorème

Soit $b$ une suite rationnelle avec $b(1) = 1$. Alors :

- **(a)** $T(n,n) = 1$ pour tout $n \ge 0$.
- **(b)** Pour $0 < k < n$ :
  $$T(n,k) = \frac{1}{n-k} \sum_{j=2}^{n-k+1} c(j-1) \binom{n}{j} T(n-j+1, k).$$
- **(c)** Pour tous $n, k \ge 0$ :
  $$T(n+1, k+1) = \sum_{j=k}^{n} \binom{j}{k} d(j-k) T(n, j).$$

Dans (b), la $k$-ième colonne se calcule à partir d'elle seule. L'énoncé (c) dit que $T$ a pour matrice de production
$P(j, m) = \binom{j}{m-1} d(j-m+1)$ pour $m \ge 1$ et $P(j,0) = 0$, au sens où $T(n+1, m) = \sum_j T(n,j) P(j,m)$.
La fiche OEIS écrit la même matrice sous la forme $\binom{n}{k} d(n-k)$ « à partir de la première ligne »,
c'est-à-dire avec l'indice de colonne décalé de un.

L'hypothèse $b(1) = 1$ sert à trois endroits : dans (E4), donc dans (a) ; dans le lemme 2 ; et pour l'existence de
$\bar F$, donc de $d$.

## Démonstration

### Lemme 1 (le triangle est le tableau de Riordan exponentiel de $F$)

Soit $C_k = F^k / k!$. Alors $T(n,k) = e_n(C_k)$ pour tous $n, k \ge 0$.

*Démonstration.* Par récurrence sur $k$. Pour $k = 0$, $C_0 = 1$ et $e_n(1) = [n = 0] = T(n, 0)$.

Supposons l'affirmation vraie pour $k$. En dérivant, $C_{k+1}' = F' F^k / k! = F' C_k$. Pour $n = 0$,
$e_0(C_{k+1}) = 0 = T(0, k+1)$ d'après (E4). Pour $n + 1$, en utilisant (E1), (E2), $e_i(F') = b(i+1)$ et l'hypothèse
de récurrence :

$$e_{n+1}(C_{k+1}) = e_n(F' C_k) = \sum_{i=0}^{n} \binom{n}{i} b(i+1) T(n-i, k) = T(n+1, k+1). \qquad \blacksquare$$

**Corollaire.** D'après (E4), $T(n,k) = 0$ pour $n < k$, et $T(n,n) = n! [x^n] F^n / n! = 1$. C'est **(a)**.

### Lemme 2 (le sens de $c$)

Soit $G = \sum_{i \ge 1} c(i-1) \frac{x^i}{i!}$, donc $e_0(G) = 0$ et $e_i(G) = c(i-1)$ pour $i \ge 1$. Alors

$$G F' = x F' - F.$$

*Démonstration.* On compare $e_m$ des deux membres. Pour $m = 0$, les deux valent $0$. Pour $m = n + 1$, le membre de
droite vaut $(n+1) b(n+1) - b(n+1) = n b(n+1)$ d'après (E3). D'après (E2), le membre de gauche vaut

$$\sum_{i=1}^{n+1} \binom{n+1}{i} c(i-1) b(n+2-i) = \sum_{j=0}^{n} \binom{n+1}{j+1} b(n-j+1) c(j).$$

Le terme $j = 0$ s'annule car $c(0) = 0$. Si $n = 0$, il ne reste rien, et $n b(n+1) = 0$ aussi. Si $n \ge 1$, le
terme $j = n$ vaut $b(1) c(n) = c(n)$, et c'est là que ce lemme utilise $b(1) = 1$ ; les termes restants
$1 \le j \le n-1$ ont pour somme $n b(n+1) - c(n)$ par définition de $c$. Le total est $n b(n+1)$. $\blacksquare$

Autrement dit, $G = x - F/F'$ : la récurrence qui définit $c$ est cette identité lue coefficient par coefficient.

### Démonstration de (b)

Soit $k \ge 1$. De $C_k' = F' C_{k-1}$ et $k C_k = F C_{k-1}$, puis du lemme 2, on tire :

$$x C_k' - k C_k = (x F' - F) C_{k-1} = G F' C_{k-1} = G C_k'.$$

On prend $e_n$. Le membre de gauche donne $(n - k) T(n,k)$ d'après (E3) et le lemme 1. À droite, (E2), (E1) et le
lemme 1 donnent

$$e_n(G C_k') = \sum_{j=0}^{n} \binom{n}{j} e_j(G) T(n-j+1, k).$$

Les termes $j = 0$ et $j = 1$ s'annulent puisque $e_0(G) = 0$ et $e_1(G) = c(0) = 0$. Les termes avec $n - j + 1 < k$,
c'est-à-dire $j > n - k + 1$, s'annulent d'après le corollaire. Donc, pour tous $n, k \ge 1$,

$$(n - k) T(n,k) = \sum_{j=2}^{n-k+1} c(j-1) \binom{n}{j} T(n-j+1, k),$$

et la division par $n - k \ne 0$ donne (b). $\blacksquare$

### Démonstration de (c)

La composition vérifie $(f \circ g) \circ h = f \circ (g \circ h)$ dès que $g$ et $h$ ont un terme constant nul. Avec
$f = F'$, $g = \bar F$ et $h = F$, cela donne $R \circ F = F' \circ (\bar F \circ F) = F'$. En écrivant
$R = \sum_{m \ge 0} \frac{d(m)}{m!} x^m$, cela se lit $F' = \sum_{m \ge 0} \frac{d(m)}{m!} F^m$. D'après (E4), le
terme $F^m$ n'a aucun coefficient en degré inférieur à $m$, donc chaque coefficient de cette somme ne fait intervenir
qu'un nombre fini de termes. Il en va de même après multiplication de chaque terme par $F^k/k!$, et le produit peut
se faire terme à terme. Par conséquent

$$C_{k+1}' = F' \frac{F^k}{k!} = \sum_{m \ge 0} \frac{d(m)}{m! k!} F^{m+k} = \sum_{m \ge 0} \binom{m+k}{k} d(m) C_{m+k} = \sum_{j \ge k} \binom{j}{k} d(j-k) C_j.$$

On prend $e_n$, terme à terme, ce qui est légitime car seul un nombre fini de termes ont un coefficient en degré $n$.
D'après (E1) et le lemme 1, le membre de gauche est $T(n+1, k+1)$. À droite, $e_n(C_j) = T(n,j)$ s'annule pour
$j > n$, donc seuls les $k \le j \le n$ contribuent :

$$T(n+1, k+1) = \sum_{j=k}^{n} \binom{j}{k} d(j-k) T(n,j).$$

Pour $k > n$, la somme est vide et le membre de gauche vaut $0$ d'après le corollaire, donc (c) est vrai pour tous
$n, k \ge 0$. $\blacksquare$

## Spécialisation aux graphes

Un *digraphe 2-régulier* sur $n$ sommets étiquetés, boucles et arcs multiples autorisés, est une matrice $n \times n$
à coefficients dans $\lbrace 0, 1, 2 \rbrace$ dont toutes les lignes et toutes les colonnes ont pour somme $2$ (le
coefficient $(i,j)$ est le nombre d'arcs $i \to j$). Il est *connexe* quand le graphe non orienté sous-jacent l'est.
L'énoncé Lean utilise la condition de coupe équivalente : pour toute partie propre non vide $A$ des sommets, il
existe un arc, dans un sens ou dans l'autre, entre $A$ et son complémentaire. Soit $b(n)$ le nombre de ceux qui sont
connexes, pour $n \ge 1$.

- $b(1) = 1$ : la seule matrice $1 \times 1$ dont la ligne et la colonne ont pour somme $2$ est $(2)$, et elle est
  connexe, trivialement pour la condition de coupe puisqu'un sommet seul n'a aucune partie propre non vide.
- Le théorème s'applique donc à ce $b$, ce qui est la seconde moitié de l'énoncé Lean. Dans celui-ci, le coefficient
  `graphEntry n k` est défini comme $e_n(F^k/k!)$, qui vaut $T(n,k)$ d'après le lemme 1.

**Proposition (sens combinatoire).** Avec ce $b$, $T(n,k)$ est le nombre de digraphes 2-réguliers sur $n$ sommets
étiquetés ayant exactement $k$ composantes connexes. C'est A307804.

*Démonstration.* Soit $N(n,k)$ ce nombre. Clairement $N(0,k) = [k=0]$ et $N(n+1, 0) = 0$. Prenons un digraphe sur les
sommets $1, \dots, n+1$ à $k+1$ composantes. Il fournit un ensemble $S$ de $i$ autres sommets situés dans la
composante du sommet $n+1$ ($\binom{n}{i}$ choix), un digraphe sur $S$ et le sommet $n+1$, et un digraphe sur les
$n-i$ sommets restants. Il n'y a pas d'arc entre des composantes différentes, donc chaque somme de ligne et de colonne
est atteinte à l'intérieur d'une composante : les deux morceaux sont 2-réguliers, le premier est connexe, et le second
a $k$ composantes. Réciproquement, étant donnés $S$, un digraphe 2-régulier connexe sur $S$ et le sommet $n+1$, et un
digraphe 2-régulier à $k$ composantes sur les autres sommets, leur union disjointe est 2-régulière, le premier
morceau est exactement la composante du sommet $n+1$, et il y a $k+1$ composantes. Les deux constructions sont
inverses l'une de l'autre. En réétiquetant les sommets de chaque morceau dans l'ordre croissant, on voit qu'il y a
$b(i+1)$ choix pour le premier et $N(n-i,k)$ pour le second. Donc $N$ vérifie la récurrence qui définit $T$.
$\blacksquare$

Cette proposition est la formule exponentielle (Gilbert 1956, cité dans la fiche OEIS). Elle ne fait pas partie de la
cible Lean.

## Ce qui est vérifié par le calcul

[`scripts/verify.py`](scripts/verify.py) vérifie, en arithmétique rationnelle exacte, pour 8 suites rationnelles
aléatoires avec $b(1)=1$ et toutes les lignes jusqu'à $n = 12$ : le lemme 1, le lemme 2, $R \circ F = F'$ (avec $R$
calculé à partir de la série inverse, comme dans la définition Lean) et (a), (b), (c). Il compare aussi $d(n)$ à la
forme close $(n-1)! [x^{n-1}] F''(x) (x/F(x))^n$ donnée dans A356145, et vérifie la proposition par énumération
exhaustive pour $n \le 6$, puis les 10 premières lignes de A307804, et enfin (a), (b), (c) pour la suite des graphes sur les
lignes jusqu'à $n = 16$. Pour $n \ge 7$, la suite des graphes est déduite des nombres totaux par la formule
exponentielle, et non comptée directement. Trois contrôles négatifs confirment que les vérifications détectent un
énoncé faux. Le calcul appuie la preuve mais n'en fait pas partie.

## Correspondance avec l'énoncé Lean

| Lean (`statements/oeis-a307804.lean`) | Ici |
|---|---|
| `table b n k` | $T(n,k)$ |
| `aux b n` | $c(n)$ |
| `F b`, `col b k`, `ec P n` | $F$, $C_k$, $e_n(P)$ |
| `rate b hb`, `inverseEuler b hb n` | $R$, $d(n)$ |
| `connectedCount n` | $b(n)$ de la spécialisation aux graphes, et $0$ en $n=0$ |
| `graphEntry n k` | $e_n(C_k)$ avec ce $b$ |

Les définitions Lean ignorent $b(0)$, comme cette rédaction. Dans Mathlib, `PowerSeries.subst a f` est la composition
$f \circ a$ et `substInvOfIsUnit` est l'inverse pour la composition, qui est ici bilatère parce que le coefficient
linéaire de $F$ est inversible. Donc `rate` est $F' \circ \bar F$. Cette lecture des deux noms de Mathlib n'a pas été
compilée ici ; c'est celle sur laquelle s'appuie la preuve Lean fusionnée (`subst_substInvOfIsUnit_left`).

## Provenance

- Les énoncés sont des conjectures de Mikhail Kurkov (OEIS A307804, 22 mars 2025), qu'il a marquées comme vraies le
  17 avril 2026.
- (b) a été démontré par Marco Mantovanelli sur [MathOverflow](https://mathoverflow.net/a/510377) (17 avril 2026), par
  la même identité $G F' = xF' - F$ que celle utilisée ici.
- (c) découle du calcul de Sheffer esquissé par Tom Copeland sur [MathOverflow](https://mathoverflow.net/a/490571)
  (5 avril 2025). C'est aussi la matrice de production classique d'un tableau de Riordan exponentiel.
- Une preuve Lean 4 complète de l'énoncé exact a été fusionnée dans `lefttosolve2/open-math-agents` le
  1er décembre 2026
  ([`proofs/oeis-a307804.lean`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a307804.lean)),
  par un autre contributeur. Elle a été lue avant la rédaction de ce fichier, et elle n'a pas été compilée ici.

Cette rédaction a été produite par un LLM (Claude) le 10 décembre 2026, après lecture des sources ci-dessus. Son
argument est l'argument classique et ne prétend à aucune nouveauté. Son intérêt est de fournir une preuve autonome,
lisible par un humain, avec une vérification reproductible.
