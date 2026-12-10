# oeis-a088884

[English](README.md) · **Français**

**Statut :** `formally verified` (vérifié formellement ; résultat connu : voir plus bas)

**Carte d'explication :** [à lire en ligne](https://tomsihap.github.io/math-proofs/problems/oeis-a088884/?lang=fr)
(source : [`index.html`](index.html)), **Niveau :** 2 (Lycée). Interactive. Pour la lire hors ligne, voyez le
[`README.fr.md`](../../README.fr.md#lire-les-cartes) de la racine.

**Source :** [OEIS A088884](https://oeis.org/A088884).

## Énoncé

Pour un nombre premier $p$, soit $c(p)$ la concaténation décimale de $p$ et du nombre obtenu en renversant ses
chiffres, par exemple $c(53) = 5335$. A088884 donne la liste des nombres premiers $p$ tels que $c(p) - 2$ est
premier : 3, 5, 11, 53, 107, 131, ... La fiche porte deux commentaires non démontrés :

1. **Classe de congruence** (Davide Rotondo, avril 2025). À l'exception de 3, tous les termes sont de la forme
   $6k - 1$.
2. **Exclusivité.** Il semble que si $c(p) - 2$ est premier alors $c(p) + 2$ ne l'est pas, et réciproquement (testé
   sur les 60 000 premiers nombres premiers, d'après la fiche).

## Résultat

Les deux commentaires sont vrais, par un argument modulo 3 : un nombre et son renversé ont la même somme des
chiffres, donc $c(p) \equiv 2p \pmod 3$. Si $p \equiv 1 \pmod 3$ alors $3 \mid c(p) - 2$, et si $p \equiv 2 \pmod 3$
alors $3 \mid c(p) + 2$. [`proof.fr.md`](proof.fr.md) donne la preuve complète, et
[`lean/oeis-a088884.lean`](lean/oeis-a088884.lean) est une preuve Lean 4 de l'énoncé tel qu'il est formalisé dans
`lefttosolve2/open-math-agents`. [`index.html`](index.html) explique l'argument pas à pas, avec des figures.

Le même argument montre que les nombres premiers de la suite compagne [A088883](https://oeis.org/A088883) (avec
$+2$) sont tous congrus à 1 modulo 6. Ce corollaire est démontré dans `proof.fr.md` seulement, pas en Lean.

**Ce problème était déjà résolu quand nous l'avons pris** (10 décembre 2026) :

- Une preuve Lean 4 de l'énoncé exact est fusionnée en amont depuis le 28 novembre 2026
  ([`proofs/oeis-a088884.lean`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a088884.lean),
  pull requests [#15995](https://github.com/lefttosolve2/open-math-agents/pull/15995) de @xor2k et
  [#116736](https://github.com/lefttosolve2/open-math-agents/pull/116736) de @jeanibarz). Elle utilise le même
  argument modulo 3. L'énoncé Lean est de @xor2k.
- À cette date, la fiche OEIS présente encore les deux commentaires comme non démontrés.

Ce dépôt ne revendique donc aucune priorité. Ce que ce dossier ajoute : une carte d'explication, une preuve rédigée
qu'une personne peut lire, une preuve Lean écrite ici et vérifiée en local, et une vérification par le calcul.

## Vérification

Calcul (une vérification, pas une preuve) :

```bash
python3 problems/oeis-a088884/scripts/verify.py
```

Bibliothèque standard seulement, quelques secondes. Le script vérifie la définition sur les données de l'OEIS, les
deux lemmes pour tout $n < 10^6$, les deux théorèmes et le corollaire pour les 100 000 premiers nombres premiers, et
deux contrôles négatifs. La liste complète est dans l'en-tête du script.

Preuve formelle. L'énoncé Lean est celui publié dans `lefttosolve2/open-math-agents` : la preuve est donc vérifiée
avec le vérificateur de ce dépôt-là (son `tools/oma.sh setup` installe Lean et Mathlib). Dans un clone de ce
dépôt-là, avec le présent dépôt placé à côté :

```bash
cp ../math-proofs/problems/oeis-a088884/lean/oeis-a088884.lean proofs/oeis-a088884.lean
OMA_FC=.oma/formal-conjectures tools/check.sh proofs/oeis-a088884.lean verdict.json
```

La première commande écrase la preuve amont dans ce clone (`git checkout -- proofs/oeis-a088884.lean` la restaure).
Résultat le 10 décembre 2026, commit amont `6aaab7185a`, formal-conjectures à `9097e2f90e66`, Lean `v4.33.1` :

```
verdict: accepted
reason: kernel accepted; axioms within propext, Classical.choice, Quot.sound
```

## Relecture

La preuve rédigée, le fichier Lean et le script ont été relus par un agent indépendant (contexte neuf, chargé de
chercher des erreurs). Il n'a trouvé ni erreur ni lacune, et a constaté que la preuve rédigée correspond à l'énoncé
Lean. Ses remarques mineures sont intégrées (une étape redondante dans le corollaire, une phrase de conclusion
informelle rendue précise, une garde contre une liste vide dans le script). La carte d'explication a été comparée à
`proof.md` par un second agent indépendant, et les versions françaises de ce fichier, de la preuve et de la carte
aux versions anglaises par un troisième. Aucun mathématicien n'a encore relu quoi que ce soit de tout cela.

## Provenance

| | |
|---|---|
| Modèle | Claude Fable 5.2 (`claude-fable-5-2`) dans Claude Code ; relecture par Claude Sonnet 5.5 (`claude-sonnet-5-5`) |
| Date | 10 décembre 2026 |
| Tokens | 4 717 215 : 38 en entrée hors cache, 153 889 en écriture de cache, 4 521 426 en lecture de cache, 41 862 en sortie |
| Coût | environ 3,38 $ (estimation au tarif public de l'API du 3 novembre 2026 ; la session tournait sur un abonnement) |
| Temps de modèle | 15 minutes, une session |
| Contribution humaine | a choisi le problème et demandé la rédaction ; n'a pas vérifié les mathématiques |

Ces chiffres couvrent la preuve, le script, la preuve Lean et la relecture. Ils laissent de côté trois choses : la
recherche d'un problème avant que celui-ci soit retenu (18 549 305 tokens, environ 17,69 $, même modèle), la carte
d'explication, écrite plus tard dans la même session, et la traduction française, faite dans une session ultérieure.

Mesuré avec [`tools/session_usage.py`](../../tools/session_usage.py) sur le journal de session, restreint à la
fenêtre de temps du travail.
