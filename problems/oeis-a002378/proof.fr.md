# OEIS A002378 : les entiers strictement positifs que x·⌊x⌋ n'atteint jamais

[English](proof.md) · **Français**

## Énoncé

[A002378](https://oeis.org/A002378) est la suite des nombres oblongs $a(m) = m(m+1)$ : 0, 2, 6, 12, 20, 30, 42, ...
Sa fiche porte ce commentaire de Melvin Peralta, daté du 14 avril 2016 :

> It appears that, except for a(0) = 0, this is the set of positive integers n such that x*floor(x) = n has no
> solution. (For example, to get 3, take x = -3/2.)

Ici $x$ est un nombre réel et $\lfloor x \rfloor$ est sa partie entière, le plus grand entier inférieur ou égal à
$x$. La partie entière d'un nombre négatif s'obtient en arrondissant vers le bas : $\lfloor -3/2 \rfloor = -2$, et
c'est ce qu'utilise l'exemple du commentaire, puisque $(-3/2) \cdot (-2) = 3$.

L'énoncé précis démontré ici est le suivant.

**Théorème.** Soit $n \ge 1$ un entier. L'équation $x \lfloor x \rfloor = n$ a une solution réelle $x$ si et
seulement si $n$ n'est pas de la forme $m(m+1)$ avec $m$ entier, $m \ge 1$.

C'est le théorème 2 ci-dessous. Le théorème 1 en dit plus : il donne toutes les solutions, pour chaque $n$.

## Cadre

Pour un nombre réel $x$, la partie entière $\lfloor x \rfloor$ est l'unique entier $k$ tel que $k \le x < k + 1$.
On pose

$$f(x) = x \lfloor x \rfloor .$$

Une solution de l'équation pour $n$ est un nombre réel $x$ tel que $f(x) = n$. La droite réelle est la réunion
disjointe des intervalles $k \le x < k + 1$, un pour chaque entier $k$, et sur un tel intervalle $f(x) = kx$. La
preuve examine un intervalle à la fois.

## Lemmes

**Lemme 1 (les valeurs de $f$ sur un intervalle).** Soit $k$ un entier et $x$ un nombre réel tel que
$\lfloor x \rfloor = k$.

- (a) Si $k \ge 1$, alors $k^2 \le f(x) < k^2 + k$.
- (b) Si $k = 0$, alors $f(x) = 0$.
- (c) Si $k \le -1$, on pose $j = -k$, de sorte que $j \ge 1$. Alors $j^2 - j < f(x) \le j^2$.

*Preuve.* Par définition de la partie entière, $k \le x < k + 1$, et $f(x) = kx$.

(a) En multipliant $k \le x < k + 1$ par le nombre positif $k$, on conserve le sens des inégalités :
$k^2 \le kx < k^2 + k$.

(b) $f(x) = 0 \cdot x = 0$.

(c) En multipliant $k \le x < k + 1$ par le nombre négatif $k$, on renverse le sens des inégalités :
$k^2 \ge kx > k^2 + k$. Avec $k = -j$, cela s'écrit $j^2 \ge f(x) > j^2 - j$. $\blacksquare$

Le cas (b) traite l'intervalle $0 \le x < 1$, et le cas (c) avec $j = 1$ traite l'intervalle $-1 \le x < 0$, sur
lequel $0 < f(x) \le 1$.

**Lemme 2 (chacune de ces valeurs est atteinte).**

- (a) Soit $k \ge 1$ un entier et $t$ un nombre réel tel que $k^2 \le t < k^2 + k$. Alors $x = t/k$ vérifie
  $\lfloor x \rfloor = k$ et $f(x) = t$.
- (b) Soit $j \ge 1$ un entier et $t$ un nombre réel tel que $j^2 - j < t \le j^2$. Alors $x = -t/j$ vérifie
  $\lfloor x \rfloor = -j$ et $f(x) = t$.

*Preuve.* (a) En divisant $k^2 \le t < k^2 + k$ par le nombre positif $k$, on obtient $k \le t/k < k + 1$, donc
$\lfloor x \rfloor = k$, puis $f(x) = k \cdot (t/k) = t$.

(b) En divisant $j^2 - j < t \le j^2$ par le nombre positif $j$, on obtient $j - 1 < t/j \le j$. En changeant les
signes, $-j \le -t/j < -j + 1$, donc $\lfloor x \rfloor = -j$, puis $f(x) = (-j) \cdot (-t/j) = t$. $\blacksquare$

**Lemme 3 (la place de $n$ parmi les nombres oblongs).** Pour tout entier $n \ge 1$, il existe un unique entier
$m \ge 1$ tel que

$$m(m-1) < n \le m(m+1).$$

*Preuve.* Pour un entier $i \ge 0$, on pose $g(i) = i(i+1)$. Alors $g(0) = 0$, et $g(i) - g(i-1) = 2i > 0$ pour
$i \ge 1$, donc $g$ est strictement croissante sur les entiers $i \ge 0$. On remarque que $m(m-1) = g(m-1)$ : la
condition du lemme s'écrit donc $g(m-1) < n \le g(m)$.

Existence. L'ensemble des entiers $i \ge 0$ tels que $g(i) \ge n$ n'est pas vide : il contient $n$, car
$g(n) = n(n+1) \ge n$. Soit $m$ son plus petit élément. Comme $g(0) = 0 < n$, on a $m \ge 1$. Par le choix de $m$,
$g(m) \ge n$ et $g(m-1) < n$.

Unicité. Soit $m' \ge 1$ un entier tel que $m' \ne m$. Si $m' \le m - 1$, alors $g(m') \le g(m-1) < n$, donc
$n \le g(m')$ est faux. Si $m' \ge m + 1$, alors $g(m'-1) \ge g(m) \ge n$, donc $g(m'-1) < n$ est faux.
$\blacksquare$

## Théorème 1 : toutes les solutions

**Théorème 1.** Soit $n \ge 1$ un entier et soit $m \ge 1$ l'entier du lemme 3, de sorte que
$m^2 - m < n \le m^2 + m$. Les solutions réelles de $x \lfloor x \rfloor = n$ sont les suivantes.

- Si $m^2 - m < n < m^2$ : exactement une solution, $x = -n/m$.
- Si $n = m^2$ : exactement deux solutions, $x = m$ et $x = -m$.
- Si $m^2 < n < m^2 + m$ : exactement une solution, $x = n/m$.
- Si $n = m^2 + m$ : aucune solution.

*Preuve.* Soit $g(i) = i(i+1)$ comme dans la preuve du lemme 3 ; elle est strictement croissante sur les entiers
$i \ge 0$, et $g(m-1) < n \le g(m)$.

*Étape 1 : une solution vaut* $n/m$ *ou* $-n/m$. Soit $x$ un nombre réel tel que $f(x) = n$, et soit
$k = \lfloor x \rfloor$. Alors $kx = n$. Comme $n \ne 0$, le lemme 1 (b) donne $k \ne 0$, d'où $x = n/k$. Il reste
deux cas.

*Cas* $k \ge 1$. D'après le lemme 1 (a), $k^2 \le n < k^2 + k$.

- De $k^2 \le n \le m^2 + m < (m+1)^2$, on tire $k < m + 1$, c'est-à-dire $k \le m$.
- De $g(k) = k^2 + k > n > g(m-1)$ et de la croissance de $g$, on tire $k > m - 1$, c'est-à-dire $k \ge m$.

Donc $k = m$. Ainsi $x = n/m$, et les inégalités du lemme 1 (a) s'écrivent $m^2 \le n < m^2 + m$.

*Cas* $k \le -1$. On pose $j = -k \ge 1$. D'après le lemme 1 (c), $j^2 - j < n \le j^2$.

- De $g(j-1) = j^2 - j < n \le g(m)$ et de la croissance de $g$, on tire $j - 1 < m$, c'est-à-dire $j \le m$.
- De $j^2 \ge n > m^2 - m \ge (m-1)^2$, où la dernière inégalité équivaut à $m \ge 1$, on tire $j > m - 1$,
  c'est-à-dire $j \ge m$.

Donc $j = m$. Ainsi $x = n/k = -n/m$, et les inégalités du lemme 1 (c) s'écrivent $m^2 - m < n \le m^2$.

En résumé : toute solution vaut $n/m$ ou $-n/m$ ; si $n/m$ est solution, alors $m^2 \le n < m^2 + m$ ; si $-n/m$
est solution, alors $m^2 - m < n \le m^2$.

*Étape 2 : la réciproque.* Si $m^2 \le n < m^2 + m$, le lemme 2 (a) avec $k = m$ et $t = n$ dit que $n/m$ est
solution. Si $m^2 - m < n \le m^2$, le lemme 2 (b) avec $j = m$ et $t = n$ dit que $-n/m$ est solution.

*Étape 3 : les quatre cas.* D'après les étapes 1 et 2, $n/m$ est solution si et seulement si
$m^2 \le n < m^2 + m$, le nombre $-n/m$ est solution si et seulement si $m^2 - m < n \le m^2$, et il n'y a pas
d'autre solution. Les deux nombres sont distincts, l'un étant positif et l'autre négatif.

- Si $m^2 - m < n < m^2$ : la seconde condition est vraie et la première fausse. Une solution, $-n/m$.
- Si $n = m^2$ : les deux conditions sont vraies. Deux solutions, $n/m = m$ et $-n/m = -m$.
- Si $m^2 < n < m^2 + m$ : la première condition est vraie et la seconde fausse. Une solution, $n/m$.
- Si $n = m^2 + m$ : la première condition est fausse car $n < m^2 + m$ est faux, et la seconde est fausse car
  $m^2 + m > m^2$. Aucune solution.

D'après le lemme 3, ces quatre cas couvrent tous les $n \ge 1$, et exactement un d'entre eux s'applique.
$\blacksquare$

## Théorème 2 : le commentaire de A002378

**Théorème 2.** Soit $n \ge 1$ un entier. L'équation $x \lfloor x \rfloor = n$ a une solution réelle si et
seulement si $n$ n'est pas de la forme $M(M+1)$ avec $M$ entier, $M \ge 1$.

*Preuve.* Soit $m \ge 1$ l'entier du lemme 3 pour $n$. D'après le théorème 1, l'équation n'a pas de solution si et
seulement si $n = m^2 + m = m(m+1)$. Il reste à voir que $n = m(m+1)$ si et seulement si $n$ est de la forme
$M(M+1)$ avec $M \ge 1$. Un sens est clair, avec $M = m$. Réciproquement, si $n = M(M+1)$ avec $M \ge 1$, alors
$M(M-1) < n \le M(M+1)$, car $M(M-1) < M(M+1)$. Donc $M$ vérifie la condition du lemme 3, et par unicité $M = m$,
d'où $n = m(m+1)$. $\blacksquare$

Ainsi, les entiers strictement positifs $n$ pour lesquels $x \lfloor x \rfloor = n$ n'a pas de solution sont
exactement 2, 6, 12, 20, 30, ..., les termes $a(m)$ de A002378 avec $m \ge 1$. C'est le commentaire.

## Remarques

Ces remarques ne servent pas aux théorèmes.

**Le terme $a(0) = 0$.** Le commentaire le met de côté, à juste titre : $n = 0$ est atteint, par tout $x$ tel que
$0 \le x < 1$ (lemme 1 (b)).

**Les $x$ négatifs sont nécessaires.** D'après le théorème 1, les entiers $n$ atteints par un $x$ strictement positif sont ceux
tels que $m^2 \le n < m^2 + m$, et les entiers tels que $m^2 - m < n < m^2$ ne sont atteints que par un $x$ négatif.
Le plus petit d'entre eux est l'exemple du commentaire : $n = 3$, $m = 2$, $x = -3/2$. Si l'on se limite aux $x$
strictement positifs, les entiers non atteints sont 2, 3, 6, 7, 8, 12, 13, 14, 15, 20, ..., un ensemble plus grand que celui des
nombres oblongs.

**Carrés parfaits.** D'après le théorème 1, un entier $n \ge 1$ a deux solutions si et seulement si $n = m^2$, et
au plus une solution sinon. Or $n = m^2$ signifie que $n$ est un carré parfait : si $n = M^2$ avec $M \ge 1$, alors
$M(M-1) < n \le M(M+1)$, donc $M = m$ d'après le lemme 3. Les entiers qui ont deux solutions sont donc les carrés
parfaits.

**Aucune valeur strictement négative.** D'après le lemme 1, $f(x) \ge 0$ pour tout réel $x$, donc $x \lfloor x \rfloor = n$ n'a
pas de solution quand $n$ est un entier strictement négatif.

## Vérification numérique

[`scripts/verify.py`](scripts/verify.py) vérifie les lemmes 1, 2 et 3 sur des points choisis et les théorèmes 1 et 2
sur un intervalle fini de valeurs de $n$, en arithmétique exacte. C'est une vérification, pas une preuve : la preuve
est le texte ci-dessus.

## Travaux antérieurs

Vérifié le 11 décembre 2026 dans la fiche [A002378](https://oeis.org/A002378).

- Le commentaire est formulé comme une observation (« It appears », « il semble »). La fiche n'en donne pas de
  preuve, et aucun autre commentaire ni aucune autre formule de la fiche n'énonce le résultat.
- La fiche renvoie à un article de l'auteur du commentaire, paru après celui-ci : Lee Melvin Peralta, « Solutions
  to the Equation [x]x = n », The Mathematics Teacher, vol. 111, n° 2 (octobre 2017), p. 150-154,
  [doi:10.5951/mathteacher.111.2.0150](https://doi.org/10.5951/mathteacher.111.2.0150). Son titre est l'équation
  étudiée ici. Il n'a pas pu être lu pour cette rédaction (la page de l'éditeur en a refusé l'accès) : on ne sait
  donc pas ici quels énoncés il démontre ; il contient très probablement ce résultat.

Le résultat est élémentaire et aucune priorité n'est revendiquée. La preuve ci-dessus a été écrite sans cet article.
