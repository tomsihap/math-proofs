# oeis-a002378

[English](README.md) · **Français**

**Statut :** `proved` (démontré ; résultat connu : voir plus bas)

**Carte d'explication :** [à lire en ligne](https://tomsihap.github.io/math-proofs/problems/oeis-a002378/?lang=fr)
(source : [`index.html`](index.html)), **Niveau :** 2 (Lycée). Interactive. Pour la lire hors ligne, voyez le
[`README.fr.md`](../../README.fr.md#lire-les-cartes) de la racine.

**Source :** [OEIS A002378](https://oeis.org/A002378).

**Ce résultat avait déjà été observé, et très probablement déjà démontré.** L'énoncé est un commentaire de la fiche
OEIS, dû à Melvin Peralta et daté du 14 avril 2016, formulé comme une observation (« It appears that », « il semble
que »). La fiche renvoie à un article du même auteur, paru après le commentaire : Lee Melvin Peralta, « Solutions to
the Equation [x]x = n », *The Mathematics Teacher* 111 (2), octobre 2017, p. 150-154,
[doi:10.5951/mathteacher.111.2.0150](https://doi.org/10.5951/mathteacher.111.2.0150). Son titre est l'équation
étudiée ici, et il contient très probablement ce résultat. L'exécution n'a pas pu le lire (la page de l'éditeur en a
refusé l'accès), et la preuve présentée ici a été écrite sans lui. Ce dépôt ne revendique donc aucune priorité :
`proved` désigne notre propre rédaction complète.

## Énoncé

[A002378](https://oeis.org/A002378) est la suite des nombres oblongs $a(m) = m(m+1)$ : 0, 2, 6, 12, 20, 30, 42, ...
Le commentaire dit que, à part $a(0) = 0$, ce sont les entiers strictement positifs $n$ pour lesquels
$x \lfloor x \rfloor = n$ n'a pas de solution réelle $x$. La partie entière d'un nombre négatif s'obtient en
arrondissant vers le bas, de sorte que $x = -3/2$ donne $(-3/2) \cdot (-2) = 3$.

**Théorème.** Soit $n \ge 1$ un entier. L'équation $x \lfloor x \rfloor = n$ a une solution réelle $x$ si et
seulement si $n$ n'est pas de la forme $m(m+1)$ avec $m$ entier, $m \ge 1$.

## Résultat

L'énoncé est vrai. Sur chaque intervalle $k \le x < k+1$, la partie entière est la constante $k$, donc
$x \lfloor x \rfloor = kx$ y est linéaire. Pour $k \ge 1$, elle prend exactement les valeurs de $[k^2, k^2 + k)$,
et pour $k = -j \le -1$ exactement celles de $(j^2 - j, j^2]$. Pour chaque $m \ge 1$, les deux intervalles avec
$k = m$ et $k = -m$ couvrent ensemble $(m(m-1), m(m+1))$ et manquent les deux extrémités, et un entier $n$ tel que
$m(m-1) < n \le m(m+1)$ ne peut provenir que de ces deux-là. [`proof.fr.md`](proof.fr.md) donne la preuve
complète : trois lemmes, puis le théorème 1, qui donne toutes les solutions pour chaque $n \ge 1$, et le théorème 2,
le commentaire. [`index.html`](index.html) explique l'argument pas à pas, avec des figures.

Le théorème 1 montre aussi que les $x$ négatifs sont nécessaires (3 n'est atteint que par $x = -3/2$), et que $n$ a
deux solutions exactement quand c'est un carré parfait.

## Vérification

Calcul (une vérification, pas une preuve) :

```bash
python3 problems/oeis-a002378/scripts/verify.py
```

Bibliothèque standard seulement, arithmétique exacte, quelques secondes. Le script vérifie les trois lemmes sur des
points choisis, le théorème 1 par une recherche complète sur les parties entières possibles pour $n \le 3000$ et par
une recherche bornée grâce au lemme 1 pour $n \le 50000$, le théorème 2, une grille directe de fractions $x$, les
données de l'OEIS, les remarques de la preuve (`proof.fr.md`), et deux contrôles négatifs. La liste complète est dans l'en-tête du
script. Résultat le 11 décembre 2026 : `all checks passed`, code de sortie 0.

```bash
python3 problems/oeis-a002378/scripts/crosscheck.py
```

Une vérification indépendante, écrite sans voir la preuve : pour tout $n \le 150000$, elle essaie toutes les parties
entières possibles et compare les $n$ sans solution aux nombres oblongs, puis lance quatre contrôles qui doivent
échouer. Résultat le 11 décembre 2026 : 386 entiers sans solution, tous oblongs, tous les nombres oblongs de
l'intervalle présents, chaque contrôle rejeté, `RESULT: PASS`, code de sortie 0.

## Relecture

Ce problème a été traité par une exécution quotidienne automatique, sans surveillance : personne ne l'a choisi, et
aucune personne n'a vérifié la preuve. La preuve a été attaquée par un arbitre sur Claude Opus 5.5 (contexte neuf,
chargé de chercher des erreurs), qui l'a validée sans erreur ni problème majeur. Le script de contre-vérification a
été écrit par Claude Sonnet 5.5 sans voir la preuve, et il a réussi. La carte a été relue par un arbitre de carte
sur Opus 5.5, un arbitre de langue sur Sonnet 5.5 et un testeur de page sur Sonnet 5.5. Aucun mathématicien n'a relu
quoi que ce soit de tout cela.

## Provenance

| | |
|---|---|
| Modèles | Claude Fable 5.2 (la preuve), Claude Opus 5.5 et Claude Sonnet 5.5 (les autres phases), dans Claude Code, au cours d'une exécution quotidienne automatique, sans surveillance |
| Date | 11 décembre 2026 |
| Tokens | 59,0 millions : 762 en entrée hors cache, 2 531 416 en écriture de cache, 56 150 151 en lecture de cache, 279 636 en sortie |
| Coût | environ 18,54 $ (estimation au tarif public de l'API du 3 novembre 2026) |
| Temps de modèle | 31 minutes de temps réel, une session et ses sous-agents (de 11 h 42 à 12 h 13 UTC) |
| Contribution humaine | aucune pendant l'exécution ; le propriétaire a mis en place la procédure de l'exécution quotidienne |

Ces chiffres couvrent toute l'exécution, de la recherche d'un problème aux relectures de la carte, sur la session
qui l'a menée et ses sous-agents. Ils laissent de côté les sessions antérieures au cours desquelles le propriétaire
et un modèle ont mis en place la procédure, les fichiers communs du site et les outils. Mesurés avec
[`tools/session_usage.py`](../../tools/session_usage.py) sur les journaux de session.
