// The list of problems shown on the home page. One entry per folder of problems/.
// tools/check_repo.py checks that this list, the folders and the tables of README.md and README.fr.md agree.
// Keep the part between the brackets valid JSON: the check parses it.
//
// "title" and "hook" are written in English and in French. "status" stays in the English vocabulary of CLAUDE.md
// (the site adds the French word). "domains" lists the fields of mathematics of the problem, main one first, by
// their keys in the field vocabulary of CLAUDE.md (names in site/card.js, colours in site/card.css). "tokens" is in millions and "cost" in US dollars, as numbers: the site writes
// them the way each language does. Use null for a figure that was not measured.

window.REPO = "https://github.com/tomsihap/math-proofs";

window.PROBLEMS = [
  {
    "slug": "oeis-a088884",
    "title": {
      "en": "A prime, its mirror image, and the number 3",
      "fr": "Un nombre premier, son miroir et le nombre 3"
    },
    "hook": {
      "en": "Glue a prime to its mirror image: 53 becomes 5335. Now step 2 down and 2 up. The two numbers you get are never both prime, and one remainder explains why.",
      "fr": "Collez un nombre premier à son miroir : 53 devient 5335. Retirez 2 d'un côté, ajoutez 2 de l'autre. Les deux nombres obtenus ne sont jamais premiers tous les deux, et un seul reste explique pourquoi."
    },
    "source": "OEIS A088884",
    "sourceUrl": "https://oeis.org/A088884",
    "domains": ["number-theory"],
    "status": "formally verified",
    "known": true,
    "level": 2,
    "card": true,
    "models": "Claude Fable 5.2",
    "tokens": 4.7,
    "cost": 3.38
  },
  {
    "slug": "oeis-a307804",
    "title": {
      "en": "Two arrows in, two arrows out: counting networks by their pieces",
      "fr": "Deux flèches qui entrent, deux qui sortent : compter des réseaux selon leurs morceaux"
    },
    "hook": {
      "en": "Draw arrows between 3 points, two leaving and two arriving at each: 21 ways, 14 of them in one piece. Counts like these fill a triangle, and two formulas guessed for it are true because one power series generates it all.",
      "fr": "Tracez des flèches entre 3 points, deux qui partent de chacun et deux qui y arrivent : 21 façons, dont 14 d'un seul tenant. De tels nombres remplissent un triangle, et deux formules devinées pour lui sont vraies parce qu'une seule série formelle l'engendre tout entier."
    },
    "source": "OEIS A307804",
    "sourceUrl": "https://oeis.org/A307804",
    "domains": ["combinatorics", "graph-theory"],
    "status": "proved",
    "known": true,
    "level": 4,
    "card": true,
    "models": "Claude Fable 5.2, Opus 5.5, Sonnet 5.5",
    "tokens": 9.9,
    "cost": 9.56
  },
  {
    "slug": "oeis-a002378",
    "title": {
      "en": "Round down, then multiply: the numbers you can never reach",
      "fr": "Arrondir à l'entier inférieur, puis multiplier : les nombres qu'on n'atteint jamais"
    },
    "hook": {
      "en": "Multiply a number by its value rounded down: 2.5 gives 2.5 × 2 = 5, and −1.5 gives (−1.5) × (−2) = 3. Every whole number from 1 on can be reached this way except 2, 6, 12, 20, 30, …, the products of two consecutive numbers, and a few straight lines show why.",
      "fr": "Multipliez un nombre par son arrondi à l'entier inférieur : 2,5 donne 2,5 × 2 = 5, et −1,5 donne (−1,5) × (−2) = 3. Tout nombre entier à partir de 1 peut être atteint ainsi, sauf 2, 6, 12, 20, 30, …, les produits de deux entiers consécutifs, et quelques droites montrent pourquoi."
    },
    "source": "OEIS A002378",
    "sourceUrl": "https://oeis.org/A002378",
    "domains": ["analysis", "algebra"],
    "status": "proved",
    "known": true,
    "level": 2,
    "card": true,
    "models": "Claude Fable 5.2, Opus 5.5, Sonnet 5.5",
    "tokens": 59.0,
    "cost": 18.54
  },
  {
    "slug": "sorting-zero-one",
    "title": {
      "en": "Test with zeros and ones, and you have tested every list",
      "fr": "Testez avec des 0 et des 1, et vous aurez testé toutes les listes"
    },
    "hook": {
      "en": "A small machine compares two numbers at a time and swaps them: it turns 3, 1, 4, 2 into 1, 2, 3, 4. To know that it sorts every list of 4 numbers, try only the 16 lists of 0s and 1s: ask \"is it greater than 2?\" of each number, and you see why.",
      "fr": "Une petite machine compare deux nombres à la fois et les échange : elle transforme 3, 1, 4, 2 en 1, 2, 3, 4. Pour savoir qu'elle trie toutes les listes de 4 nombres, essayez seulement les 16 listes de 0 et de 1 : demandez à chaque nombre « es-tu strictement plus grand que 2 ? » et vous verrez pourquoi."
    },
    "source": "Wikipedia: Sorting network",
    "sourceUrl": "https://en.wikipedia.org/wiki/Sorting_network",
    "domains": [
      "computer-science"
    ],
    "status": "proved",
    "known": true,
    "level": 2,
    "card": true,
    "models": "Claude Fable 5.2, Opus 5.5, Sonnet 5.5",
    "tokens": 26.2,
    "cost": 15.47
  },
  {
    "slug": "fermat-0-the-margin",
    "title": {
      "en": "The margin: squares that add up, cubes that never do",
      "fr": "La marge : des carrés qui s'additionnent, des cubes jamais"
    },
    "hook": {
      "en": "3² + 4² = 5²: two squares can add up to a square, in infinitely many ways, all given by one formula. Two cubes never add up to a cube: Fermat wrote it in a margin in the 1630s, and the proof came in 1995. Episode 0 of a series on Fermat's Last Theorem, with a 3D scene of the grid of whole numbers.",
      "fr": "3² + 4² = 5² : deux carrés peuvent s'additionner en un carré, d'une infinité de façons, toutes données par une seule formule. Deux cubes ne s'additionnent jamais en un cube : Fermat l'a écrit dans une marge dans les années 1630, et la preuve est arrivée en 1995. Épisode 0 d'une série sur le dernier théorème de Fermat, avec une scène en 3D de la grille des nombres entiers."
    },
    "source": "Euclid, Elements, Book X",
    "sourceUrl": "https://mathcs.clarku.edu/~djoyce/elements/bookX/propX29.html",
    "domains": ["number-theory", "geometry"],
    "status": "proved",
    "known": true,
    "level": 2,
    "card": true,
    "models": "Claude Fable 5.2, Opus 5.5, Sonnet 5.5",
    "tokens": 24.8,
    "cost": 26.71
  },
  {
    "slug": "penney-game",
    "title": {
      "en": "A coin game where it pays to choose second",
      "fr": "Un jeu de pile ou face où il vaut mieux choisir en second"
    },
    "hook": {
      "en": "Your opponent picks HHH, you pick THH, and a fair coin is tossed until one of the two shows up: you win 7 times out of 8. Whatever three letters they pick, an answer of yours wins at least 2 times out of 3, and the first few tosses show why.",
      "fr": "Votre adversaire choisit HHH, vous choisissez THH, et l'on lance une pièce équilibrée jusqu'à ce que l'une des deux suites apparaisse : vous gagnez 7 fois sur 8. Quelles que soient les trois lettres qu'il choisit, l'une de vos réponses gagne au moins 2 fois sur 3, et les tout premiers lancers montrent pourquoi."
    },
    "source": "Wikipedia: Penney's game",
    "sourceUrl": "https://en.wikipedia.org/wiki/Penney%27s_game",
    "domains": [
      "probability",
      "combinatorics"
    ],
    "status": "proved",
    "known": true,
    "level": 2,
    "card": true,
    "models": "Claude Fable 5.2, Opus 5.5, Sonnet 5.5",
    "tokens": 45.7,
    "cost": 26.01
  }
];
