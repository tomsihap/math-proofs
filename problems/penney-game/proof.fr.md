# Le jeu de Penney avec des mots de trois lancers

[English](proof.md) · **Français**

## Énoncé

L'article de Wikipédia [Penney's game](https://en.wikipedia.org/wiki/Penney%27s_game) décrit le jeu ainsi
([révision du 28 novembre 2026](https://en.wikipedia.org/w/index.php?title=Penney%27s_game&oldid=1388524399)) :

> Player A selects a sequence of heads and tails (of length 3 or larger), and shows this sequence to player B.
> Player B then selects another sequence of heads and tails of the same length. Subsequently, a fair coin is tossed
> until either player A's or player B's sequence appears as a consecutive subsequence of the coin toss outcomes.
> The player whose sequence appears first wins.

Sa section « Analysis of the three-bit game » énonce ensuite :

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

C'est un résultat classique. Rien ici n'est nouveau : ce fichier est la rédaction complète d'une preuve, et les
sources sont créditées dans la dernière section.

Ce fichier ne porte que sur les suites de longueur 3. Avec les définitions de la section suivante, il démontre les
deux énoncés suivants.

**Théorème 1 (le tableau de la source).** On utilise une pièce équilibrée. Le premier joueur choisit un mot
$s_1 s_2 s_3$ de trois lettres H (face) et T (pile), et le second joueur répond par le mot
$\overline{s_2} s_1 s_2$, où
$\overline{s_2}$ est la lettre qui n'est pas $s_2$. Alors le second joueur gagne avec une probabilité strictement
supérieure à
$1/2$. Pour les huit choix du premier joueur, la réponse, la probabilité que le second joueur gagne et les chances
en faveur du second joueur sont :

| Premier joueur | Second joueur | Probabilité que le second joueur gagne | Chances en faveur du second joueur |
|---|---|---|---|
| HHH | THH | 7/8 | 7 contre 1 |
| HHT | THH | 3/4 | 3 contre 1 |
| HTH | HHT | 2/3 | 2 contre 1 |
| HTT | HHT | 2/3 | 2 contre 1 |
| THH | TTH | 2/3 | 2 contre 1 |
| THT | TTH | 2/3 | 2 contre 1 |
| TTH | HTT | 3/4 | 3 contre 1 |
| TTT | HTT | 7/8 | 7 contre 1 |

**Théorème 2 (la meilleure réponse).** Pour chacun des huit choix du premier joueur, la réponse du théorème 1 donne
au second joueur une probabilité de gagner strictement plus grande que chacune des six autres réponses.

Le théorème 1 est le tableau de la source et sa règle. Le théorème 2 précise ce que la source entend par « can
optimize their odds » : parmi les sept mots que le second joueur peut choisir, celui du tableau est un des
meilleurs. Il ajoute que la meilleure réponse est la seule, ce que la source ne dit pas.

**Ce qui n'est pas démontré ici.** Pour les suites de longueur supérieure à 3, le même article dit que le second
joueur garde un avantage, que les meilleures réponses s'obtiennent en plaçant une lettre devant les premières
lettres de la suite du premier joueur (il cite Guibas et Odlyzko, 1981), et que le premier joueur a un meilleur
choix (il cite Csirik, 1992). Ces énoncés sont cités, et non démontrés ici : toutes les preuves ci-dessous
concernent la longueur 3.

## Cadre

**Mots.** Un mot est une liste finie de lettres H (face) et T (pile), écrites sans virgules. Un mot $x$ de
longueur $n$ s'écrit $x = x_1 x_2 \dots x_n$, et $x_i$ est sa lettre à la place $i$. Il y a un seul mot de longueur
0, le mot vide.

**Lancers.** Un mot de longueur $n$ représente les résultats des $n$ premiers lancers. La pièce est équilibrée et
les lancers sont indépendants : chacun des $2^n$ mots de longueur $n$ a la probabilité $1/2^n$. La probabilité que
les
$n$ premiers lancers forment un mot d'un ensemble donné est donc le nombre de mots de l'ensemble divisé par $2^n$,
appelé ci-dessous la proportion de ces mots parmi les mots de longueur $n$.

**Motifs.** Dans toute la suite, $A$ et $B$ sont deux mots différents de longueur 3, les motifs : $A$ est le mot du
premier joueur et $B$ le mot du second joueur.

**Occurrences.** Un motif $P$ apparaît dans un mot $x$ de longueur $n$ à la position $i$, où $1 \le i \le n-2$, si
$x_i x_{i+1} x_{i+2} = P$. Comme $A$ et $B$ sont différents, au plus l'un d'eux apparaît à une position donnée. Une
occurrence dans $x$ est une occurrence de $A$ ou de $B$. Si $x$ a une occurrence, sa première occurrence est celle
dont la position est la plus petite.

**Gagnant.** Un mot est indécis s'il n'a aucune occurrence. Sinon, il est gagné par le motif de sa première
occurrence : gagné par $A$, ou gagné par $B$. C'est la règle du jeu : les deux motifs ont la même longueur,
l'occurrence qui est complétée en premier est donc celle qui commence en premier.

**Fait E (une partie décidée reste décidée).** Soient $x$ un mot de longueur $n$ et $y$ un mot de longueur au moins
$n$ dont les $n$ premières lettres sont celles de $x$. Si $x$ est gagné par $A$, alors $y$ est gagné par $A$, et de
même pour $B$.

*Preuve.* Une occurrence dans $y$ à une position $i$ telle que $i + 2 \le n$ n'utilise que des lettres de $x$ :
c'est donc une occurrence dans $x$ du même motif à la même position, et toute occurrence dans $x$ est une
occurrence dans $y$. Soit $i_0$ la position de la première occurrence dans $x$. C'est une occurrence dans $y$. Une
occurrence dans $y$ à une position
$i < i_0$ vérifierait $i + 2 < i_0 + 2 \le n$, ce serait donc une occurrence dans $x$ située avant la première. La
première occurrence dans $y$ est donc la première occurrence dans $x$. $\blacksquare$

**Les proportions.** Pour $n \ge 0$, soient $a_n$, $b_n$ et $u_n$ les proportions, parmi les $2^n$ mots de
longueur
$n$, des mots gagnés par $A$, des mots gagnés par $B$ et des mots indécis. Chaque mot est d'exactement une des
trois sortes, donc

$$a_n + b_n + u_n = 1.$$

Pour $n \le 2$, aucun motif ne tient dans le mot : $a_n = b_n = 0$ et $u_n = 1$. D'après le fait E, si $x$ de
longueur $n$ est gagné par $A$, les deux mots $x\mathrm{H}$ et $x\mathrm{T}$ de longueur $n+1$ sont gagnés par $A$,
et des mots $x$ différents donnent des mots de longueur $n+1$ différents. Le nombre de mots de longueur $n+1$
gagnés par $A$ est donc au moins le double du nombre de mots de longueur $n$ gagnés par $A$, c'est-à-dire
$a_{n+1} \ge a_n$. De la même façon, $b_{n+1} \ge b_n$. Une suite qui ne décroît jamais et reste inférieure à 1 a
une limite :

$$a = \lim_{n \to \infty} a_n, \qquad b = \lim_{n \to \infty} b_n.$$

**La probabilité de gagner.** On lance la pièce jusqu'à ce que la partie soit décidée. Le premier joueur gagne
exactement quand, pour un certain $n$, les $n$ premiers lancers forment un mot gagné par $A$ ; d'après le fait E,
cela reste alors vrai pour tout $n$ plus grand. La probabilité que ce soit vrai pour un $n$ donné est $a_n$ : c'est
la probabilité que le premier joueur ait gagné en $n$ lancers au plus. La probabilité que le premier joueur gagne
est la limite $a$ de ces nombres, et la probabilité que le second joueur gagne est $b$. La probabilité que la
partie soit encore indécise après $n$ lancers est $u_n$ ; le lemme 1 montre qu'elle tend vers 0.

Pour un lecteur qui connaît les probabilités sur les suites infinies de lancers : l'événement « le premier joueur
gagne » est la réunion, sur tous les $n$, des événements « les $n$ premiers lancers forment un mot gagné par $A$ ».
Ces événements croissent avec $n$ et ont pour probabilités $a_n$, la probabilité de leur réunion est donc
$\lim a_n$, par continuité d'une probabilité le long d'une suite croissante d'événements. Le nombre $a$ défini
ci-dessus est cette probabilité.

Quand il faut nommer les motifs, les mêmes nombres s'écrivent $a_n(A, B)$, $b_n(A, B)$, $a(A, B)$ et $b(A, B)$ :
le premier mot entre les parenthèses est le motif du premier joueur.

**Chances.** « Des chances de $r$ contre 1 en faveur du second joueur » signifie $b = r \cdot a$. Quand
$a + b = 1$, cela revient à
$b = r/(r+1)$ : des chances de 7, 3 et 2 contre 1 sont les probabilités $7/8$, $3/4$ et $2/3$.

**Échange.** Pour un mot $x$, le mot $\overline{x}$ est $x$ dans lequel chaque H est remplacé par T et chaque T par
H.

## Lemmes

**Lemme 1 (la partie se termine).** Soient $n \ge 0$, et $q$ le quotient de la division de $n$ par 3, de sorte que
$3q \le n < 3q + 3$. Alors

$$u_n \le \left(\frac{3}{4}\right)^{q}.$$

Par conséquent, $u_n$ tend vers 0 quand $n$ tend vers l'infini, et $a + b = 1$.

*Preuve.* Découpons les $3q$ premières lettres d'un mot de longueur $n$ en $q$ blocs de trois lettres : les places
1 à 3, les places 4 à 6, et ainsi de suite. Si le mot est indécis, aucun bloc n'est $A$ ni $B$, car un bloc égal à
un motif en est une occurrence. Il y a 8 mots de longueur 3, chaque bloc d'un mot indécis est donc l'un des 6 mots
de longueur 3 autres que $A$ et $B$, et les $n - 3q$ dernières lettres sont libres. Il y a donc au plus
$6^q \cdot 2^{n-3q}$
mots indécis de longueur $n$, et

$$u_n \le \frac{6^q \cdot 2^{n-3q}}{2^n} = \frac{6^q}{8^q} = \left(\frac{3}{4}\right)^{q}.$$

Quand $n$ grandit, $q$ grandit sans limite et $(3/4)^q$ tend vers 0, donc $u_n$ tend vers 0. Alors
$a + b = \lim (a_n + b_n) = \lim (1 - u_n) = 1$. $\blacksquare$

**Lemme 2 (échange de face et de pile).** Pour tout $n$,

$$a_n(\overline{A}, \overline{B}) = a_n(A, B), \qquad b_n(\overline{A}, \overline{B}) = b_n(A, B).$$

Par conséquent, $a(\overline{A}, \overline{B}) = a(A, B)$ et $b(\overline{A}, \overline{B}) = b(A, B)$.

*Preuve.* Un motif $P$ apparaît dans $x$ à la position $i$ exactement quand $\overline{P}$ apparaît dans
$\overline{x}$ à la position $i$. Donc $x$ est gagné par $A$ dans la partie de $A$ contre $B$ exactement quand
$\overline{x}$ est gagné par
$\overline{A}$ dans la partie de $\overline{A}$ contre $\overline{B}$, et il en va de même avec $B$ et
$\overline{B}$. L'échange envoie les mots de longueur $n$ sur les mots de longueur $n$, et l'appliquer deux fois
redonne le mot de départ : il associe donc deux à deux les mots de longueur $n$ gagnés par $A$ dans la première
partie et les mots de longueur $n$ gagnés par $\overline{A}$ dans la seconde : il y en a autant des uns que des
autres. Il en va de même pour $B$ et $\overline{B}$. Les limites s'ensuivent. $\blacksquare$

**Lemme 3 (décalage).** Soient $x$ un mot de longueur $n$ et $r$ un entier tel que $0 \le r \le n$. Supposons que
$x$ n'ait aucune occurrence aux positions $1, 2, \dots, r$. Soit $z$ le mot $x$ privé de ses $r$ premières lettres.
Alors $x$ est gagné par $A$ exactement quand $z$ est gagné par $A$, et $x$ est gagné par $B$ exactement quand $z$
est gagné par $B$.

*Preuve.* La lettre de $z$ à la place $i$ est la lettre de $x$ à la place $r + i$. Un motif apparaît donc dans $z$
à la position $i$ exactement quand il apparaît dans $x$ à la position $r + i$. Comme $x$ n'a aucune occurrence à
une position inférieure ou égale à $r$, ses occurrences sont exactement les occurrences de $z$, chacune décalée de
$r$ places vers la droite. Donc $x$ a une occurrence exactement quand $z$ en a une, et alors la première occurrence
de $x$ et la première occurrence de $z$ sont des occurrences du même motif. $\blacksquare$

## Preuve du théorème 1

**Quatre lignes suffisent.** La réponse de la règle au mot $\overline{s_1} \overline{s_2} \overline{s_3}$ est
$s_2 \overline{s_1} \overline{s_2}$, qui est l'échangé de $\overline{s_2} s_1 s_2$ : la règle envoie
$\overline{A}$ sur $\overline{B}$ quand elle envoie $A$ sur $B$. Les quatre dernières lignes du tableau sont les
échangées des quatre premières : THH et TTH sont les échangés de HTT et HHT, THT et TTH ceux de HTH et HHT, TTH et
HTT ceux de HHT et THH, TTT et HTT ceux de HHH et THH. D'après le lemme 2, les probabilités sont les mêmes dans une
ligne et dans son échangée. Il suffit donc de démontrer les lignes HHH, HHT, HTH et HTT.

Dans chacun des quatre cas ci-dessous, la preuve trouve $a$, la probabilité que le premier joueur gagne. Le lemme 1
donne alors $b = 1 - a$.

### HHH contre THH

Ici, $A$ est HHH et $B$ est THH.

**Affirmation.** Un mot de longueur au moins 3 est gagné par $A$ exactement quand il commence par HHH.

*Preuve.* Si $x$ commence par HHH, alors $A$ apparaît à la position 1, la plus petite qui soit, donc $x$ est gagné
par
$A$. Réciproquement, soit $x$ un mot gagné par $A$, et $i$ la position de sa première occurrence, une occurrence de
HHH. Supposons $i \ge 2$. Alors $x_i x_{i+1}$ est HH, et la lettre $x_{i-1}$ existe. Si $x_{i-1}$ est H, alors
$x_{i-1} x_i x_{i+1}$ est HHH : $A$ apparaît à la position $i - 1$. Si $x_{i-1}$ est T, alors
$x_{i-1} x_i x_{i+1}$ est
THH : $B$ apparaît à la position $i - 1$. Les deux cas contredisent le choix de $i$. Donc $i = 1$, et $x$ commence par
HHH.
$\blacksquare$

Pour $n \ge 3$, exactement $2^{n-3}$ mots de longueur $n$ commencent par HHH, donc $a_n = 1/8$. Par conséquent,
$a = 1/8$ et
$b = 7/8 = 7a$ : les chances sont de 7 contre 1 en faveur du second joueur.

### HHT contre THH

Ici, $A$ est HHT et $B$ est THH.

**Affirmation 1.** Un mot qui commence par HH n'est pas gagné par $B$.

*Preuve.* Soit $x$ un mot qui commence par HH, et supposons que $B$ apparaisse dans $x$ à une position $i$. Alors
$x_i$ est T. Soit $j$ la plus petite place telle que $x_j$ soit égal à T. Alors $j \le i$, et $j \ge 3$ car $x_1$
et $x_2$ sont H. Les lettres
$x_{j-2}$ et $x_{j-1}$ viennent avant le premier T, ce sont donc des H, et $x_{j-2} x_{j-1} x_j$ est HHT : $A$
apparaît à la position $j - 2$, et $j - 2 < i$. Donc aucune occurrence de $B$ n'est la première occurrence de $x$.
$\blacksquare$

**Affirmation 2.** Un mot de longueur au moins 2 qui ne commence pas par HH n'est pas gagné par $A$.

*Preuve.* Soit $x$ un tel mot, et supposons que $A$ apparaisse dans $x$ à une position $i$. Alors $x_i x_{i+1}$ est
HH. Soit $j$ la plus petite place telle que $x_j x_{j+1}$ soit égal à HH. Alors $j \le i$, et $j \ge 2$ car $x$ ne
commence pas par HH. La lettre $x_{j-1}$ est T : si c'était H, alors $x_{j-1} x_j$ serait HH, contre le choix de
$j$. Donc $x_{j-1} x_j x_{j+1}$ est THH : $B$ apparaît à la position $j - 1$, et $j - 1 < i$. Donc aucune
occurrence de $A$ n'est la première occurrence de $x$. $\blacksquare$

Soit $n \ge 2$. D'après l'affirmation 2, les mots de longueur $n$ gagnés par $A$ commencent par HH, et il y a
$2^{n-2}$ mots de longueur
$n$ qui commencent par HH : $a_n \le 1/4$. D'après l'affirmation 1, les mots de longueur $n$ gagnés par $B$ ne
commencent pas par HH, et il y a
$2^n - 2^{n-2}$ tels mots : $b_n \le 3/4$. À la limite, $a \le 1/4$ et $b \le 3/4$. Comme $a + b = 1$
d'après le lemme 1, $a = 1 - b \ge 1/4$. Par conséquent, $a = 1/4$ et $b = 3/4 = 3a$ : les chances sont de
3 contre 1.

### HTH contre HHT

Ici, $A$ est HTH et $B$ est HHT. Les deux motifs commencent par H.

Soit $n \ge 3$. Tout mot $x$ de longueur $n$ commence par T, par HH, par HTH ou par HTT, et par un seul des
quatre : ou bien $x_1$ est T ; ou bien $x_1$ est H et $x_2$ est H ; ou bien $x_1 x_2$ est HT et $x_3$ est H ou T.
Comptons les mots gagnés par $A$ dans chaque classe.

- *Mots qui commencent par T.* Écrivons $x = \mathrm{T}y$, où $y$ est de longueur $n - 1$. Il n'y a pas
  d'occurrence à la position 1, puisque les deux motifs commencent par H. D'après le lemme 3 avec $r = 1$, $x$ est
  gagné par $A$ exactement quand $y$ l'est. Comme $y$ peut être n'importe quel mot de longueur $n - 1$, cette
  classe contient $2^{n-1} a_{n-1}$ mots gagnés par $A$.
- *Mots qui commencent par HH.* Aucun n'est gagné par $A$. En effet, supposons que $A$ apparaisse dans $x$ à une
  position $i$. Alors
  $x_{i+1}$ est T. Soit $j$ la plus petite place telle que $x_j$ soit égal à T. Alors $j \le i + 1$, et $j \ge 3$
  car
  $x_1$ et $x_2$ sont H. Les lettres $x_{j-2}$ et $x_{j-1}$ viennent avant le premier T, donc
  $x_{j-2} x_{j-1} x_j$ est
  HHT : $B$ apparaît à la position $j - 2$, et $j - 2 < i$. Donc aucune occurrence de $A$ n'est la première
  occurrence.
- *Mots qui commencent par HTH.* Tous sont gagnés par $A$, qui apparaît à la position 1. Il y en a $2^{n-3}$.
- *Mots qui commencent par HTT.* Écrivons $x = \mathrm{HTT}y$, où $y$ est de longueur $n - 3$. Il n'y a pas
  d'occurrence à la position 1, où les trois lettres sont HTT, qui n'est pas un motif, ni aux positions 2 et 3, où
  la lettre est T. D'après le lemme 3 avec $r = 3$, $x$ est gagné par $A$ exactement quand $y$ l'est. Cette classe
  contient $2^{n-3} a_{n-3}$ mots gagnés par $A$.

En additionnant les quatre classes, $2^n a_n = 2^{n-1} a_{n-1} + 2^{n-3} + 2^{n-3} a_{n-3}$, c'est-à-dire

$$a_n = \frac{a_{n-1}}{2} + \frac{1}{8} + \frac{a_{n-3}}{8} \qquad (n \ge 3).$$

Quand $n$ tend vers l'infini, $a_n$, $a_{n-1}$ et $a_{n-3}$ tendent tous vers $a$. Donc $a = a/2 + 1/8 + a/8$,
c'est-à-dire
$3a/8 = 1/8$. Par conséquent, $a = 1/3$ et $b = 2/3 = 2a$ : les chances sont de 2 contre 1.

### HTT contre HHT

Ici, $A$ est HTT et $B$ est HHT. Les deux motifs commencent par H.

Pour $n \ge 0$, soit $h_n$ la proportion, parmi les $2^n$ mots de longueur $n$, des mots qui commencent par H et
sont gagnés par $A$.

Soit $n \ge 3$. Un mot de longueur $n$ qui commence par H commence par HH, par HTT ou par HTH, et par un seul des
trois.

- *Mots qui commencent par HH.* Aucun n'est gagné par $A$ : la deuxième lettre de $A$ est T, et le raisonnement est
  mot pour mot celui du cas HTH contre HHT.
- *Mots qui commencent par HTT.* Tous sont gagnés par $A$, qui apparaît à la position 1. Il y en a $2^{n-3}$.
- *Mots qui commencent par HTH.* Écrivons $x = \mathrm{HT}z$, où $z$ est de longueur $n - 2$ et commence par H. Il
  n'y a pas d'occurrence à la position 1, où les trois lettres sont HTH, qui n'est pas un motif, ni à la position
  2, où la lettre est T. D'après le lemme 3 avec $r = 2$, $x$ est gagné par $A$ exactement quand $z$ l'est. Comme
  $z$ peut être n'importe quel mot de longueur $n - 2$ qui commence par H, cette classe contient $2^{n-2} h_{n-2}$
  mots gagnés par $A$.

Par conséquent, $2^n h_n = 2^{n-3} + 2^{n-2} h_{n-2}$, c'est-à-dire

$$h_n = \frac{1}{8} + \frac{h_{n-2}}{4} \qquad (n \ge 3).$$

Soit maintenant $n \ge 1$. Un mot de longueur $n$ qui commence par T est $x = \mathrm{T}y$ avec $y$ de longueur
$n - 1$ ; comme précédemment, il n'y a pas d'occurrence à la position 1, et d'après le lemme 3 avec $r = 1$ le mot
$x$ est gagné par $A$ exactement quand
$y$ l'est. Donc $2^{n-1} a_{n-1}$ mots de longueur $n$ commencent par T et sont gagnés par $A$. Les autres mots
gagnés par $A$ commencent par H. Par conséquent, $2^n a_n = 2^{n-1} a_{n-1} + 2^n h_n$, c'est-à-dire

$$a_n = \frac{a_{n-1}}{2} + h_n \qquad (n \ge 1).$$

Donc $h_n = a_n - a_{n-1}/2$ tend vers $h = a - a/2 = a/2$ quand $n$ tend vers l'infini. À la limite, la première
relation donne $h = 1/8 + h/4$, c'est-à-dire $3h/4 = 1/8$ et $h = 1/6$. Par conséquent, $a = 2h = 1/3$ et
$b = 2/3 = 2a$ : les chances sont de 2 contre 1.

### Conclusion

Les quatre lignes HHH, HHT, HTH, HTT du tableau sont démontrées, avec $b = 7/8$, $3/4$, $2/3$, $2/3$, et les quatre
autres s'en déduisent par le lemme 2. Chacune de ces probabilités est strictement supérieure à $1/2$.
$\blacksquare$

## La règle de Conway pour les mots de longueur 3

Le théorème 2 a besoin de la probabilité $b$ pour toute paire de motifs. Une seule formule les donne toutes. Elle
est due à John Conway, et elle est énoncée et démontrée ici pour les mots de longueur 3.

**Nombres de Conway.** Soient $X$ et $Y$ des mots de longueur 3, égaux ou non. Pour $j = 1, 2, 3$, posons
$e_j(X, Y) = 1$ si les $j$ dernières lettres de $X$ sont, dans le même ordre, les $j$ premières lettres de $Y$, et
$e_j(X, Y) = 0$ sinon. Le nombre de Conway de $X$ et $Y$ (en anglais *leading number*) est

$$c(X, Y) = 4 e_3(X, Y) + 2 e_2(X, Y) + e_1(X, Y).$$

Conway le note $XY$. Il mesure comment une occurrence de $X$ peut se prolonger en une occurrence de $Y$. Deux faits
sont utilisés plus bas. D'abord, $e_3(X, X) = 1$, donc $c(X, X) \ge 4$. Ensuite, si $X$ et $Y$ sont différents,
alors
$e_3(X, Y) = 0$, donc $c(X, Y) \le 3$.

Exemple avec HHH et THH. Les dernières lettres de HHH sont H, HH, HHH et ses premières lettres sont les mêmes, donc
$c(\mathrm{HHH}, \mathrm{HHH}) = 4 + 2 + 1 = 7$. Les premières lettres de THH sont T, TH, THH, et aucun de ces
groupes n'est H, HH ou HHH, donc $c(\mathrm{HHH}, \mathrm{THH}) = 0$. Les dernières lettres de THH sont H, HH,
THH : seul le troisième groupe figure parmi T, TH, THH, donc $c(\mathrm{THH}, \mathrm{THH}) = 4$ ; les deux
premiers figurent parmi H, HH, HHH, donc
$c(\mathrm{THH}, \mathrm{HHH}) = 2 + 1 = 3$.

**Parties décidées à un lancer donné.** Pour $m \ge 0$ et $X$ l'un des deux motifs, soit $f_m(X)$ la proportion,
parmi les $2^m$ mots de longueur $m$, des mots dont la première occurrence est une occurrence de $X$ à la position
$m - 2$ : la partie est décidée par la dernière lettre du mot, en faveur de $X$. Pour $m \le 2$, il n'existe aucun
mot de ce genre, et $f_m(X) = 0$.

**Fait F.** Pour tout $m \ge 1$, $f_m(A) = a_m - a_{m-1}$ et $f_m(B) = b_m - b_{m-1}$.

*Preuve.* Pour $m \le 2$, tous ces nombres sont nuls. Soient $m \ge 3$, et $x$ un mot de longueur $m$ gagné par
$A$, avec sa première occurrence à la position $i$, de sorte que $i \le m - 2$. Si $i = m - 2$, alors $x$ est l'un
des mots comptés par
$f_m(A)$. Si $i \le m - 3$, la première occurrence n'utilise que les $m - 1$ premières lettres de $x$, et ces
lettres forment un mot gagné par $A$ : ses occurrences sont les occurrences de $x$ aux positions $m - 3$ ou
moins, et la première d'entre elles est à la position $i$. Réciproquement, d'après le fait E et sa preuve, si les
$m - 1$ premières lettres d'un mot de longueur $m$ forment un mot gagné par $A$, le mot est gagné par $A$ et sa
première occurrence est à une position $m - 3$ ou moins. Les mots de longueur $m$ gagnés par $A$ sont donc de deux
sortes, et aucun mot n'est des deux sortes à la fois : les mots comptés par $f_m(A)$, au nombre de
$2^m f_m(A)$, et les mots obtenus en ajoutant une lettre à un mot de longueur $m - 1$ gagné par $A$, au nombre de
$2 \cdot 2^{m-1} a_{m-1}$. Par conséquent, $2^m a_m = 2^m f_m(A) + 2^m a_{m-1}$. La même preuve vaut pour $B$.
$\blacksquare$

**Lemme 4 (l'identité de comptage).** Soit $Y$ l'un des deux motifs $A$, $B$. Pour tout $n \ge 0$,

$$u_n = \sum_{j=1}^{3} 2^j \left( e_j(A, Y) f_{n+j}(A) + e_j(B, Y) f_{n+j}(B) \right).$$

*Preuve.* Soit $W$ l'ensemble des mots $x$ de longueur $n + 3$ dont les $n$ premières lettres forment un mot
indécis et dont les trois dernières lettres sont $Y$. Un tel mot est un mot indécis de longueur $n$ suivi de $Y$,
et tout mot indécis de longueur $n$ en donne un. Donc $W$ contient $2^n u_n$ mots.

Soit $x$ un mot de $W$. Le motif $Y$ apparaît dans $x$ à la position $n + 1$, donc $x$ a une première occurrence, à
une position $i \le n + 1$. Une occurrence à une position $i \le n - 2$ n'utiliserait que les $n$ premières
lettres, qui forment un mot indécis. Donc $i$ vaut $n - 1$, $n$ ou $n + 1$ : écrivons $i = n + j - 2$ avec $j$
égal à 1, 2 ou 3. La dernière lettre de la première occurrence est alors à la place $n + j$. Pour $j = 1, 2, 3$ et
$X$ l'un des deux motifs, soit
$W(j, X)$ l'ensemble des mots de $W$ dont la première occurrence est une occurrence de $X$ à la position
$n + j - 2$. Tout mot de $W$ est dans exactement un de ces six ensembles.

**Affirmation.** L'ensemble $W(j, X)$ contient $e_j(X, Y) \cdot 2^{n+j} f_{n+j}(X)$ mots.

*Preuve de l'affirmation.* Si $n + j \le 2$, il n'y a pas de position $n + j - 2$ dans un mot : $W(j, X)$ est vide,
et
$f_{n+j}(X) = 0$. Supposons désormais $n + j \ge 3$.

Soit $x$ un mot de $W(j, X)$. Sa première occurrence remplit les places $n + j - 2$, $n + j - 1$, $n + j$ avec les
lettres de $X$, et le $Y$ final remplit les places $n + 1$, $n + 2$, $n + 3$. Les $j$ places
$n + 1, \dots, n + j$
sont communes aux deux : elles contiennent les $j$ dernières lettres de $X$, et elles contiennent les $j$ premières
lettres de $Y$. Donc
$e_j(X, Y) = 1$. Cela montre que $W(j, X)$ est vide quand $e_j(X, Y) = 0$, comme annoncé.

Supposons maintenant $e_j(X, Y) = 1$, et soit $t$ le mot formé des $3 - j$ dernières lettres de $Y$ (le mot vide
si $j = 3$). Appelons $V$ l'ensemble des mots de longueur $n + j$ dont la première occurrence est une occurrence de
$X$ à la position $n + j - 2$ ; il contient $2^{n+j} f_{n+j}(X)$ mots.

- Si $x$ est dans $W(j, X)$, soit $y$ le mot formé de ses $n + j$ premières lettres. Les occurrences de $y$ sont
  les occurrences de $x$ aux positions $n + j - 2$ ou moins, la première occurrence de $y$ est donc celle de $x$ :
  $y$ est dans
  $V$. De plus, $x$ est $y$ suivi de $t$, car les $3 - j$ dernières lettres de $x$ sont celles de $Y$.
- Si $y$ est dans $V$, soit $x$ le mot $y$ suivi de $t$, un mot de longueur $n + 3$. Ses places
  $n + 1, \dots, n + j$
  contiennent les $j$ dernières lettres de $y$, qui sont les $j$ dernières lettres de $X$, et donc, puisque
  $e_j(X, Y) = 1$, les
  $j$ premières lettres de $Y$ ; ses $3 - j$ dernières places contiennent les $3 - j$ dernières lettres de $Y$.
  Les trois dernières lettres de $x$ sont donc $Y$. Une occurrence dans les $n$ premières lettres de $x$ serait une
  occurrence dans $y$ à une position $n - 2$ ou moins, avant la première occurrence de $y$, qui est à la position
  $n + j - 2$. Les
  $n$ premières lettres de $x$ forment donc un mot indécis, et $x$ est dans $W$. Les occurrences de $x$ aux
  positions $n + j - 2$ ou moins sont celles de $y$, la première occurrence de $x$ est donc celle de $y$ : $x$ est
  dans $W(j, X)$. Et $y$ est le mot formé des $n + j$ premières lettres de $x$.

Les deux constructions sont réciproques l'une de l'autre, donc $W(j, X)$ et $V$ ont le même nombre de mots.
$\blacksquare$

En additionnant les nombres de mots des six ensembles, on obtient

$$2^n u_n = \sum_{j=1}^{3} \left( e_j(A, Y) 2^{n+j} f_{n+j}(A) + e_j(B, Y) 2^{n+j} f_{n+j}(B) \right).$$

En divisant par $2^n$, on obtient le lemme. $\blacksquare$

**Proposition (règle de Conway pour la longueur 3).** Pour deux motifs différents $A$ et $B$ de longueur 3,

$$a \cdot \left( c(A, A) - c(A, B) \right) = b \cdot \left( c(B, B) - c(B, A) \right).$$

Les deux parenthèses valent au moins 1, et

$$b = \frac{c(A, A) - c(A, B)}{\left( c(A, A) - c(A, B) \right) + \left( c(B, B) - c(B, A) \right)}.$$

Autrement dit : les chances en faveur du second joueur sont de $c(A, A) - c(A, B)$ contre $c(B, B) - c(B, A)$.

*Preuve.* Soient $M \ge 0$ et $j$ égal à 1, 2 ou 3. D'après le fait F,

$$\sum_{n=0}^{M} f_{n+j}(A) = \sum_{m=j}^{M+j} \left( a_m - a_{m-1} \right) = a_{M+j} - a_{j-1} = a_{M+j},$$

car $j - 1 \le 2$ et $a_0 = a_1 = a_2 = 0$. De la même façon, la somme des $f_{n+j}(B)$ est $b_{M+j}$. En
additionnant les identités du lemme 4 pour $n = 0, 1, \dots, M$, on obtient donc, pour $Y = A$ et pour $Y = B$,

$$\sum_{n=0}^{M} u_n = \sum_{j=1}^{3} 2^j \left( e_j(A, Y) a_{M+j} + e_j(B, Y) b_{M+j} \right).$$

Quand $M$ tend vers l'infini, $a_{M+j}$ tend vers $a$ et $b_{M+j}$ tend vers $b$, le membre de droite tend donc
vers

$$\sum_{j=1}^{3} 2^j \left( e_j(A, Y) a + e_j(B, Y) b \right) = 2 c(A, Y) a + 2 c(B, Y) b,$$

puisque la somme des $2^j e_j(X, Y)$ est $2 c(X, Y)$. Le membre de gauche ne dépend pas de $Y$. Sa limite $U$,
la somme de tous les $u_n$, vérifie donc

$$U = 2 c(A, A) a + 2 c(B, A) b \qquad \text{and} \qquad U = 2 c(A, B) a + 2 c(B, B) b.$$

Par soustraction, $a \cdot (c(A, A) - c(A, B)) = b \cdot (c(B, B) - c(B, A))$.

Comme $c(A, A) \ge 4$ et $c(A, B) \le 3$, la première parenthèse vaut au moins 1, et la seconde aussi pour la même
raison. Notons $d_A$ et $d_B$ les deux parenthèses. Le lemme 1 donne $a = 1 - b$, donc $(1 - b) d_A = b d_B$,
c'est-à-dire
$b = d_A / (d_A + d_B)$. $\blacksquare$

**Retour au théorème 1.** Pour HHH contre THH, l'exemple ci-dessus donne $d_A = 7 - 0$ et $d_B = 4 - 3$, donc
$b = 7/8$. Les trois autres lignes sont dans le tableau de la section suivante : la proposition donne une seconde
preuve du théorème 1.

## Preuve du théorème 2

**Toutes les parties.** Le tableau donne, pour chacun des mots HHH, HHT, HTH, HTT du premier joueur et chacune des
sept réponses, les quatre nombres de Conway et la probabilité $b$ que le second joueur gagne, d'après la
proposition. Chaque nombre de Conway s'obtient comme dans l'exemple ci-dessus, en comparant les dernières lettres
d'un mot aux premières lettres de l'autre. Les lignes du théorème 1 sont en gras.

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

**La plus grande valeur de chaque groupe.**

- Contre HHH, la réponse THH donne $7/8$ ; les six autres donnent au plus $7/10$.
- Contre HHT, la réponse THH donne $3/4$ ; les six autres donnent au plus $1/2$.
- Contre HTH, la réponse HHT donne $2/3$ ; les six autres donnent au plus $5/8$, et $5/8 = 15/24$ est inférieur à
  $2/3 = 16/24$.
- Contre HTT, la réponse HHT donne $2/3$ ; les six autres donnent au plus $1/2$.

Dans chaque groupe, la plus grande valeur est atteinte une seule fois, à la réponse du théorème 1.

**Les quatre autres mots.** Les mots THH, THT, TTH, TTT sont les échangés $\overline{A}$ des mots $A$ égaux à
HTT, HTH, HHT, HHH. Quand $B$ parcourt les sept mots autres que $A$, le mot $\overline{B}$ parcourt les sept mots
autres que $\overline{A}$, et $b(\overline{A}, \overline{B}) = b(A, B)$ d'après le lemme 2. La plus grande valeur
de
$b$ contre $\overline{A}$ est donc atteinte une seule fois, en $\overline{B_0}$, où $B_0$ est la réponse de la
règle à $A$ ; et
$\overline{B_0}$ est la réponse de la règle à $\overline{A}$, comme on l'a vu au début de la preuve du théorème 1.
$\blacksquare$

## Remarques

Ces remarques ne sont pas nécessaires aux deux théorèmes.

**Aucun mot n'est le meilleur.** Quatre lignes du théorème 1 forment un cercle : THH bat HHT avec la probabilité
$3/4$, HHT bat HTT avec la probabilité $2/3$, HTT bat TTH avec la probabilité $3/4$, et TTH bat THH avec la
probabilité $2/3$. Quel que soit le choix du premier joueur, le second a un meilleur mot : le jeu n'a pas de
meilleur mot.

**La règle a besoin de la lettre inversée.** Placer $s_2$ lui-même devant $s_1 s_2$ ne donne aucun avantage. Pour
HHH, on retombe sur HHH, ce qui n'est pas permis. Pour HHT, HTH et HTT, on obtient HHH, THT et THT, et le tableau
montre
$b = 1/2$ dans les trois cas. Les quatre autres mots s'en déduisent par le lemme 2.

**Chances égales.** La source traite une partie avec un arbre de probabilités, HTT contre THT, et trouve $1/2$.
C'est une ligne du tableau ci-dessus.

**La durée de la partie.** Dans la preuve de la proposition, $U$ est la somme des probabilités $u_n$ que la partie
soit encore indécise après $n$ lancers, pour tous les $n \ge 0$. Pour un lecteur qui connaît l'espérance : cette
somme est le nombre moyen de lancers de la partie, car la partie dure plus de $n$ lancers exactement quand elle est
indécise après $n$ lancers. La preuve donne $U = 2 c(A, A) a + 2 c(B, A) b$. Pour les quatre premières lignes du
théorème 1, cela fait 7, $13/2$, 6 et $16/3$ lancers.

**Vérifié par le calcul seulement.** Les deux faits de ce paragraphe sont calculés par le script et ne sont pas
démontrés dans ce fichier. Avec des mots de deux lettres, le second joueur n'a pas de règle de ce genre : contre
HT, chacune des trois réponses gagne avec une probabilité d'au plus $1/2$. Et la pièce doit être équilibrée : avec
une pièce qui tombe sur face deux fois sur trois, THH bat HHH avec la probabilité $19/27$, et non $7/8$.

## Vérification numérique

[`scripts/verify.py`](scripts/verify.py) calcule les proportions $a_n$, $b_n$, $u_n$ et les probabilités $a$,
$b$ pour les 56 paires ordonnées de motifs, par trois voies qui n'utilisent pas la preuve. Il cherche les deux
motifs dans tous les mots de longueur 16, lettre par lettre. Il calcule les valeurs exactes de $a_n$, $b_n$, $u_n$
jusqu'à
$n = 240$ avec des fractions, ce qui encadre chaque probabilité entre $a_n$ et $1 - b_n$, deux nombres distants de
moins de
$10^{-9}$. Et il résout, avec des fractions, les équations qui donnent la probabilité d'atteindre un motif avant
l'autre à partir de chaque paire de dernières lettres. Avec ces nombres, il vérifie le tableau du théorème 1, les
deux faits et les
quatre lemmes, chaque affirmation et chaque relation de récurrence des quatre cas, l'identité de comptage du lemme 4
(aussi en dressant la liste des mots), la règle de Conway, le tableau des 28 parties et le théorème 2. Il joue aussi
40 000 parties pour chaque ligne avec un générateur aléatoire. Ses dernières vérifications sont des contrôles qui
doivent échouer : les mots de longueur 2, la règle sans la lettre inversée, un tableau avec une entrée fausse, une
pièce non équilibrée, et le lemme 4 privé de ses termes de recouvrement. C'est une vérification, et non une preuve :
la preuve est le texte ci-dessus.

## Travaux antérieurs

Vérifiés le 14 décembre 2026.

- La source est l'article de Wikipédia [Penney's game](https://en.wikipedia.org/wiki/Penney%27s_game), dans la
  révision dont le lien figure en tête. Il donne le tableau et la règle sans preuve. Il donne une explication
  intuitive, et une méthode (un arbre de probabilités, réduit à la main) qu'il applique à une partie, HTT contre
  THT, avec le résultat $1/2$ ; les quatre cas de la preuve du théorème 1 ci-dessus suivent la même idée de classer
  les parties selon leurs premiers lancers. Il désigne Walter Penney comme l'inventeur du jeu (*Journal of
  Recreational Mathematics*, octobre 1969, p. 241).
- La règle de Conway. L'article cite dans ses références Y. Nishiyama et S. Humble,
  [« Winning Odds »](https://plus.maths.org/content/os/issue55/features/nishiyama/index), *Plus Magazine*, numéro 55,
  2010. Cette page a été lue pour cette rédaction. Elle décrit les nombres de Conway (*leading numbers*) et la
  formule des chances du second joueur, $(AA - AB)/(BB - BA)$, avec l'exemple HHH contre THH (nombres de Conway
  7, 0, 4, 3, chances de 7 contre 1), et elle donne les probabilités $7/8$, $3/4$ et $2/3$ des trois premières
  lignes. Elle traite directement les lignes HHH et HHT, avec les arguments utilisés ci-dessus pour ces deux cas
  (le lancer avant le premier HHH ; un premier T qui fait arriver THH avant HHT), et elle énonce la règle de Conway
  sans preuve. Elle dit aussi, sans preuve, que son tableau 2 donne les chances de tous les affrontements de deux
  mots de longueur 3, calculées avec la règle de Conway, et que prendre les meilleures chances pour le second joueur
  donne son tableau 1, dont les réponses, dit-elle, suivent toutes la règle de la source : c'est le contenu du
  théorème 2, à part le fait que la meilleure réponse est la seule. Les deux tableaux sont des images et n'ont pas
  été lus. Les nombres de Conway de ce fichier sont les mêmes ; la proposition est cette formule pour la longueur 3.
- L. J. Guibas et A. M. Odlyzko, « String overlaps, pattern matching, and nontransitive games », *Journal of
  Combinatorial Theory, Series A*, volume 30, numéro 2, 1981, p. 183-208,
  [doi:10.1016/0097-3165(81)90005-4](https://doi.org/10.1016/0097-3165%2881%2990005-4). L'article le cite pour
  les meilleures réponses du second joueur pour toute longueur au moins égale à 3 (p. 195-200). L'article de recherche
  n'a pas pu être ouvert pour cette rédaction (trois adresses ont été essayées) ; il est cité comme Wikipédia le
  cite. Le lien a été vérifié : la notice de ce DOI chez Crossref porte ce titre, ces auteurs, cette revue et ces
  pages.
- J. A. Csirik, « Optimal strategy for the first player in the Penney ante game », *Combinatorics, Probability and
  Computing*, volume 1, numéro 4, 1992, p. 311-321,
  [doi:10.1017/S0963548300000365](https://doi.org/10.1017/S0963548300000365), cité par l'article de Wikipédia pour
  le meilleur choix du premier joueur à partir de la longueur 4 et pour le fait que les deux réponses
  $\mathrm{H} s_1 \dots s_{k-1}$
  et $\mathrm{T} s_1 \dots s_{k-1}$ ne sont jamais aussi bonnes l'une que l'autre. Non ouvert ; le lien a été
  vérifié de la même façon.
- L'argument du lemme 4 (faire suivre une partie indécise d'un des motifs, et classer les mots selon le lancer
  auquel la partie s'est décidée) est la voie classique vers ce genre d'identités. Une version avec des séries
  génératrices se trouve dans
  R. L. Graham, D. E. Knuth et O. Patashnik, *Concrete Mathematics*, section 8.4 ; le livre n'a pas été ouvert pour
  cette rédaction, et la référence est donnée de mémoire.
- Preuves formelles. Aucune preuve formelle de ce résultat n'a été trouvée. Ce qui a été cherché, le 14 décembre
  2026 : les noms des déclarations de Lean 4 et de Mathlib, avec [Loogle](https://loogle.lean-lang.org/), pour
  « Penney » (aucune déclaration) ; les listes d'entrées de
  l'[Archive of Formal Proofs](https://www.isa-afp.org/topics/) d'Isabelle sous « Probability theory » (35 entrées),
  « Games and economics » (23) et « Combinatorics » (57), pour « Penney », « coin » et « toss » (aucune entrée) ; et
  une recherche sur le web d'une formalisation du jeu de Penney en Lean, Isabelle ou Coq (rien trouvé). Les autres
  bibliothèques et le reste de l'archive n'ont pas été explorés.

Le résultat est classique et aucune priorité n'est revendiquée. Les preuves ci-dessus ont été écrites pour ce
fichier ; elles démontrent le cas de la longueur 3 et rien sur les suites plus longues.
