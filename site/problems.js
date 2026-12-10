// The list of problems shown on the home page. One entry per folder of problems/.
// tools/check_repo.py checks that this list, the folders and the table of README.md agree.
// Keep the part between the brackets valid JSON: the check parses it.

window.REPO = "https://github.com/tomsihap/math-proofs";

window.PROBLEMS = [
  {
    "slug": "oeis-a088884",
    "title": "A prime, its mirror image, and the number 3",
    "hook": "Glue a prime to its mirror image: 53 becomes 5335. Now step 2 down and 2 up. The two numbers you get are never both prime, and one remainder explains why.",
    "source": "OEIS A088884",
    "sourceUrl": "https://oeis.org/A088884",
    "status": "formally verified",
    "known": true,
    "level": 2,
    "card": true,
    "models": "Claude Fable 5.2",
    "tokens": "4.7 M",
    "cost": "$3.38"
  },
  {
    "slug": "oeis-a307804",
    "title": "Counting 2-regular digraphs by their number of pieces",
    "hook": "Two formulas conjectured for a triangle of numbers that counts labelled 2-regular digraphs. Both hold for a whole family of sequences, and formal power series prove it.",
    "source": "OEIS A307804",
    "sourceUrl": "https://oeis.org/A307804",
    "status": "proved",
    "known": true,
    "level": 4,
    "card": false,
    "models": "Claude Fable 5.2, Opus 5.5, Sonnet 5.5",
    "tokens": "9.9 M",
    "cost": "$9.56"
  }
];
