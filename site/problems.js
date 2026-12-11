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
  }
];
