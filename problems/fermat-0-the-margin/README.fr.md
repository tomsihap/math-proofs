# fermat-0-the-margin

[English](README.md) · **Français**

**Statut :** `proved` (démontré ; résultat connu : voir plus bas ; le dernier théorème de Fermat lui-même est cité,
il n'est pas démontré ici)

**Carte d'explication :** [à lire en ligne](https://tomsihap.github.io/math-proofs/problems/fermat-0-the-margin/?lang=fr)
(source : [`index.html`](index.html)), **Niveau :** 2 (Lycée). Interactive, avec une scène en 3D. Pour la lire hors
ligne, voyez le [`README.fr.md`](../../README.fr.md#lire-les-cartes) de la racine.

**Source :** Euclide, *Éléments*, livre X, lemme 1 avant la proposition 29
([édition de D. E. Joyce](https://mathcs.clarku.edu/~djoyce/elements/bookX/propX29.html)), et la note que Pierre de
Fermat a écrite dans les années 1630 dans la marge des *Arithmétiques* de Diophante.

**Tout ce qui est démontré ici est classique.** La formule des triplets pythagoriciens remonte à Euclide, et
l'argument employé ici, une droite passant par un point du cercle, est habituel. Ce dépôt ne revendique aucune
priorité : `proved` décrit notre propre rédaction complète du cas des carrés.

**Ceci est l'épisode 0 d'une série sur le dernier théorème de Fermat.** Le théorème a été démontré par Andrew Wiles,
avec une étape écrite avec Richard Taylor ([Wiles 1995](https://doi.org/10.2307/2118559),
[Taylor et Wiles 1995](https://doi.org/10.2307/2118560)). La série l'explique par épisodes. Elle ne le démontre pas
à nouveau : chaque épisode a son propre énoncé et son propre statut, et dit quels résultats il cite sans les
démontrer.

## Énoncé

Un *triplet pythagoricien* est un triplet $(a, b, c)$ d'entiers strictement positifs tels que $a^2 + b^2 = c^2$. Il
est *primitif* quand ses trois nombres n'ont pas de facteur commun.

**Théorème 1.** Les triplets pythagoriciens primitifs dont le nombre $b$ est pair sont exactement les triplets
$(m^2 - n^2, 2mn, m^2 + n^2)$ où $m > n \ge 1$ sont des entiers premiers entre eux, l'un pair et l'autre impair, et
chacun d'eux vient d'exactement une telle paire $(m, n)$. Dans un triplet primitif, exactement un des nombres $a$ et
$b$ est pair : tout triplet pythagoricien est donc un multiple de l'un de ceux-là, à l'échange près de $a$ et $b$.

**Corollaire 2.** Il existe une infinité de triplets pythagoriciens primitifs.

Le fichier démontre aussi des énoncés qui préparent la suite de la série. Les triplets pythagoriciens primitifs
correspondent un à un aux points à coordonnées rationnelles strictement positives du cercle $x^2 + y^2 = 1$
(proposition 3). Pour tout $n \ge 1$, l'équation $x^n + y^n = z^n$ a une solution en entiers strictement positifs si
et seulement si la courbe $x^n + y^n = 1$ a un point à coordonnées rationnelles strictement positives
(proposition 4). Et sur la courbe
$x^3 + y^3 = 1$, la droite de pente $t$ passant par $(1, 0)$ rencontre la courbe en un autre point rationnel si et
seulement si $-3(1 + 4t^3)$ est le carré d'un nombre rationnel (proposition 5).

## Résultat

Le théorème 1 est démontré en entier dans [`proof.fr.md`](proof.fr.md). La droite de pente $t$ passant par le point
$(-1, 0)$ du cercle $x^2 + y^2 = 1$ recoupe le cercle en exactement un autre point,
$\left(\frac{1 - t^2}{1 + t^2}, \frac{2t}{1 + t^2}\right)$, qui est rationnel quand $t$ l'est. Un triplet $(a, b, c)$
donne le point $(a/c, b/c)$, dont la pente est $\frac{b}{a + c}$ : écrite sous forme irréductible $n/m$, elle
redonne la paire $(m, n)$. Un calcul de restes dans la division par 4 montre que les deux premiers nombres d'un
triplet primitif ne sont jamais tous deux impairs.

Ce qui n'est **pas** démontré ici : le dernier théorème de Fermat, pour quelque exposant que ce soit. La
proposition 5 montre où la méthode du cercle s'arrête pour les cubes ; ce n'est pas une preuve que
$x^3 + y^3 = z^3$ n'a pas de solution. Les recherches du script de vérification pour les exposants 3, 4 et 5 sont
des indices, pas des preuves.

[`index.html`](index.html) explique l'argument pas à pas : une scène en 3D de la grille des nombres entiers et de la
surface $x^n + y^n = z^n$, cinq figures à manipuler, et l'histoire du problème en treize dates, chacune avec sa
source.

## Vérification

Calcul (une vérification, pas une preuve) :

```bash
python3 problems/fermat-0-the-margin/scripts/verify.py
```

Bibliothèque standard seulement, arithmétique exacte, quelques secondes. Le script compare la formule du théorème 1
à une recherche parmi toutes les paires $(a, b)$ pour $c \le 5000$ : il y a 792 triplets primitifs avec $b$ pair, et
chacun vient d'exactement une paire $(m, n)$ de la formule. Il vérifie le lemme 1 sur les 1584 triplets primitifs
tels que $c \le 5000$, retrouve $(m, n)$ à partir de la pente $\frac{b}{a + c}$, vérifie la partie 3 du théorème 1
sur les 2842 triplets tels que $c \le 1500$ et l'identité de la proposition 5 sur 5700 paires de rationnels, et
lance deux contrôles qui doivent échouer. Il lance aussi les recherches qui ne sont que des indices : aucune
solution de $x^n + y^n = z^n$ pour $n = 3, 4, 5$ avec $z \le 400$, et les sommes de deux cubes qui manquent un cube
de 1. L'en-tête du script donne la liste complète. Verdict du 12 décembre 2026 : 18 vérifications, 0 échec, code de
sortie 0.

## Relecture

Le propriétaire du dépôt a choisi le sujet et la forme de cet épisode, et a suivi la session. Personne n'a vérifié
la preuve.

- La preuve a été attaquée par un relecteur sur Claude Opus 5.5 (contexte neuf, chargé de chercher des erreurs). Il
  n'a trouvé ni erreur ni trou, et sept passages à la rédaction imprécise, dont deux signalés comme majeurs. Les
  sept ont été corrigés.
- La carte a été comparée à la preuve par un deuxième relecteur Opus 5.5. Il a trouvé une phrase fausse (pour les
  exposants à partir de 3, une figure disait que la courbe n'a aucun point rationnel, alors que $(1, 0)$ et $(0, 1)$
  en sont) et une étape 5 qui énonçait sa conclusion sans la démontrer. Les deux ont été réécrites, et les passages
  réécrits ont été relus par un troisième relecteur Opus 5.5.
- Le français a été comparé à l'anglais par un relecteur Claude Sonnet 5.5. Il n'a trouvé aucune phrase manquante
  d'un côté ou de l'autre, et une dizaine de formulations à corriger, qui l'ont été.
- Les dates et les faits de la partie historique viennent d'un agent de recherche Sonnet 5.5, puis ont été
  contrôlés sur les pages qu'ils citent par un vérificateur Sonnet 5.5. Ses six remarques (une source à ajouter, une
  date à nuancer) ont été appliquées.
- La page a été regardée dans un navigateur dans les deux langues, en clair et en sombre, sur un ordinateur et sur
  un écran large de 375 px, sans erreur dans la console.

Aucun mathématicien et aucun historien n'a relu quoi que ce soit.

## Images

Les images de la partie historique sont dans [`img/`](img/). Elles viennent de Wikimedia Commons et ont été
réduites. Chacune garde sa propre licence.

| Fichier | Sujet | Auteur | Licence | Source |
|---|---|---|---|---|
| `plimpton-322.jpg` | la tablette Plimpton 322 | photographie, auteur inconnu | domaine public | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Plimpton_322.jpg) |
| `fermat.jpg` | portrait traditionnellement donné comme celui de Pierre de Fermat | XVIIe siècle, auteur inconnu | domaine public | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pierre_de_Fermat.jpg) |
| `diophantus-1670-fermat-note.jpg` | une page de l'édition de 1670 des *Arithmétiques*, avec la note de Fermat | imprimée à Toulouse en 1670 | domaine public | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Diophantus-II-8-Fermat.jpg) |
| `euler.jpg` | Leonhard Euler | tableau de Jakob Emanuel Handmann, 1753 (Kunstmuseum de Bâle) | domaine public | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Leonhard_Euler.jpg) |
| `germain.jpg` | Sophie Germain | portrait, auteur inconnu | domaine public | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Germain.jpeg) |
| `kummer.jpg` | Ernst Kummer | photographie prise avant 1893, auteur inconnu | domaine public | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ernst_Eduard_Kummer_photo.jpg) |
| `wiles-1995.jpg` | Andrew Wiles à Boston en 1995 | photographie de Klaus Barner | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Andrew_Wiles,_Boston_1995.JPG) |

## Provenance

| | |
|---|---|
| Modèles | Claude Fable 5.2 (preuve, script, scène en 3D, carte), Claude Opus 5.5 (relecteurs), Claude Sonnet 5.5 (recherche historique, traduction de la preuve, relecteur de langue), dans Claude Code |
| Date | 12 décembre 2026 |
| Tokens | 24,8 millions : 262 en entrée hors cache, 1 613 811 en écriture de cache, 22 864 437 en lecture de cache, 319 384 en sortie |
| Coût | environ 26,71 $ (estimation au tarif public de l'API du 3 novembre 2026) |
| Temps de modèle | 41 minutes de temps écoulé, une session et ses sous-agents (de 06:35 à 07:16 UTC) |
| Contribution humaine | le sujet (le dernier théorème de Fermat en épisodes), la forme (une scène en 3D en pleine largeur, une partie historique avec ses sources) et le feu vert ; aucun contenu mathématique |

Ces chiffres couvrent le travail sur cet épisode : preuve, script, scène en 3D, carte, recherche historique,
traduction et relectures, dans une session et ses sous-agents. Ils laissent de côté le début de la même session, une
conversation qui a fixé l'orientation de la série, et les dernières minutes, où ces chiffres ont été écrits et le
travail committé. Mesuré avec
[`tools/session_usage.py`](../../tools/session_usage.py) sur les journaux de session.
