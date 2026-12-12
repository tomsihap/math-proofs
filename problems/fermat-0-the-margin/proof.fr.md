# Fermat, épisode 0. La marge : tous les triplets pythagoriciens

[English](proof.md) · **Français**

## Ce qui est démontré ici, et ce qui ne l'est pas

Le dernier théorème de Fermat affirme que, pour tout entier $n \ge 3$, il n'existe pas d'entiers strictement positifs
$x, y, z$ tels que $x^n + y^n = z^n$. Il a été démontré par Andrew Wiles, avec une étape rédigée avec Richard Taylor
([Wiles 1995](https://doi.org/10.2307/2118559), [Taylor et Wiles 1995](https://doi.org/10.2307/2118560)).
**Ce fichier ne le démontre pas**, et rien de ce qui suit n'en dépend.

Ce fichier traite l'exposant $2$, que le théorème laisse de côté : le théorème 1 donne toutes les solutions
de $a^2 + b^2 = c^2$ en entiers strictement positifs. Le résultat est classique : une règle qui produit de tels
triplets figure dans les *Éléments* d'Euclide (livre X, lemme 1 avant la proposition 29). Les sections 5 et 6
montrent ensuite ce qui change pour la méthode quand l'exposant $2$ devient $3$ : la proposition 4 et la proposition 5 sont
démontrées, et la section 7 rend compte d'un calcul fini, qui est un indice et non une preuve.

## 1. Énoncé

Un *triplet pythagoricien* est un triplet $(a, b, c)$ d'entiers strictement positifs tels que $a^2 + b^2 = c^2$. Il
est *primitif* lorsque $\gcd(a, b, c) = 1$.

**Théorème 1.**

1. Soient $m > n \ge 1$ des entiers premiers entre eux, l'un pair et l'autre impair. Alors
   $(m^2 - n^2, 2mn, m^2 + n^2)$ est un triplet pythagoricien primitif, et son deuxième terme est pair.
2. Soit $(a, b, c)$ un triplet pythagoricien primitif avec $b$ pair. Alors il existe un unique couple d'entiers
   premiers entre eux $m > n \ge 1$, l'un pair et l'autre impair, tel que $a = m^2 - n^2$, $b = 2mn$ et
   $c = m^2 + n^2$.
3. Dans un triplet pythagoricien primitif $(a, b, c)$, exactement un des nombres $a$ et $b$ est pair. Ainsi, tout
   triplet pythagoricien est de la forme $(k(m^2 - n^2), 2kmn, k(m^2 + n^2))$ ou $(2kmn, k(m^2 - n^2), k(m^2 + n^2))$,
   pour exactement une des deux formes et exactement un triplet d'entiers $(k, m, n)$ avec $k \ge 1$ et
   $m > n \ge 1$ premiers entre eux, l'un pair et l'autre impair.

**Corollaire 2.** Il existe une infinité de triplets pythagoriciens primitifs.

## 2. Parité

**Lemme 1.** Soit $(a, b, c)$ un triplet pythagoricien primitif. Alors $a$, $b$, $c$ sont deux à deux premiers entre
eux, exactement un des nombres $a$ et $b$ est pair, et $c$ est impair.

*Démonstration.* Supposons qu'un nombre premier $p$ divise deux des trois nombres. Comme $a^2 + b^2 = c^2$, il divise
le carré du troisième, donc le troisième, et alors $p$ divise $\gcd(a, b, c) = 1$, ce qui est impossible. Les trois
nombres sont donc deux à deux premiers entre eux ; en particulier, $a$ et $b$ ne sont pas tous deux pairs.

Le carré d'un nombre pair est divisible par $4$, et le carré d'un nombre impair $2j + 1$ vaut $4j(j + 1) + 1$, qui
laisse le reste $1$ dans la division par $4$. Si $a$ et $b$ étaient tous deux impairs, $c^2 = a^2 + b^2$ laisserait le
reste $2$, ce qu'aucun carré ne fait. Donc exactement un des nombres $a$ et $b$ est pair. Alors $c^2 = a^2 + b^2$ est
impair, et $c$ aussi. $\blacksquare$

## 3. La corde passant par le point $(-1, 0)$

**Lemme 2.** Soit $(x, y)$ un couple de nombres réels tel que $x^2 + y^2 = 1$ et $x \ne -1$, et posons
$t = \frac{y}{x + 1}$. Alors

$$x = \frac{1 - t^2}{1 + t^2}, \qquad y = \frac{2t}{1 + t^2}.$$

Réciproquement, pour tout nombre réel $t$, le couple donné par ces deux formules vérifie $x^2 + y^2 = 1$ et
$x \ne -1$, et $\frac{y}{x + 1} = t$. En particulier, $x$ et $y$ sont tous deux rationnels si et seulement si $t$ est
rationnel.

*Démonstration.* Par définition de $t$, on a $y = t(x + 1)$. Reportons dans $x^2 + y^2 = 1$, écrite sous la forme
$(x - 1)(x + 1) + y^2 = 0$ :

$$(x - 1)(x + 1) + t^2 (x + 1)^2 = 0.$$

Comme $x + 1 \ne 0$, on peut diviser par ce facteur : $(x - 1) + t^2 (x + 1) = 0$, c'est-à-dire
$x (1 + t^2) = 1 - t^2$. Cela donne la formule de $x$. Ensuite $x + 1 = \frac{2}{1 + t^2}$ et
$y = t(x + 1) = \frac{2t}{1 + t^2}$.

Réciproquement, pour le couple donné par les formules,

$$x^2 + y^2 = \frac{(1 - t^2)^2 + 4t^2}{(1 + t^2)^2} = \frac{(1 + t^2)^2}{(1 + t^2)^2} = 1,$$

et $x + 1 = \frac{2}{1 + t^2}$ est différent de $0$, et $\frac{y}{x + 1} = t$. Si $t$ est rationnel, les formules donnent
des $x$ et $y$ rationnels ; si $x$ et $y$ sont rationnels, $t = \frac{y}{x + 1}$ l'est aussi. $\blacksquare$

En image : $t$ est la pente de la droite passant par $(-1, 0)$ et $(x, y)$. Cette droite coupe le cercle en exactement
un autre point, et une pente rationnelle donne un point rationnel.

## 4. Démonstration du théorème 1

**Partie 1.** Soient $m > n \ge 1$ premiers entre eux, l'un pair et l'autre impair, et posons $a = m^2 - n^2$,
$b = 2mn$, $c = m^2 + n^2$. Les trois nombres sont des entiers strictement positifs, $b$ est pair, et

$$a^2 + b^2 = (m^2 - n^2)^2 + 4m^2n^2 = (m^2 + n^2)^2 = c^2.$$

Soit $g = \gcd(a, c)$. Alors $g$ divise $c + a = 2m^2$ et $c - a = 2n^2$, donc $g$ divise
$\gcd(2m^2, 2n^2) = 2 \gcd(m^2, n^2) = 2$, car $m$ et $n$ sont premiers entre eux. Et $c = m^2 + n^2$ est impair,
puisque l'un des nombres $m$, $n$ est pair et l'autre impair. Donc $g = 1$, et $\gcd(a, b, c) = 1$.

**Partie 2, existence.** Soit $(a, b, c)$ un triplet pythagoricien primitif avec $b$ pair. Le point
$\left(\frac{a}{c}, \frac{b}{c}\right)$ vérifie $x^2 + y^2 = 1$, et $x = \frac{a}{c} > 0$. Son nombre $t$ du lemme 2
est

$$t = \frac{b/c}{a/c + 1} = \frac{b}{a + c}.$$

C'est un nombre rationnel strictement positif, et $t < 1$ car $b < c < a + c$. Écrivons $t = \frac{n}{m}$ sous forme
irréductible : $m$ et $n$ sont des entiers premiers entre eux avec $m > n \ge 1$. Le lemme 2 donne, après
multiplication du numérateur et du dénominateur par $m^2$,

$$\frac{a}{c} = \frac{m^2 - n^2}{m^2 + n^2}, \qquad \frac{b}{c} = \frac{2mn}{m^2 + n^2}.$$

D'après le lemme 1, la fraction $\frac{a}{c}$ est irréductible. Soit $g = \gcd(m^2 - n^2, m^2 + n^2)$. Comme dans la
partie 1, $g$ divise $2m^2$ et $2n^2$, donc $g$ vaut $1$ ou $2$. Comme $m$ et $n$ sont premiers entre eux, ils ne sont
pas tous deux pairs. Il reste deux cas.

- Premier cas : l'un des nombres $m$, $n$ est pair et l'autre impair. Alors $m^2 + n^2$ est impair et $g = 1$. Deux fractions
  égales et irréductibles, de dénominateurs strictement positifs, ont même numérateur et même dénominateur :
  $a = m^2 - n^2$ et $c = m^2 + n^2$. Alors $b = c \cdot \frac{2mn}{m^2 + n^2} = 2mn$.
- Second cas : les nombres $m$ et $n$ sont tous deux impairs. Alors $m^2 - n^2$ et $m^2 + n^2$ sont tous deux pairs et $g = 2$,
  donc $c = \frac{m^2 + n^2}{2}$ et $b = c \cdot \frac{2mn}{m^2 + n^2} = mn$, qui est impair. Cela contredit
  l'hypothèse selon laquelle $b$ est pair : ce cas ne se produit donc pas.

**Partie 2, unicité.** Supposons $a = m^2 - n^2$, $b = 2mn$, $c = m^2 + n^2$ avec $m > n \ge 1$ premiers entre eux.
Alors

$$\frac{b}{a + c} = \frac{2mn}{2m^2} = \frac{n}{m},$$

et cette fraction est irréductible. Ainsi $m$ et $n$ sont le dénominateur et le numérateur de la forme irréductible de
la fraction $\frac{b}{a + c}$ : le triplet les détermine.

**Partie 3.** La première phrase est le lemme 1. Soit $(A, B, C)$ un triplet pythagoricien quelconque et
$k = \gcd(A, B, C)$. Alors $\left(\frac{A}{k}, \frac{B}{k}, \frac{C}{k}\right)$ est un triplet pythagoricien primitif.
Si son deuxième terme est pair, la partie 2 l'écrit $(m^2 - n^2, 2mn, m^2 + n^2)$ ; sinon son premier terme est pair,
et la partie 2, appliquée au triplet dont on a échangé les deux premiers termes, l'écrit
$(2mn, m^2 - n^2, m^2 + n^2)$.

Pour l'unicité, supposons que $(A, B, C)$ soit $k'$ fois un triplet de l'une des deux formes, avec $m' > n' \ge 1$
premiers entre eux, l'un pair et l'autre impair. Ce triplet est primitif d'après la partie 1 (échanger les deux
premiers termes d'un triplet ne change pas le fait qu'il soit primitif), donc $k' = \gcd(A, B, C) = k$. La forme est
alors déterminée, car $m^2 - n^2$ est impair et $2mn$ est pair : c'est la première forme quand $\frac{B}{k}$ est
pair, la seconde quand il est impair. Enfin $m' = m$ et $n' = n$ d'après l'unicité de la partie 2. $\blacksquare$

**Démonstration du corollaire 2.** Pour tout $m \ge 2$ pair, le couple $(m, 1)$ est formé d'entiers premiers entre
eux, l'un pair et l'autre impair, donc $(m^2 - 1, 2m, m^2 + 1)$ est un triplet pythagoricien primitif d'après la
partie 1. Des valeurs différentes de $m$ donnent des triplets différents. $\blacksquare$

**Remarque (deux nombres impairs).** Lorsque $m > n \ge 1$ sont premiers entre eux et tous deux impairs, les trois
nombres $m^2 - n^2$, $2mn$, $m^2 + n^2$ vérifient encore l'équation, mais ils sont tous pairs : d'après le second cas
ci-dessus, ils valent le double du triplet primitif
$\left(\frac{m^2 - n^2}{2}, mn, \frac{m^2 + n^2}{2}\right)$, dont le terme pair vient en premier. Exemple : $m = 3$,
$n = 1$ donne $(8, 6, 10)$, le double de $(4, 3, 5)$.

## 5. Des entiers aux points d'une courbe

**Proposition 3.** L'application $(a, b, c) \mapsto \left(\frac{a}{c}, \frac{b}{c}\right)$ est une bijection de
l'ensemble des triplets pythagoriciens primitifs sur l'ensemble des couples de nombres rationnels strictement
positifs $(x, y)$ tels que $x^2 + y^2 = 1$.

*Démonstration.* L'image d'un triplet est un tel couple. L'application est injective : d'après le lemme 1, les
fractions $\frac{a}{c}$ et $\frac{b}{c}$ sont irréductibles, donc elles déterminent $a$, $b$ et $c$. Elle est
surjective : soit $(x, y)$ un tel couple, et soit $c$ le plus petit entier strictement positif pour lequel $a = cx$
et $b = cy$ sont tous deux entiers. Alors $a^2 + b^2 = c^2$, et si un nombre premier $p$ divisait $a$, $b$ et $c$,
l'entier $\frac{c}{p}$ rendrait aussi entiers $\frac{c}{p} x$ et $\frac{c}{p} y$, contrairement au choix de $c$. Donc
$(a, b, c)$ est primitif, et son image est $(x, y)$. $\blacksquare$

La même division vaut pour tout exposant. Sans le soin apporté aux fractions irréductibles, elle donne ceci.

**Proposition 4.** Soit $n \ge 1$ un entier. Il existe des entiers strictement positifs $x, y, z$ tels que
$x^n + y^n = z^n$ si et seulement s'il existe des nombres rationnels strictement positifs $u, v$ tels que
$u^n + v^n = 1$.

*Démonstration.* Si $x^n + y^n = z^n$, divisons par $z^n$ : $u = \frac{x}{z}$ et $v = \frac{y}{z}$ conviennent.
Réciproquement, écrivons $u$ et $v$ avec un dénominateur commun strictement positif, $u = \frac{x}{z}$ et
$v = \frac{y}{z}$, et multiplions $u^n + v^n = 1$ par $z^n$. $\blacksquare$

En image : les solutions réelles de $x^n + y^n = z^n$ avec $x, y, z > 0$ forment une surface faite de demi-droites
issues de l'origine, car $(sx, sy, sz)$ est une solution dès que $(x, y, z)$ en est une et que $s > 0$. Une solution en
entiers strictement positifs et tous ses multiples se trouvent sur l'une de ces demi-droites, qui coupe le plan
$z = 1$ en un point de la courbe $u^n + v^n = 1$ dont les coordonnées sont rationnelles. Pour $n = 2$, la courbe est un
cercle, et le lemme 2 trouve tous ses points rationnels autres que $(-1, 0)$. Le dernier théorème de Fermat est l'énoncé selon lequel, pour
$n \ge 3$, la courbe n'a aucun point dont les deux coordonnées soient des rationnels strictement positifs.

## 6. Pourquoi la corde cesse de fonctionner à l'exposant 3

Le lemme 2 repose sur un seul fait : une droite passant par le point $(-1, 0)$ du cercle, autre que la tangente
verticale en ce point, recoupe le cercle en exactement un autre point. Pour la courbe $x^3 + y^3 = 1$, une droite passant par un point de la courbe la coupe en jusqu'à deux autres
points, qui ne sont pas forcément rationnels. L'énoncé suivant le précise pour les droites passant par le point
$(1, 0)$.

**Proposition 5.** Soit $t$ un nombre réel tel que $t \ne -1$. Les points de la droite $y = t(x - 1)$ qui vérifient
$x^3 + y^3 = 1$ sont le point $(1, 0)$ et les points dont l'abscisse est une racine réelle de

$$(1 + t^3) x^2 + (1 - 2t^3) x + (1 + t^3) = 0,$$

équation du second degré dont le discriminant est $-3(1 + 4t^3)$. Pour $t = -1$, le seul autre point est $(0, 1)$.
Si $t$ est rationnel, $t \ne -1$, la droite coupe la courbe en un autre point dont les coordonnées sont rationnelles
si et seulement si $-3(1 + 4t^3)$ est le carré d'un nombre rationnel.

*Démonstration.* Remplaçons $y = t(x - 1)$ dans $x^3 + y^3 - 1 = 0$ et utilisons
$x^3 - 1 = (x - 1)(x^2 + x + 1)$ :

$$(x - 1)(x^2 + x + 1) + t^3 (x - 1)^3 = (x - 1)\left(x^2 + x + 1 + t^3 (x - 1)^2\right) = 0.$$

Le facteur $x - 1$ donne le point $(1, 0)$. L'autre facteur est $(1 + t^3) x^2 + (1 - 2t^3) x + (1 + t^3)$. Son
discriminant est

$$(1 - 2t^3)^2 - 4(1 + t^3)^2 = \left(1 - 2t^3 - 2 - 2t^3\right)\left(1 - 2t^3 + 2 + 2t^3\right) = -3(1 + 4t^3).$$

Pour $t = -1$, le facteur est $3x$, dont l'unique racine est $x = 0$, avec $y = -(0 - 1) = 1$. Pour $t \ne -1$, le
facteur est de degré $2$, et à coefficients rationnels lorsque $t$ est rationnel. Une équation du second degré à
coefficients rationnels a une racine rationnelle exactement lorsque son discriminant est le carré d'un nombre
rationnel, et alors ses deux racines sont rationnelles ; et pour une racine rationnelle $x$, le nombre
$y = t(x - 1)$ est lui aussi rationnel. $\blacksquare$

Exemple : pour $t = -2$, le discriminant vaut $93$, qui n'est pas un carré, donc les deux autres points de la droite
ont des coordonnées irrationnelles, $x = \frac{17 \pm \sqrt{93}}{14}$.

Ce n'est pas une démonstration du théorème de Fermat pour l'exposant $3$. Cela montre où la méthode de la section 3
s'arrête : cette méthode transforme toute pente rationnelle en un point rationnel pour le cercle, et il n'en va pas de
même pour la courbe cubique. Un point $(u, v)$ de la courbe dont les deux coordonnées sont des rationnels
strictement positifs vérifie $u < 1$ : il est donc sur la droite passant par $(1, 0)$ de pente rationnelle
$\frac{v}{u - 1}$. Ainsi, d'après la proposition 4, l'énoncé selon lequel aucune pente rationnelle ne donne un point
dont les deux coordonnées soient des rationnels strictement positifs est le cas $n = 3$ du dernier théorème de
Fermat, que ce fichier ne démontre pas.

## 7. Ce que vérifie le calcul

`scripts/verify.py` vérifie ce qui suit. Il s'exécute depuis la racine du dépôt par
`python3 problems/fermat-0-the-margin/scripts/verify.py` et utilise une arithmétique exacte sur les entiers et les
rationnels.

- Théorème 1, parties 1 et 2 : les triplets primitifs dont le deuxième terme est pair et tels que $c \le 5000$,
  trouvés en essayant tous les couples $(a, b)$, sont exactement les triplets donnés par la formule, chacun pour
  exactement un couple $(m, n)$.
- Lemme 1 sur tout triplet primitif tel que $c \le 5000$, et théorème 1, partie 3, sur tout triplet tel que
  $c \le 1500$.
- Lemme 2 et partie 2 : pour tout triplet primitif tel que $c \le 5000$ et $b$ pair, la forme irréductible de la
  fraction $\frac{b}{a + c}$ redonne le couple $(m, n)$.
- Proposition 5 : la factorisation et le discriminant, sur des valeurs rationnelles de $t$ et de $x$.
- Deux contrôles qui doivent échouer : la formule en autorisant $m$ et $n$ tous deux impairs, et la formule sans la
  condition « premiers entre eux ».

Il lance aussi une recherche qui est **seulement un indice**, et non la preuve de quoi que ce soit :

- pour $n = 3, 4, 5$, il n'y a pas d'entiers $1 \le x \le y < z \le 400$ tels que $x^n + y^n = z^n$ ;
- pour $n = 3$ et $1 \le x \le y < z \le 400$, la différence $x^3 + y^3 - z^3$ prend les valeurs $+1$ et $-1$, par
  exemple $6^3 + 8^3 = 9^3 - 1$ et $9^3 + 10^3 = 12^3 + 1$ (le nombre $1729 = 1^3 + 12^3 = 9^3 + 10^3$).

## Références

- Euclide, *Éléments*, livre X, lemme 1 avant la proposition 29, dans l'édition de D. E. Joyce :
  <https://mathcs.clarku.edu/~djoyce/elements/bookX/propX29.html>.
- A. Wiles, "Modular elliptic curves and Fermat's Last Theorem", *Annals of Mathematics* 141 (1995), 443-551,
  [doi:10.2307/2118559](https://doi.org/10.2307/2118559).
- R. Taylor and A. Wiles, "Ring-theoretic properties of certain Hecke algebras", *Annals of Mathematics* 141
  (1995), 553-572, [doi:10.2307/2118560](https://doi.org/10.2307/2118560).
