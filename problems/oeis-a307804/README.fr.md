# oeis-a307804

[English](README.md) · **Français**

**Statut :** `proved` (démontré ; résultat connu : voir plus bas)

**Carte d'explication :** [à lire en ligne](https://tomsihap.github.io/math-proofs/problems/oeis-a307804/?lang=fr)
(source : [`index.html`](index.html)), **Niveau :** 4 (Avancé). Interactive. Pour la lire hors ligne, voyez le
[`README.fr.md`](../../README.fr.md#lire-les-cartes) de la racine.

**Source :** [OEIS A307804](https://oeis.org/A307804).

## Énoncé

A307804 est le triangle $T(n,k)$ qui compte les digraphes 2-réguliers étiquetés (boucles et arcs multiples autorisés)
à $n$ sommets et $k$ composantes. Sa série génératrice exponentielle est $\exp(t F(x))$ avec
$F(x) = \sum_{n \ge 1} b(n) x^n / n!$, où $b$ = A123543 compte ceux qui sont connexes. Mikhail Kurkov a conjecturé
(mars 2025), pour ce $b$ et pour toute suite telle que $b(1) = 1$ :

1. **Récurrence par colonne.** Pour $1 \le k < n$, avec $T(n,n) = 1$ :
   $$T(n,k) = \frac{1}{n-k} \sum_{j=2}^{n-k+1} c(j-1) \binom{n}{j} T(n-j+1,k),$$
   où $c(n) = n b(n+1) - \sum_{j=1}^{n-1} \binom{n+1}{j+1} b(n-j+1) c(j)$.
2. **Matrice de production.** $T(n+1,k+1) = \sum_{j=k}^{n} \binom{j}{k} d(j-k) T(n,j)$, où $d(n)$ est le polynôme
   eulérien raffiné inverse $E_n^{(-1)}$ de [A356145](https://oeis.org/A356145) en $a_k = b(k+1)$.

## Résultat

Les deux énoncés sont vrais. [`proof.fr.md`](proof.fr.md) donne une preuve complète par les séries formelles, dans la
généralité de l'énoncé Lean (toute suite rationnelle $b$ avec $b(1)=1$, puis le cas des graphes). Les deux identités
clés sont $G F' = xF' - F$ pour la série génératrice exponentielle $G$ de $c$, et $R \circ F = F'$ pour la série
génératrice exponentielle $R$ de $d$. [`index.html`](index.html) explique l'argument pas à pas, avec des figures.

**Ce problème était déjà résolu quand nous l'avons pris** (10 décembre 2026) :

- L'OEIS note les conjectures comme vraies depuis le 17 avril 2026, en renvoyant à MathOverflow : une preuve de la
  [récurrence par colonne](https://mathoverflow.net/a/510377) et une esquisse pour la
  [matrice de production](https://mathoverflow.net/a/490571).
- Une preuve Lean 4 de l'énoncé exact est fusionnée en amont
  ([`proofs/oeis-a307804.lean`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a307804.lean),
  1er décembre 2026), par un autre contributeur, dans le dépôt `lefttosolve2/open-math-agents`.

Ce dépôt ne revendique donc aucune priorité, et aucune vérification formelle n'a été faite ici. Ce que ce dossier
ajoute : une carte d'explication, une preuve rédigée autonome et une vérification exacte par le calcul.

## Vérification

```bash
python3 problems/oeis-a307804/scripts/verify.py
```

Arithmétique rationnelle exacte, bibliothèque standard seulement, quelques secondes. Le script vérifie les lemmes et
les trois affirmations sur des suites aléatoires avec $b(1)=1$, le cas des graphes par énumération exhaustive
($n \le 6$) et sur les données de l'OEIS, et trois contrôles négatifs. La liste complète est dans l'en-tête du
script.

## Relecture

La preuve a été relue par un agent indépendant (contexte neuf, chargé de chercher des erreurs). Il a jugé la preuve
des trois affirmations correcte et suffisante pour l'énoncé Lean, et ses remarques sur la preuve et sur le script
sont intégrées. La carte d'explication a été comparée à `proof.md` par un second agent indépendant, et les versions
françaises de ce fichier, de la preuve et de la carte aux versions anglaises par d'autres. Aucun humain ne l'a encore
relue.

## Provenance

| | |
|---|---|
| Modèle | Claude Fable 5.2 (`claude-fable-5-2`) dans Claude Code, avec des sous-agents sur Claude Opus 5.5 et Claude Sonnet 5.5 |
| Date | 10 décembre 2026 |
| Tokens | 9 924 520 : 112 en entrée hors cache, 434 392 en écriture de cache, 9 398 250 en lecture de cache, 91 766 en sortie |
| Coût | environ 9,56 $ (estimation au tarif public de l'API du 3 novembre 2026 ; la session tournait sur un abonnement) |
| Temps de modèle | 52 minutes, une session |
| Contribution humaine | a choisi le problème ; n'a pas vérifié les mathématiques |

Ces chiffres couvrent toute la session, qui a aussi mis en place ce dépôt. Ils laissent de côté la carte
d'explication et la traduction française, faites dans des sessions ultérieures. Mesuré avec
[`tools/session_usage.py`](../../tools/session_usage.py) sur le journal de session.
