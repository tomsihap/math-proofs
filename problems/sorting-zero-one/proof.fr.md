# Le principe du zéro-un pour les réseaux de tri

[English](proof.md) · **Français**

## Énoncé

L'article de Wikipédia [Sorting network](https://en.wikipedia.org/wiki/Sorting_network), dans sa section « Zero-one
principle », énonce le résultat ainsi
([révision du 15 août 2026](https://en.wikipedia.org/w/index.php?title=Sorting_network&oldid=1369584670)) :

> The zero-one principle states that, if a sorting network can correctly sort all $2^n$ sequences of zeros and ones,
> then it is also valid for arbitrary ordered inputs.

C'est un résultat classique, avec une preuve classique. Rien ici n'est nouveau : ce fichier est une rédaction complète
de cette preuve, et les sources sont créditées dans la dernière section.

Dans la phrase de la source, « sorting network » (réseau de tri) désigne un réseau de comparateurs à $n$ fils dont on
ne sait pas encore s'il trie, et « valid for arbitrary ordered inputs » signifie qu'il trie toute liste de $n$
valeurs comparables entre elles, que certaines valeurs soient égales ou non. Avec les définitions de la section
suivante, l'énoncé précis démontré ici est le suivant.

**Théorème (principe du zéro-un).** Soit $N$ un réseau de comparateurs à $n$ fils. Les deux propriétés suivantes sont
équivalentes.

- (a) $N$ trie chacune des $2^n$ entrées dont les valeurs sont des zéros et des uns.
- (b) $N$ trie toutes les entrées : pour tout ensemble totalement ordonné $S$, toute liste de $n$ éléments de $S$,
  avec ou sans valeurs répétées, ressort triée.

Que (a) implique (b), c'est la phrase de la source. Que (b) implique (a), c'en est la réciproque, et elle est
immédiate.

**Corollaire.** Les propriétés (a) et (b) sont aussi équivalentes à :

- (c) $N$ trie chacun des $n!$ arrangements des entiers $1, 2, \dots, n$.

## Cadre

**Ensemble totalement ordonné.** Un ensemble totalement ordonné est un ensemble $S$ muni d'une relation $\le$ telle
que, pour tous $x$, $y$, $z$
dans $S$ :

- $x \le x$ ;
- si $x \le y$ et $y \le x$, alors $x = y$ ;
- si $x \le y$ et $y \le z$, alors $x \le z$ ;
- $x \le y$ ou $y \le x$ (deux éléments quelconques peuvent être comparés).

Les nombres entiers, les nombres réels et les mots dans l'ordre du dictionnaire forment des ensembles totalement
ordonnés. C'est aussi le cas de l'ensemble
$\lbrace 0, 1 \rbrace$ avec $0 \le 0$, $0 \le 1$ et $1 \le 1$. On écrit $x < y$, ou $y > x$, lorsque $x \le y$ et
$x \ne y$.

**Fait O.** Pour $x$, $y$ dans $S$, dire que « $x \le y$ est faux » revient à dire que « $x > y$ ».

*Preuve.* Si $x \le y$ est faux, alors $y \le x$ puisque deux éléments quelconques peuvent être comparés. De plus
$x \ne y$ : si $x$
et $y$ étaient égaux, $x \le y$ serait $x \le x$, qui est vrai. Donc $y < x$. Réciproquement, si $y < x$, alors
$y \le x$ et $x \ne y$ ; si $x \le y$ était vrai, la deuxième règle donnerait $x = y$. Donc $x \le y$ est faux.
$\blacksquare$

**Minimum et maximum.** Pour $x$, $y$ dans $S$, on pose $\min(x, y) = x$ et $\max(x, y) = y$ si $x \le y$ ; sinon on
pose
$\min(x, y) = y$ et $\max(x, y) = x$.

**Fait M.** Si $u \le v$, alors $\min(u, v) = \min(v, u) = u$ et $\max(u, v) = \max(v, u) = v$.

*Preuve.* La définition donne aussitôt $\min(u, v) = u$ et $\max(u, v) = v$. Pour $\min(v, u)$ et $\max(v, u)$, il y
a deux cas. Si $v \le u$, alors $u = v$ d'après la deuxième règle, et la définition donne $\min(v, u) = v = u$ et
$\max(v, u) = u = v$. Si $v \le u$ est faux, la définition donne $\min(v, u) = u$ et $\max(v, u) = v$.
$\blacksquare$

**Entrées.** On fixe un entier $n \ge 1$, le nombre de fils. Les fils sont numérotés $0, 1, \dots, n-1$. Une entrée à
valeurs dans $S$ est une liste $a = (a_0, a_1, \dots, a_{n-1})$ d'éléments de $S$ : le fil $k$ porte la valeur $a_k$.
La même valeur peut apparaître sur plusieurs fils. Il y a $2^n$ entrées à valeurs dans $\lbrace 0, 1 \rbrace$,
puisque chacun des $n$ fils porte 0 ou 1.

**Comparateur.** Un comparateur est un couple $(i, j)$ de numéros de fils avec $0 \le i < j \le n-1$. Il transforme
une entrée $a$
en la liste $a'$ donnée par

$$a'_i = \min(a_i, a_j), \qquad a'_j = \max(a_i, a_j),$$

et $a'_k = a_k$ pour tout autre fil $k$. Autrement dit : il regarde les valeurs des fils $i$ et $j$ et les échange
lorsqu'elles sont dans le mauvais ordre.

**Réseau de comparateurs.** Un réseau de comparateurs à $n$ fils est une liste finie de comparateurs
$C_1, C_2, \dots, C_m$,
avec $m \ge 0$. Pour une entrée $a$, la sortie $N(a)$ est la liste obtenue à partir de $a$ en appliquant $C_1$, puis
$C_2$, et ainsi
de suite jusqu'à $C_m$. Avec $m = 0$, $N(a) = a$. Un réseau est une liste de couples de numéros de fils et rien
d'autre : le
même réseau reçoit des entrées à valeurs dans n'importe quel ensemble totalement ordonné.

**Liste triée.** Une liste $b = (b_0, \dots, b_{n-1})$ est triée si $b_k \le b_{k+1}$ pour tout $k$ tel que
$0 \le k \le n-2$.
Le réseau $N$ trie l'entrée $a$ si $N(a)$ est triée. D'après le lemme 1 ci-dessous, $N(a)$ porte toujours les valeurs
de
$a$, chacune sur autant de fils que dans $a$. Ainsi, « $N$ trie $a$ » signifie que $N(a)$ est la liste $a$ remise en
ordre, de la
plus petite valeur à la plus grande, ce que veut dire « correctly sort » (trier correctement) dans la source.

**Application croissante.** Soient $S$ et $T$ des ensembles totalement ordonnés. Une application $f$ de $S$ dans $T$
est croissante si $x \le y$
implique $f(x) \le f(y)$. Elle peut envoyer des éléments différents sur le même élément. Pour une entrée $a$ à valeurs
dans $S$,
on écrit $f(a) = (f(a_0), \dots, f(a_{n-1}))$ : c'est une entrée à valeurs dans $T$.

**Seuil.** Pour un élément $t$ de $S$, l'application à seuil $f_t$ de $S$ dans $\lbrace 0, 1 \rbrace$ est définie par
$f_t(x) = 0$ si $x \le t$, et $f_t(x) = 1$ sinon, c'est-à-dire, d'après le fait O, si $x > t$. Elle remplace chaque
valeur par
la réponse à la question « est-elle strictement plus grande que $t$ ? » : 1 pour oui, 0 pour non.

## Lemmes

**Lemme 1 (un réseau ne fait que déplacer les valeurs).** Pour tout réseau de comparateurs $N$ à $n$ fils et toute
entrée $a$, il existe
une permutation $\pi$ des numéros de fils $0, \dots, n-1$ telle que $N(a) _k = a _{\pi(k)}$ pour tout fil $k$.

*Preuve.* Pour un comparateur $(i, j)$ et une entrée $a$ : si $a_i \le a_j$, la sortie est $a$ elle-même, et $\pi$ est
l'identité. Sinon la sortie $a'$ vérifie $a'_i = a_j$, $a'_j = a_i$ et $a'_k = a_k$ ailleurs, et $\pi$ est la
permutation qui échange $i$ et $j$.

Pour un réseau $C_1, \dots, C_m$, on raisonne par récurrence sur $m$. Pour $m = 0$, $N(a) = a$ et $\pi$ est
l'identité. Pour
$m \ge 1$, soit $N'$ le réseau $C_1, \dots, C_{m-1}$ et $b = N'(a)$. Par hypothèse de récurrence, il existe une
permutation $\pi$
telle que $b_k = a _{\pi(k)}$ pour tout $k$, et d'après le cas d'un seul comparateur il existe une permutation $\rho$
telle que
$N(a) _k = C_m(b) _k = b _{\rho(k)}$ pour tout $k$. Alors $N(a) _k = a _{\pi(\rho(k))}$, et l'application qui envoie $k$
sur
$\pi(\rho(k))$ est une permutation. $\blacksquare$

**Lemme 2 (un comparateur et une application croissante).** Soit $f$ une application croissante de $S$ dans $T$. Pour
tous $x$, $y$ dans $S$,

$$f(\min(x, y)) = \min(f(x), f(y)), \qquad f(\max(x, y)) = \max(f(x), f(y)).$$

*Preuve.* Si $x \le y$, on pose $u = x$ et $v = y$. Sinon $y \le x$, puisque deux éléments quelconques peuvent être
comparés ; on pose
$u = y$ et $v = x$. Dans les deux cas $u \le v$, et le couple $(x, y)$ est $(u, v)$ ou $(v, u)$. D'après le fait M,
$\min(x, y) = u$ et $\max(x, y) = v$.

Comme $f$ est croissante, $f(u) \le f(v)$, et le couple $(f(x), f(y))$ est $(f(u), f(v))$ ou $(f(v), f(u))$.
D'après le fait M
dans $T$, $\min(f(x), f(y)) = f(u)$ et $\max(f(x), f(y)) = f(v)$.

Ainsi $f(\min(x, y)) = f(u) = \min(f(x), f(y))$ et $f(\max(x, y)) = f(v) = \max(f(x), f(y))$. $\blacksquare$

**Lemme 3 (un réseau et une application croissante).** Soit $f$ une application croissante de $S$ dans $T$, soit $N$
un réseau de comparateurs à $n$ fils et soit $a$ une entrée à valeurs dans $S$. Alors

$$N(f(a)) = f(N(a)).$$

Autrement dit : remplacer chaque valeur par son image puis faire tourner le réseau donne la même liste que faire
tourner le
réseau puis remplacer chaque valeur par son image.

*Preuve.* D'abord pour un comparateur $C = (i, j)$ : il s'agit de montrer que $C(f(a)) = f(C(a))$. Sur le fil $i$,
d'après le lemme 2,

$$C(f(a))_i = \min(f(a_i), f(a_j)) = f(\min(a_i, a_j)) = f(C(a)_i).$$

Sur le fil $j$, de la même façon, $C(f(a))_j = \max(f(a_i), f(a_j)) = f(\max(a_i, a_j)) = f(C(a)_j)$. Sur tout autre
fil $k$, les deux listes portent $f(a_k)$.

Passons à un réseau $C_1, \dots, C_m$, par récurrence sur $m$. Pour $m = 0$, les deux membres valent $f(a)$. Pour
$m \ge 1$, soit
$N'$ le réseau $C_1, \dots, C_{m-1}$, de sorte que $N(c) = C_m(N'(c))$ pour toute entrée $c$. Alors

$$N(f(a)) = C_m(N'(f(a))) = C_m(f(N'(a))) = f(C_m(N'(a))) = f(N(a)).$$

La deuxième égalité est l'hypothèse de récurrence, et la troisième est le cas d'un seul comparateur, appliqué à
l'entrée $N'(a)$. $\blacksquare$

**Lemme 4 (une application à seuil est croissante).** Pour tout $t$ dans $S$, l'application $f_t$ est croissante.

*Preuve.* Soient $x \le y$ dans $S$. Si $x \le t$, alors $f_t(x) = 0$, et $0 \le f_t(y)$, que $f_t(y)$ vaille 0 ou 1.
Si
$x \le t$ est faux, alors $f_t(x) = 1$. Dans ce cas $y \le t$ est faux aussi : sinon $x \le y$ et $y \le t$
donneraient
$x \le t$ d'après la troisième règle. Donc $f_t(y) = 1$, et $f_t(x) \le f_t(y)$. $\blacksquare$

## Preuve du théorème

**Proposition (d'une entrée qui échoue à des zéros et des uns qui échouent).** Soit $N$ un réseau de comparateurs à
$n$ fils, $a$ une entrée à valeurs dans un ensemble totalement ordonné $S$, et $b = N(a)$. Supposons que
$b_k > b_{k+1}$ pour un certain
$k$ tel que $0 \le k \le n-2$. On pose $t = b_{k+1}$. Alors $f_t(a)$ est une entrée formée de zéros et de uns, et sa
sortie
$N(f_t(a))$ porte 1 sur le fil $k$ et 0 sur le fil $k+1$. En particulier, $N$ ne trie pas $f_t(a)$.

*Preuve.* L'application $f_t$ est croissante d'après le lemme 4, donc le lemme 3 donne $N(f_t(a)) = f_t(b)$. Sur le
fil $k+1$, cette liste
porte $f_t(b_{k+1}) = 0$, car $b_{k+1} \le t$ : en effet $t = b_{k+1}$ et $b_{k+1} \le b_{k+1}$. Sur le fil $k$
elle porte $f_t(b_k) = 1$, car $b_k > b_{k+1} = t$, ce qui d'après le fait O dit que $b_k \le t$ est faux. Comme
$1 \le 0$ est faux, la liste $N(f_t(a))$ n'est pas triée. $\blacksquare$

**Preuve que (a) implique (b).** Supposons que $N$ trie toutes les entrées formées de zéros et de uns. Soit $S$ un
ensemble totalement
ordonné et $a$ une entrée à valeurs dans $S$, et posons $b = N(a)$. Supposons que $b$ ne soit pas triée. Par la
définition d'une liste
triée, il existe un $k$ tel que $0 \le k \le n-2$ pour lequel $b_k \le b_{k+1}$ est faux, c'est-à-dire
$b_k > b_{k+1}$ d'après le
fait O. La proposition fournit alors une entrée formée de zéros et de uns que $N$ ne trie pas, contre l'hypothèse.
Donc
$b$ est triée. $\blacksquare$

**Preuve que (b) implique (a).** L'ensemble $\lbrace 0, 1 \rbrace$ est totalement ordonné, donc (a) est le cas
$S = \lbrace 0, 1 \rbrace$ de (b). $\blacksquare$

## Preuve du corollaire

Un arrangement de $1, 2, \dots, n$ est une entrée dans laquelle chacun de ces entiers apparaît sur exactement un fil.
Il y
en a $n!$.

**(b) implique (c).** Un arrangement est une entrée à valeurs dans les entiers, qui forment un ensemble totalement
ordonné.

**(c) implique (a).** Supposons que $N$ trie tous les arrangements, et soit $a$ une entrée formée de zéros et de uns.
Soit $z$
le nombre de fils sur lesquels $a$ porte 0, de sorte que $0 \le z \le n$. On construit un arrangement $p$ comme suit :
les fils où
$a$ porte 0, pris dans l'ordre croissant de leurs numéros, reçoivent $1, 2, \dots, z$ ; les fils où $a$ porte 1,
pris dans l'ordre croissant de leurs numéros, reçoivent $z+1, \dots, n$. Alors $p_w \le z$ sur les fils $w$ où
$a_w = 0$, et $p_w > z$ sur les fils où $a_w = 1$. Avec l'application à seuil $f_z$ sur les entiers, cela s'écrit
$f_z(p_w) = a_w$ pour tout fil $w$, c'est-à-dire $f_z(p) = a$.

D'après (c), la liste $c = N(p)$ est triée : $c_k \le c_{k+1}$ pour tout $k$. L'application $f_z$ est croissante
d'après le lemme 4, donc
$f_z(c_k) \le f_z(c_{k+1})$ pour tout $k$ : la liste $f_z(c)$ est triée. D'après le lemme 3,

$$N(a) = N(f_z(p)) = f_z(N(p)) = f_z(c).$$

Donc $N$ trie $a$.

**(a) implique (b)**, c'est le théorème. Les trois propriétés sont donc équivalentes. $\blacksquare$

## L'exemple

Prenons $n = 4$ et le réseau $E_5$ formé des cinq comparateurs

$$(0, 1), \quad (2, 3), \quad (0, 2), \quad (1, 3), \quad (1, 2),$$

et soit $E_4$ le même réseau privé de son dernier comparateur $(1, 2)$. Tous les nombres de cette section sont
calculés par [`scripts/verify.py`](scripts/verify.py).

**Les 16 entrées formées de zéros et de uns.** Les listes sont écrites sans virgules : 0110 est l'entrée
$(0, 1, 1, 0)$.

| Entrée | Sortie de $E_5$ | Sortie de $E_4$ |
|---|---|---|
| 0000 | 0000 | 0000 |
| 0001 | 0001 | 0001 |
| 0010 | 0001 | 0001 |
| 0011 | 0011 | 0011 |
| 0100 | 0001 | 0001 |
| 0101 | 0011 | 0101, pas triée |
| 0110 | 0011 | 0101, pas triée |
| 0111 | 0111 | 0111 |
| 1000 | 0001 | 0001 |
| 1001 | 0011 | 0101, pas triée |
| 1010 | 0011 | 0101, pas triée |
| 1011 | 0111 | 0111 |
| 1100 | 0011 | 0011 |
| 1101 | 0111 | 0111 |
| 1110 | 0111 | 0111 |
| 1111 | 1111 | 1111 |

**Le réseau $E_5$.** Il trie les 16 entrées formées de zéros et de uns. D'après le théorème, il trie toutes les
entrées. Le script
le confirme sur les 24 arrangements de 1, 2, 3, 4 et sur les 256 entrées à valeurs dans 1, 2, 3, 4.

**Le réseau $E_4$.** Il ne trie pas l'entrée $a = (3, 1, 4, 2)$ : la sortie est $b = (1, 3, 2, 4)$, avec
$b_1 = 3 > b_2 = 2$. La proposition, avec $k = 1$ et $t = b_2 = 2$, remplace chaque valeur $x$ par 1 si $x > 2$ et par
0 sinon. L'entrée devient $f_2(a) = (1, 0, 1, 0)$, et sa sortie est $(0, 1, 0, 1)$, avec 1 sur le fil 1 et
0 sur le fil 2 : une entrée formée de zéros et de uns que $E_4$ ne trie pas. Le lemme 3 se lit à chaque étape du
réseau : chaque liste de la colonne de droite est la liste de la colonne du milieu passée par $f_2$.

| Étape | Valeurs | Après le seuil $x > 2$ |
|---|---|---|
| entrée | 3, 1, 4, 2 | 1, 0, 1, 0 |
| après $(0, 1)$ | 1, 3, 4, 2 | 0, 1, 1, 0 |
| après $(2, 3)$ | 1, 3, 2, 4 | 0, 1, 0, 1 |
| après $(0, 2)$ | 1, 3, 2, 4 | 0, 1, 0, 1 |
| après $(1, 3)$ | 1, 3, 2, 4 | 0, 1, 0, 1 |

Le cinquième comparateur $(1, 2)$ de $E_5$ transforme ces deux listes en $(1, 2, 3, 4)$ et $(0, 0, 1, 1)$.

Au total, $E_4$ échoue sur 4 des 16 entrées formées de zéros et de uns (0101, 0110, 1001 et 1010), sur 16 des 24
arrangements de 1, 2, 3, 4, et sur 104 des 256 entrées à valeurs dans 1, 2, 3, 4. Pour toutes ces entrées, une
sortie de $E_4$ qui n'est pas triée n'est en désordre qu'entre les fils 1 et 2.

## Remarques

Ces remarques ne sont nécessaires ni au théorème ni au corollaire.

**Combien de tests.** La source compare les $2^n$ entrées formées de zéros et de uns aux $n!$ arrangements, et dit
que $2^n$ est plus petit que $n!$ pour tout $n \ge 4$. En effet $2^4 = 16 < 24 = 4!$, et si $2^n < n!$ pour un certain
$n \ge 4$, alors $2^{n+1} = 2 \cdot 2^n < 2 \cdot n! \le (n+1) \cdot n! = (n+1)!$. Pour $n = 1, 2, 3$, c'est
l'inverse : 2, 4, 8 contre 1, 2, 6. Pour $n = 8$, les deux nombres sont 256 et 40 320.

**Ce sont les comparateurs qui font que cela marche.** La preuve utilise une seule propriété du comparateur, le
lemme 2. Une porte dépourvue
de cette propriété n'obéit pas forcément au principe. Par exemple, avec des valeurs entières, une porte qui échange
les valeurs
$x$ du fil $i$ et $y$ du fil $j$ seulement quand $x = y + 1$ agit sur les zéros et les uns exactement comme un
comparateur. Le réseau $E_5$
construit avec de telles portes trie les 16 entrées formées de zéros et de uns, et laisse $(3, 1, 4, 2)$ tel quel.

**Le choix du seuil compte.** Dans la proposition, le seuil est la plus petite des deux valeurs qui sont
en désordre. Pour $E_4$ et $a = (3, 1, 4, 2)$, le seuil pris égal à la plus grande, $t = b_1 = 3$, donne l'entrée
$(0, 0, 1, 0)$, que $E_4$ trie.

**Essayer moins d'entrées de zéros et de uns ne suffit pas.** $E_4$ trie les 10 entrées formées de zéros et de uns qui n'ont pas
exactement deux
uns, et ce n'est pas un réseau de tri.

## Vérification numérique

[`scripts/verify.py`](scripts/verify.py) vérifie les quatre lemmes, la proposition, le théorème et le corollaire par
le calcul, et affiche les nombres de l'exemple. Pour $n \le 4$, il couvre tous les réseaux de comparateurs, de
longueur quelconque, sur toutes les entrées à valeurs dans 0, 1, 2, 3 : il construit tous les comportements qu'un tel
réseau peut avoir
(1, 2, 11 et 261 pour $n = 1, 2, 3, 4$), et pour chaque $n$ exactement l'un d'eux trie. Pour $n = 5$, il construit
les 43 337 comportements sur les entrées formées de zéros et de uns et teste un réseau pour chacun. Pour 5 à 10 fils,
il teste des réseaux
de tri, et les mêmes réseaux privés d'un comparateur. Ses dernières vérifications sont les contrôles cités dans les
remarques. C'est une vérification, pas une preuve : la preuve est le texte ci-dessus.

## Travaux antérieurs

Vérifiés le 12 décembre 2026.

- La source est l'article de Wikipédia [Sorting network](https://en.wikipedia.org/wiki/Sorting_network), section
  « Zero-one principle ». Il donne une esquisse de la preuve avec les deux mêmes ingrédients qu'ici : un comparateur
  peut être
  échangé avec une application croissante (lemme 2, puis lemme 3 par récurrence), et une application à seuil
  transforme une entrée qui n'est
  pas triée en des zéros et des uns qui ne sont pas triés. L'esquisse prend deux valeurs que le réseau laisse dans le
  mauvais ordre et place le seuil à la plus petite ; la proposition ci-dessus fait de même avec deux fils voisins de
  la sortie.
- Pour cette section, l'article cite T. H. Cormen, C. E. Leiserson et R. L. Rivest, *Introduction to Algorithms*,
  1re édition, MIT Press et McGraw-Hill, 1990, p. 640-641.
- Pour les réseaux de tri en général, l'article cite D. E. Knuth, *The Art of Computer Programming, Volume 3:
  Sorting and Searching*, 2e édition, Addison-Wesley, 1997, section 5.3.4, « Networks for Sorting », p. 219-247.

Aucun de ces deux livres n'a été ouvert pour cette rédaction : les deux références sont données telles que l'article
les donne. Le résultat est
classique et aucune priorité n'est revendiquée. L'énoncé sur les $n!$ arrangements (le corollaire) est implicite dans
la source, qui présente les $2^n$ entrées formées de zéros et de uns comme un remplacement du test de tous les
arrangements.
