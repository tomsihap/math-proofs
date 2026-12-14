# math-proofs

[English](README.md) · **Français**

**Des preuves trouvées avec une IA, expliquées pour qu'on puisse les suivre.**
Lisez les explications sur <https://tomsihap.github.io/math-proofs/?lang=fr>.

## Pourquoi ce dépôt existe

Les modèles de langage écrivent aujourd'hui des preuves qu'un vérificateur de preuves accepte. Cela change qui peut
contribuer aux mathématiques : n'importe qui, avec un modèle et un peu de patience, peut le lancer sur un problème
ouvert, et il en revient parfois avec une preuve.

Cela veut dire aussi qu'on peut publier une preuve sans en comprendre une ligne. Une telle preuve est correcte, et
personne n'en a encore rien appris.

Ce dépôt fait l'autre moitié du travail. Pour chaque problème, il garde trois choses :

- **La preuve.** Une preuve rédigée complète, un script qui la vérifie par le calcul, et une preuve Lean quand il y
  en a une. Le statut dit clairement jusqu'où elle a été vérifiée.
- **Une carte d'explication.** Une page web qui explique le problème et l'idée de la preuve avec des figures à
  manipuler. Chaque carte indique son niveau de lecture : vous pouvez en choisir une que vous saurez suivre.
- **Ce qu'a fait la machine.** Le modèle, le nombre de tokens, le coût au tarif public, et ce que la personne a
  apporté.

Les problèmes déjà résolus par d'autres ont leur place ici : bien expliquer une preuve connue est utile aussi.
Chacun le dit en tête et cite ses sources. Rien ici n'est une revendication de priorité.

## Problèmes

| Problème | Carte d'explication | Statut | Modèle, tokens, coût | Dossier |
|---|---|---|---|---|
| `oeis-a088884` : un nombre premier collé à son miroir, et pourquoi $c - 2$ et $c + 2$ ne sont jamais premiers tous les deux ([OEIS A088884](https://oeis.org/A088884), résultat connu) | [Niveau 2 : Lycée](https://tomsihap.github.io/math-proofs/problems/oeis-a088884/?lang=fr) | `formally verified` (vérifié formellement) | Claude Fable 5.2, 4,7 M de tokens, 3,38 $ | [problems/oeis-a088884](problems/oeis-a088884/README.fr.md) |
| `oeis-a307804` : récurrence par colonne et matrice de production du triangle qui compte les digraphes 2-réguliers ([OEIS A307804](https://oeis.org/A307804), résultat connu) | [Niveau 4 : Avancé](https://tomsihap.github.io/math-proofs/problems/oeis-a307804/?lang=fr) | `proved` (démontré) | Claude Fable 5.2, Opus 5.5 et Sonnet 5.5, 9,9 M de tokens, 9,56 $ | [problems/oeis-a307804](problems/oeis-a307804/README.fr.md) |
| `oeis-a002378` : les entiers strictement positifs $n$ pour lesquels $x \lfloor x \rfloor = n$ n'a pas de solution réelle sont exactement les nombres oblongs $m(m+1)$ avec $m \ge 1$ ([OEIS A002378](https://oeis.org/A002378), résultat connu) | [Niveau 2 : Lycée](https://tomsihap.github.io/math-proofs/problems/oeis-a002378/?lang=fr) | `proved` (démontré) | Claude Fable 5.2, Opus 5.5 et Sonnet 5.5, 59,0 M de tokens, 18,54 $ | [problems/oeis-a002378](problems/oeis-a002378/README.fr.md) |
| `sorting-zero-one` : un réseau de comparateurs qui trie toutes les entrées de 0 et de 1 trie toutes les entrées prises dans un ensemble totalement ordonné ([Wikipédia](https://en.wikipedia.org/wiki/Sorting_network), résultat connu) | [Niveau 2 : Lycée](https://tomsihap.github.io/math-proofs/problems/sorting-zero-one/?lang=fr) | `proved` (démontré) | Claude Fable 5.2, Opus 5.5 et Sonnet 5.5, 26,2 M de tokens, 15,47 $ | [problems/sorting-zero-one](problems/sorting-zero-one/README.fr.md) |
| `fermat-0-the-margin` : le dernier théorème de Fermat, épisode 0. Tous les triplets pythagoriciens $a^2 + b^2 = c^2$, par une droite qui traverse le cercle, et où la méthode s'arrête pour les cubes (Euclide, [*Éléments*, livre X](https://mathcs.clarku.edu/~djoyce/elements/bookX/propX29.html), résultat connu ; le théorème de Fermat lui-même est cité, non démontré) | [Niveau 2 : Lycée](https://tomsihap.github.io/math-proofs/problems/fermat-0-the-margin/?lang=fr) | `proved` (démontré) | Claude Fable 5.2, Opus 5.5 et Sonnet 5.5, 24,8 M de tokens, 26,71 $ | [problems/fermat-0-the-margin](problems/fermat-0-the-margin/README.fr.md) |
| `penney-game` : au jeu de Penney avec des mots de trois lettres, le second joueur a une réponse qui gagne avec une probabilité d'au moins $2/3$ contre chaque premier choix ([Wikipédia](https://en.wikipedia.org/wiki/Penney%27s_game), résultat connu) | [Niveau 2 : Lycée](https://tomsihap.github.io/math-proofs/problems/penney-game/?lang=fr) | `proved` (démontré) | Claude Fable 5.2, Opus 5.5 et Sonnet 5.5, 45,7 M de tokens, 26,01 $ | [problems/penney-game](problems/penney-game/README.fr.md) |

## Lire les cartes

Les cartes sont en ligne sur **<https://tomsihap.github.io/math-proofs/?lang=fr>**. La page d'accueil donne la liste
des problèmes avec leur niveau et leurs domaines des mathématiques, et permet de les filtrer par domaine, par niveau
ou par une recherche.

Ce sont de simples pages web, sans dépendance, servies telles qu'elles sont dans ce dépôt. Pour les lire hors
ligne, clonez le dépôt et lancez :

```bash
python3 -m http.server 8000
```

puis ouvrez <http://localhost:8000/?lang=fr>.

## Langues

Tout ce qui s'adresse à un lecteur existe en anglais et en français. Sur le site, un bouton de la barre du haut
change de langue (ou ajoutez `?lang=fr` ou `?lang=en` à l'adresse). Chaque fichier Markdown a son jumeau français :
`README.fr.md`, `proof.fr.md`. L'anglais est la version de référence : si les deux versions divergent, c'est
l'anglais qui fait foi, et le français contient une erreur à signaler. Le code, les noms de fichiers et le
vocabulaire des statuts restent en anglais.

## Niveaux de lecture

Le niveau note la carte : ce qu'il faut savoir pour suivre l'explication. Il ne dit rien de la difficulté qu'il y a
eu à résoudre le problème.

| Niveau | Nom | Ce qu'il faut savoir |
|---|---|---|
| 1 | Curieux | De l'arithmétique seulement. Pas d'algèbre, pas de notation à apprendre. |
| 2 | Lycée | L'algèbre du secondaire, la divisibilité, les restes, une première idée de ce qu'est une preuve. |
| 3 | Licence | Les premières années d'université : récurrence, arithmétique modulaire, calcul différentiel et intégral, algèbre linéaire. |
| 4 | Avancé | Une licence complète : séries génératrices, algèbre générale, analyse. |
| 5 | Recherche | Des connaissances de spécialiste dans le domaine du problème. |

## Organisation

```
index.html           page d'accueil du site : tous les problèmes avec leur niveau et leurs domaines
site/                styles et scripts communs aux cartes, et la liste des problèmes
problems/<slug>/
  README.md          énoncé, source, statut, niveau, résumé du résultat, provenance
  index.html         la carte d'explication, en anglais et en français
  proof.md           la preuve complète (Markdown de GitHub, formules en LaTeX)
  README.fr.md       la même fiche en français
  proof.fr.md        la même preuve en français
  scripts/           scripts de vérification autonomes (bibliothèque standard de Python par défaut)
  lean/              preuve Lean 4, quand il y en a une (facultatif)
docs/                comment écrire une carte d'explication
tools/               décompte des tokens et contrôles du dépôt
```

## Vocabulaire des statuts

Les statuts s'écrivent en anglais dans tous les fichiers. Voici ce qu'ils veulent dire.

- `in progress` (en cours) : le travail est en cours.
- `conjecture` (conjecture) : énoncé appuyé par le calcul seulement.
- `proof sketch` (esquisse de preuve) : un plan dont certaines étapes ne sont pas démontrées.
- `proved` (démontré) : preuve rédigée complète, vérifiée par le calcul quand c'est possible.
- `formally verified` (vérifié formellement) : vérifié en Lean, en Coq ou dans un système semblable.
- `refuted` (réfuté) : démontré faux.
- `abandoned` (abandonné) : le travail n'est plus poursuivi.

## Honnêteté

Les preuves et les cartes d'explication de ce dépôt sont écrites par des modèles de langage. Elles sont relues par
un second modèle ; sauf mention contraire, aucun mathématicien ne les a relues. Les coûts sont des estimations au
tarif public de l'API. Les corrections sont bienvenues, dans les issues.

Les textes et le code sont publiés sous licence MIT. Une image du dossier `img/` d'un problème garde sa propre
licence, que donnent sa légende sur la carte et le README du problème.
