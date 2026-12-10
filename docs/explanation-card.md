# How to write an explanation card

An explanation card is the page `problems/<slug>/index.html`. It explains one proof to a reader at a stated level,
with figures the reader can play with. The model to copy is `problems/oeis-a088884/index.html`.

The card comes after the proof. Write `proof.md` and the verification script first, get the proof reviewed, then
explain it.

## 1. Decide before writing

- **The one idea.** Say in one sentence what makes the proof work ("a number and its mirror image have the same
  digit sum, so the same remainder by 3"). If you cannot, the card is not ready to be written.
- **The level** (1 to 5, defined in `CLAUDE.md`). Take the lowest level at which that idea survives intact. Write
  down what the reader must already know: it goes in the "What you need" box, and everything else is explained in
  the card.
- **The example.** Pick one small concrete case that shows the whole phenomenon (53 becomes 5335). The card follows
  it from the first figure to the last.
- **What is left out.** A card may send a technical step to `proof.md`. Decide which, and say so in the card.

## 2. Structure

Keep this order. Rename the steps to fit the problem.

1. **Header.** Title in plain words (no sequence number, no jargon), two sentences that state the problem through
   the example, then badges: level, status (with "known result" when it is), model with tokens and cost. Then two
   boxes: "What you need" and "What you will learn".
2. **The game.** The objects of the problem, built on the example, in a figure the reader can change.
3. **What was observed.** The statement, as a pattern the reader can see in a table or a picture before any proof.
   Say who observed it and what evidence there was. Say why evidence is not proof.
4. **The idea.** The one idea, with a figure that makes it visible. End with a framed sentence that states it.
5. **The steps.** From the idea to the result, one step per section, each with its figure. Split into cases where
   the proof does.
6. **What the machine did.** How hard the problem really was, what the model produced, who reviewed it, the stat
   tiles (model, tokens, cost, time), what the person contributed. Say when the result was already known, and when
   no mathematician has reviewed it.
7. **Check that you followed.** Three or four questions with hidden answers. At least one changes the statement
   slightly, so that the reader finds out which hypothesis matters.
8. **Go further.** Links to `proof.md`, the Lean file and the script.

## 3. Writing

- Write for one reader at the stated level who is seeing the problem for the first time.
- Example first, general statement second. No symbol before it has been introduced in words.
- Every term is either in "What you need" or explained where it first appears.
- Short sentences, concrete nouns, one idea per paragraph. No filler, no drama, no praise of the result.
- Standard notation comes last and in passing ("in the usual notation: $c \equiv 2p \pmod 3$"), with a pointer to
  the lemma of `proof.md` it matches.
- Say what is proved and what is only checked by computation. Never claim more than `proof.md`.
- Every number in the text is either computed by the page or copied from the output of the verification script.

## 4. Figures

- One self-contained page: link `../../site/card.css`, `../../site/card.js` and the tab icon
  `../../site/favicon.svg`, put the styles and the script of the card's own figures inside the page. Nothing from
  the network: no CDN, no web font, no analytics.
- Reuse what `site/card.css` gives: `.stage` (a figure panel), `.tile` (a digit), `.res` (a labelled colour mark),
  `.keyfact` (a framed statement), `.stats` (stat tiles), `details.q` (a question), `.btn`, `.chip`, `table.data`.
  `site/card.js` gives `Card.el`, `Card.isPrime`, `Card.smallestFactor`, `Card.digits`, `Card.levelDots`.
- Each figure answers one question and is driven by the reader's example. One control changes the example for the
  whole card.
- Colour is a role, taken from the variables of `site/card.css`. At most three categories (`--r0`, `--r1`,
  `--r2`: they were checked for colour-blind separation on both backgrounds). Colour never carries a meaning
  alone: put a word next to it.
- Text keeps the text colours. Good and bad outcomes carry a sign and a word (✓ prime, ✗ = 3 × 1779).
- The page works in light and dark, at 375 px wide without sideways scrolling, with the keyboard, and with reduced
  motion. An SVG figure has an `aria-label` that says what it shows.
- Motion explains a change (a digit appears, a position is crossed out). It never loops, and nothing depends on
  it.

## 5. Provenance figures

Run `python3 tools/session_usage.py <session log> --from <start> --to <end>` over the work on the proof, and
copy the result into the `## Provenance` section of the problem's `README.md` and into the stat tiles of the card.
The cost is an estimate at API list prices: say so, with the date of the prices. Report separately what the figures
leave out (for instance the search for a problem).

## 6. Before committing

1. Serve the repo (`python3 -m http.server 8000`) and open the card. Check light and dark, a desktop width and a
   375 px width, every control, and that the browser console shows no error.
2. Give the card and `proof.md` to an independent reader (a fresh agent with no other context). Ask for mathematical
   errors, for claims that go beyond `proof.md`, and for steps a reader at the stated level could not follow. Fix
   what it finds.
3. Add or update the entry in `site/problems.js`, the row in the root `README.md`, and the level, card link and
   provenance in the problem's `README.md`.
4. Run `python3 tools/check_repo.py`.
