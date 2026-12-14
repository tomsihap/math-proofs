# penney-game

[English](README.md) · **Français**

**Statut :** `proved` (démontré ; résultat connu : voir plus bas)

**Carte d'explication :** [à lire en ligne](https://tomsihap.github.io/math-proofs/problems/penney-game/?lang=fr)
(source : [`index.html`](index.html)), **Niveau :** 2 (Lycée). Interactive. Pour la lire hors ligne, voyez le
[`README.fr.md`](../../README.fr.md#lire-les-cartes) de la racine.

**Source :** l'article de Wikipédia [Penney's game](https://en.wikipedia.org/wiki/Penney%27s_game), section
« Analysis of the three-bit game »
([révision du 28 novembre 2026](https://en.wikipedia.org/w/index.php?title=Penney%27s_game&oldid=1388524399)).

**Ce résultat est classique.** Le jeu est dû à Walter Penney (*Journal of Recreational Mathematics*, 1969, tel que
l'article le cite). Le tableau des meilleures réponses et la règle qui les donne sont dans l'article de Wikipédia. La
formule des chances est celle de John Conway. Y. Nishiyama et S. Humble,
[« Winning Odds »](https://plus.maths.org/content/os/issue55/features/nishiyama/index) (*Plus Magazine*, 2010),
traitent deux des quatre cas avec les mêmes arguments qu'ici, énoncent la règle de Conway sans preuve, et rapportent
que les réponses de la règle sont celles qui donnent les meilleures chances. Rien ici n'est nouveau et aucune
priorité n'est revendiquée : `proved` désigne notre propre rédaction complète, pour les mots de trois lettres.

## Énoncé

Deux joueurs choisissent deux mots différents de trois lettres H (face) et T (pile), le premier joueur d'abord. On
lance une pièce équilibrée jusqu'à ce que l'un des deux mots apparaisse sous la forme de trois lancers consécutifs, et
son propriétaire gagne. Le mot du premier joueur est $s_1 s_2 s_3$.

**Théorème 1.** Si le second joueur répond $\overline{s_2} s_1 s_2$, où $\overline{s_2}$ est la lettre qui n'est
pas $s_2$, alors le second joueur gagne avec une probabilité strictement supérieure à $1/2$, avec les chances du
tableau de la source :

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

**Théorème 2.** Pour chaque mot du premier joueur, cette réponse donne au second joueur une probabilité de gagner
strictement plus grande que chacune des six autres réponses.

Les énoncés de l'article sur les mots plus longs sont cités, et non démontrés ici.

## Résultat

Les deux théorèmes sont vrais. Pour le théorème 1, on classe les parties selon leurs premiers lancers : chaque début
désigne le gagnant, ou bien consiste en des lancers dans lesquels aucun mot ne peut commencer, et que l'on peut
retirer. Cela donne quatre des huit lignes, et l'échange de face et de pile donne les quatre autres. Pour le
théorème 2, la règle de Conway est démontrée pour les mots de trois lettres par une identité de comptage, et les
28 parties de quatre mots du premier joueur sont listées à l'aide de cette règle ; l'échange donne les autres.
[`proof.fr.md`](proof.fr.md) donne la preuve complète, et [`index.html`](index.html) l'explique pas à pas, avec des
figures. La carte ne démontre pas la règle de Conway et la laisse à `proof.fr.md`.

## Vérification

Calcul (une vérification, pas une preuve) :

```bash
python3 problems/penney-game/scripts/verify.py
```

Bibliothèque standard seulement, quelques secondes. Le script calcule les probabilités des 56 parties par trois voies
qui n'utilisent pas la preuve, vérifie les deux théorèmes, les lemmes, les quatre cas, la règle de Conway et les
tableaux de `proof.md` (lus dans le fichier), et lance des contrôles qui doivent échouer. La liste complète est dans
l'en-tête du script. Résultat le 14 décembre 2026 : `all checks passed`, code de sortie 0.

```bash
python3 problems/penney-game/scripts/crosscheck.py
```

Une vérification indépendante, écrite sans voir la preuve : toutes les suites de 18 lancers sont parcourues, la loi
exacte est calculée après 400 lancers, les probabilités exactes sont résolues avec des fractions, et de fausses
variantes de l'énoncé sont rejetées. Résultat le 14 décembre 2026 : `all checks passed`, code de sortie 0, quelques
secondes.

## Travaux antérieurs

Vérifiés le 14 décembre 2026. Les détails sont dans la dernière section de [`proof.fr.md`](proof.fr.md).

- L'article de Wikipédia nommé ci-dessus donne le tableau et la règle sans preuve.
- Nishiyama et Humble, « Winning Odds », nommés ci-dessus : la page a été lue. Ses deux tableaux sont des images et
  n'ont pas été lus.
- L'article cite L. J. Guibas et A. M. Odlyzko, « String overlaps, pattern matching, and nontransitive games »,
  [*Journal of Combinatorial Theory, Series A*, 1981](https://doi.org/10.1016/0097-3165%2881%2990005-4), pour les
  meilleures réponses à toutes les longueurs, et J. A. Csirik, « Optimal strategy for the first player in the Penney
  ante game »,
  [*Combinatorics, Probability and Computing*, 1992](https://doi.org/10.1017/S0963548300000365), pour le choix du
  premier joueur. Aucun des deux articles n'a été ouvert.
- L'argument de comptage à la base de la règle de Conway est classique. Une version avec des séries génératrices se
  trouve dans R. L. Graham, D. E. Knuth et O. Patashnik, *Concrete Mathematics*, section 8.4 ; le livre n'a pas été
  ouvert, et la référence est donnée de mémoire.
- Aucune preuve formelle de ce résultat n'a été trouvée, lors d'une recherche brève : les noms des déclarations de
  Lean 4 et de Mathlib, une partie de l'Archive of Formal Proofs d'Isabelle, et une recherche sur le web. Les autres
  bibliothèques n'ont pas été explorées.

## Relecture

Ce problème a été traité par une exécution quotidienne automatique, sans surveillance : personne ne l'a choisi, et
aucune personne n'a vérifié la preuve. Deux arbitres sur Claude Opus 5.5, l'un après l'autre et chacun avec un
contexte neuf, ont attaqué `proof.md` et `scripts/verify.py`. Le premier les a validés avec quatre remarques
mineures, que le modèle auteur de la preuve a corrigées. Le second les a validés avec quatre remarques mineures sur
les citations et la formulation, qui ont été laissées telles quelles. Une contre-vérification indépendante par le
calcul, `scripts/crosscheck.py`, écrite par Claude Sonnet 5.5 sans voir la preuve, a réussi. Avant publication, la
carte, sa version française et la page dans un navigateur ont chacune été relues par un agent distinct repartant d'un
contexte neuf. Aucun mathématicien n'a relu quoi que ce soit de tout cela.

## Provenance

| | |
|---|---|
| Modèles | Claude Fable 5.2 (la preuve), Claude Opus 5.5 (les relectures de la preuve), Claude Sonnet 5.5 (la recherche, la contre-vérification, la carte, la traduction et l'orchestration), dans Claude Code, au cours d'une exécution quotidienne automatique, sans surveillance |
| Date | 14 décembre 2026 |
| Tokens | 45,7 millions : 516 en entrée, 3 291 932 écrits en cache, 42 011 428 lus en cache, 421 972 en sortie |
| Coût | environ 26,01 $ (estimation au tarif public de l'API du 3 novembre 2026) |
| Temps de modèle | 51 minutes de temps réel, une session et ses sous-agents (de 07 h 55 à 08 h 46 UTC) |
| Contribution humaine | aucune pendant l'exécution ; le propriétaire a mis en place la procédure de l'exécution quotidienne |

Ces chiffres couvrent l'exécution, sur la session qui l'a menée et ses sous-agents. Ils laissent de côté les sessions
antérieures au cours desquelles le propriétaire et un modèle ont mis en place la procédure, les fichiers communs du
site et les outils. Mesurés avec [`tools/session_usage.py`](../../tools/session_usage.py) sur les journaux de session.
