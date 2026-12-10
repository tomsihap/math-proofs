# OEIS A088884 : preuve des deux commentaires conjecturaux

[English](proof.md) · **Français**

## Cadre

Pour un entier naturel $n \ge 1$ dont les chiffres décimaux sont $d_{L-1} \dots d_1 d_0$ (donc $L \ge 1$ est le
nombre de chiffres et $d_{L-1} \ne 0$), on pose

$$n = \sum_{i=0}^{L-1} d_i \cdot 10^i, \qquad \mathrm{rev}(n) = \sum_{i=0}^{L-1} d_i \cdot 10^{L-1-i}, \qquad
s(n) = \sum_{i=0}^{L-1} d_i .$$

La concaténation de $n$ et du nombre obtenu en renversant ses chiffres est

$$c(n) = n \cdot 10^{L} + \mathrm{rev}(n).$$

Pour $n = 0$, la liste des chiffres est vide, $L = 0$ et $c(0) = 0$. C'est la fonction `concatRev` de l'énoncé Lean.
Exemple : $c(53) = 53 \cdot 100 + 35 = 5335$.

A088884 donne la liste des nombres premiers $p$ tels que $c(p) - 2$ est premier. Sa fiche porte deux commentaires non
démontrés :

1. à l'exception de 3, tous les termes sont de la forme $6k - 1$ ;
2. $c(p) - 2$ et $c(p) + 2$ ne sont jamais premiers tous les deux.

Les deux découlent d'une seule congruence modulo 3.

## Lemmes

**Lemme 1.** Pour tout entier naturel $n$, $c(n) \equiv 2n \pmod 3$.

*Démonstration.* Comme $10 \equiv 1 \pmod 3$, toute puissance de 10 est congrue à 1 modulo 3. Donc

$$n = \sum_i d_i \cdot 10^i \equiv \sum_i d_i = s(n), \qquad
\mathrm{rev}(n) = \sum_i d_i \cdot 10^{L-1-i} \equiv \sum_i d_i = s(n) \pmod 3,$$

d'où $\mathrm{rev}(n) \equiv n \pmod 3$. De plus, $n \cdot 10^L \equiv n \pmod 3$. En additionnant les deux,
$c(n) = n \cdot 10^L + \mathrm{rev}(n) \equiv 2n \pmod 3$. Pour $n = 0$, les deux membres valent 0. $\blacksquare$

**Lemme 2.** Pour tout $n \ge 2$, $c(n) \ge 20$.

*Démonstration.* Un nombre $n \ge 2$ a $L \ge 1$ chiffres, donc $10^L \ge 10$ et
$c(n) \ge n \cdot 10^L \ge 2 \cdot 10 = 20$. $\blacksquare$

**Lemme 3.** Si $3 \mid m$ et $m \ge 4$, alors $m$ n'est pas premier.

*Démonstration.* 3 est un diviseur de $m$ différent de 1 et de $m$. $\blacksquare$

## Théorème 1

**Théorème 1.** Soit $p$ un nombre premier, avec $p \ne 3$, tel que $c(p) - 2$ est premier. Alors $p \equiv 5 \pmod 6$.

*Démonstration.* D'après le lemme 2, $c(p) \ge 20$, donc $c(p) - 2 \ge 18$.

*Étape 1.* $p$ n'est pas divisible par 3 : un nombre premier divisible par 3 est égal à 3, qui est exclu.

*Étape 2.* $p \not\equiv 1 \pmod 3$. En effet, si $p \equiv 1 \pmod 3$, le lemme 1 donne $c(p) \equiv 2 \pmod 3$, donc $3 \mid c(p) - 2$.
Comme $c(p) - 2 \ge 18$, le lemme 3 dit que $c(p) - 2$ n'est pas premier : contradiction.

Donc $p \equiv 2 \pmod 3$.

*Étape 3.* $p$ est impair. Si $p = 2$, alors $c(2) = 22$ et $c(2) - 2 = 20$ n'est pas premier. Donc $p$ est un nombre premier
impair.

Un nombre impair congru à 2 modulo 3 est congru à 5 modulo 6. $\blacksquare$

L'exclusion de 3 est nécessaire : $c(3) - 2 = 31$ est premier, donc 3 est un terme, et $3 \not\equiv 5 \pmod 6$.

## Théorème 2

**Théorème 2.** Pour tout nombre premier $p$, les nombres $c(p) - 2$ et $c(p) + 2$ ne sont pas premiers tous les deux.

*Démonstration.* D'après le lemme 2, $c(p) - 2 \ge 18$ et $c(p) + 2 \ge 22$. On distingue les cas selon $p$ modulo 3,
à l'aide du lemme 1.

- $p \equiv 1 \pmod 3$ : $c(p) \equiv 2$, donc $3 \mid c(p) - 2$, qui n'est pas premier d'après le lemme 3.
- $p \equiv 2 \pmod 3$ : $c(p) \equiv 4 \equiv 1$, donc $3 \mid c(p) + 2$, qui n'est pas premier d'après le lemme 3.
- $p \equiv 0 \pmod 3$ : alors $p = 3$, $c(3) = 33$ et $c(3) + 2 = 35 = 5 \cdot 7$ n'est pas premier.

Dans chaque cas, au moins l'un des deux nombres n'est pas premier. $\blacksquare$

L'énoncé Lean écrit le théorème 2 sous la forme de deux implications (« si $c(p) - 2$ est premier, alors $c(p) + 2$
ne l'est pas », et l'implication dans l'autre sens). Chacune reformule « pas premiers tous les deux ».

## Corollaire pour la suite compagne

[A088883](https://oeis.org/A088883) est la même construction avec $+2$ à la place de $-2$. Le même argument donne sa
classe de congruence. Ce corollaire ne fait pas partie de l'énoncé Lean et n'est pas vérifié formellement.

**Corollaire.** Soit $p$ un nombre premier tel que $c(p) + 2$ est premier. Alors $p \equiv 1 \pmod 6$.

*Démonstration.* Si $p \equiv 2 \pmod 3$, alors $3 \mid c(p) + 2 \ge 22$, qui n'est pas premier d'après le lemme 3.
Si $p = 3$, alors $c(p) + 2 = 35$ n'est pas premier. Donc $p \equiv 1 \pmod 3$. En particulier $p \ne 2$, donc $p$
est impair. Un nombre impair congru à 1 modulo 3 est congru à 1 modulo 6. $\blacksquare$

Le théorème 1 et le corollaire redonnent ensemble le théorème 2 : un nombre premier $p$ pour lequel $c(p) - 2$ et
$c(p) + 2$ seraient tous deux premiers vérifierait $p \equiv 1 \pmod 6$ d'après le corollaire, donc $p \ne 3$, puis
$p \equiv 5 \pmod 6$ d'après le théorème 1, ce qui est impossible.

## Correspondance avec l'énoncé Lean

L'énoncé Lean (`statements/oeis-a088884.lean` dans `lefttosolve2/open-math-agents`) définit

```lean
def concatRev (p : ℕ) : ℕ :=
  p * 10 ^ (Nat.digits 10 p).length + Nat.ofDigits 10 (Nat.digits 10 p).reverse
```

`Nat.digits 10 p` est la liste des chiffres, chiffre des unités en tête, $[d_0, \dots, d_{L-1}]$ (vide pour
$p = 0$), sa longueur est $L$, et `Nat.ofDigits 10` appliqué à la liste renversée vaut
$\sum_i d_{L-1-i} \cdot 10^i = \mathrm{rev}(p)$. Donc `concatRev p` est $c(p)$.

L'énoncé utilise la soustraction tronquée des entiers naturels dans `concatRev p - 2`. D'après le lemme 2, c'est la
soustraction ordinaire pour tout nombre premier $p$.

La preuve Lean de [`lean/oeis-a088884.lean`](lean/oeis-a088884.lean) suit les mêmes étapes : `concatRev_mod_three`
est le lemme 1, `concatRev_ge` le lemme 2, `not_prime_of_three_dvd` le lemme 3.
