// The list of problems shown on the home page. One entry per folder of problems/.
// tools/check_repo.py checks that this list, the folders and the tables of README.md and README.fr.md agree.
// Keep the part between the brackets valid JSON: the check parses it.
//
// "title" and "hook" are written in English and in French. "status" stays in the English vocabulary of CLAUDE.md
// (the site adds the French word). "tokens" is in millions and "cost" in US dollars, as numbers: the site writes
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
      "en": "Counting 2-regular digraphs by their number of pieces",
      "fr": "Compter les digraphes 2-réguliers selon leur nombre de morceaux"
    },
    "hook": {
      "en": "Two formulas conjectured for a triangle of numbers that counts labelled 2-regular digraphs. Both hold for a whole family of sequences, and formal power series prove it.",
      "fr": "Deux formules conjecturées pour un triangle de nombres qui compte les digraphes 2-réguliers étiquetés. Toutes deux valent pour toute une famille de suites, et les séries formelles le démontrent."
    },
    "source": "OEIS A307804",
    "sourceUrl": "https://oeis.org/A307804",
    "status": "proved",
    "known": true,
    "level": 4,
    "card": false,
    "models": "Claude Fable 5.2, Opus 5.5, Sonnet 5.5",
    "tokens": 9.9,
    "cost": 9.56
  }
];
