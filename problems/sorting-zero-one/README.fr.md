# sorting-zero-one

[English](README.md) · **Français**

**Statut :** `proved` (démontré ; résultat connu : voir plus bas)

**Carte d'explication :** [à lire en ligne](https://tomsihap.github.io/math-proofs/problems/sorting-zero-one/?lang=fr)
(source : [`index.html`](index.html)), **Niveau :** 2 (Lycée). Interactive. Pour la lire hors ligne, voyez le
[`README.fr.md`](../../README.fr.md#lire-les-cartes) de la racine.

**Source :** l'article de Wikipédia [Sorting network](https://en.wikipedia.org/wiki/Sorting_network), section
« Zero-one principle »
([révision du 15 août 2026](https://en.wikipedia.org/w/index.php?title=Sorting_network&oldid=1369584670)).

**Ce résultat est classique.** Le principe du zéro-un pour les réseaux de tri est un énoncé de manuel, avec une preuve
de manuel. L'article de Wikipédia l'énonce, esquisse la preuve avec les deux mêmes ingrédients qu'ici, et cite pour
cela T. H. Cormen, C. E. Leiserson et R. L. Rivest, *Introduction to Algorithms*, 1re édition, 1990, p. 640-641. Rien
ici n'est nouveau et aucune priorité n'est revendiquée : `proved` désigne notre propre rédaction complète.

## Énoncé

Un réseau de comparateurs à $n$ fils est une liste fixée de comparateurs. Un comparateur prend deux fils et place la
plus petite de leurs deux valeurs sur le premier et la plus grande sur le second. Le réseau trie une entrée si les
valeurs ressortent dans l'ordre.

**Théorème.** Un réseau de comparateurs trie chacune des $2^n$ entrées formées de zéros et de uns si et seulement s'il
trie toutes les entrées, à valeurs dans n'importe quel ensemble totalement ordonné, les valeurs répétées étant
permises.

**Corollaire.** C'est aussi équivalent au fait de trier chacun des $n!$ arrangements de $1, 2, \dots, n$.

## Résultat

L'énoncé est vrai. Une application qui envoie chaque valeur sur 1 si elle est strictement plus grande qu'un seuil $t$,
et sur 0 sinon, peut être appliquée avant le réseau ou après lui avec le même résultat. Ainsi, si une sortie présente
deux valeurs voisines dans le mauvais ordre, prendre $t$ égal à la plus petite donne une entrée de zéros et de uns que
le réseau ne trie pas.
[`proof.fr.md`](proof.fr.md) donne la preuve complète : quatre lemmes, une proposition, le théorème et le corollaire,
suivis d'un exemple à 4 fils. [`index.html`](index.html) explique l'argument pas à pas, avec des figures.

## Vérification

Calcul (une vérification, pas une preuve) :

```bash
python3 problems/sorting-zero-one/scripts/verify.py
```

Bibliothèque standard seulement, quelques secondes. Le script vérifie les quatre lemmes, la proposition, le théorème
et le corollaire, sur tous les réseaux ayant jusqu'à 4 fils et sur des échantillons au-delà, affiche les nombres de
l'exemple, et lance des contrôles qui montrent que les vérifications peuvent échouer. La liste complète est dans
l'en-tête du script. Résultat le 12 décembre 2026 : `all checks passed`, code de sortie 0.

```bash
python3 problems/sorting-zero-one/scripts/crosscheck.py
```

Une vérification indépendante, écrite sans voir la preuve, qui ne fait que faire tourner des réseaux sur des entrées :
exhaustive jusqu'à 4 fils et, dans les limites indiquées dans son en-tête, sur 5 fils ; 5 456 autres réseaux de 2 à
7 fils sur toutes les entrées à valeurs dans $0, \dots, n-1$ ; des réseaux de tri connus sur d'autres sortes de
valeurs ordonnées ; et des contrôles qui doivent échouer. Résultat le 12 décembre 2026 : `ALL CHECKS PASSED`, code de
sortie 0, moins d'une minute.

## Travaux antérieurs

Vérifiés le 12 décembre 2026. C'est une recherche brève, suffisante pour dire que le résultat est connu, sans plus.

- L'article de Wikipédia nommé ci-dessus, et les références qu'il donne : Cormen, Leiserson et Rivest pour le
  principe, et D. E. Knuth, *The Art of Computer Programming*, volume 3, 2e édition, 1997, section 5.3.4, pour les
  réseaux de tri en général. Aucun de ces deux livres n'a été ouvert.
- Un dépôt public, [colpg/proving-ground-sorting-networks](https://github.com/colpg/proving-ground-sorting-networks),
  présente des problèmes en Lean 4, jugés par la machine, sur les plus petits réseaux de tri. Son `README.md` dit que
  le lemme `zero_one` est le principe du zéro-un et que les réponses acceptées sont conservées sous `Proofs/`, et sa
  liste de fichiers (dernier commit vu : 4 décembre 2026) contient `Problems/zero_one.lean`, `Proofs/zero_one.lean` et
  `reference/proofs/zero_one.lean`. L'exécution n'a lu que la description, le `README.md` et la liste des fichiers.
  Elle n'a ni ouvert, ni cloné, ni compilé les fichiers Lean : elle ne dit donc rien de ce qu'ils démontrent ni du
  fait qu'ils passent la vérification. Cette rédaction ne s'appuie pas sur eux.

Aucune recherche systématique de preuves formelles n'a été faite : ce dépôt ne dit donc pas qu'il n'en existe aucune.

## Relecture

Ce problème a été traité par une exécution quotidienne automatique, sans surveillance : personne ne l'a choisi, et
aucune personne n'a vérifié la preuve. Un arbitre sur Claude Opus 5.5 a validé `proof.md` et `scripts/verify.py` avec
des remarques mineures seulement. Une contre-vérification indépendante par le calcul, `scripts/crosscheck.py`, écrite
sans voir la preuve, a réussi. Aucun mathématicien n'a relu quoi que ce soit de tout cela.

## Provenance

| | |
|---|---|
| Modèles | Claude Fable 5.2 (la preuve), Claude Opus 5.5 (la relecture), Claude Sonnet 5.5 (la recherche, la contre-vérification, la carte, la traduction et l'orchestration), dans Claude Code, au cours d'une exécution quotidienne automatique, sans surveillance |
| Date | 12 décembre 2026 |
| Tokens | 26,2 millions : 338 en entrée neuve, 1 964 311 en écriture de cache, 24 017 044 en lecture de cache, 249 227 en sortie |
| Coût | environ 15,47 $ (estimation au tarif public de l'API du 3 novembre 2026) |
| Temps de modèle | 38 minutes au total à l'horloge, une session et ses sous-agents (06:08 à 06:46 UTC) |
| Contribution humaine | aucune pendant l'exécution ; le propriétaire a mis en place la procédure de l'exécution quotidienne |

Ces chiffres couvrent toute l'exécution, de la recherche d'un problème aux relectures de la carte, sur la session
qui l'a menée et ses sous-agents. Ils laissent de côté les sessions antérieures au cours desquelles le propriétaire
et un modèle ont mis en place la procédure, les fichiers communs du site et les outils. Mesurés avec
[`tools/session_usage.py`](../../tools/session_usage.py) sur les journaux de session.
