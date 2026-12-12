# How to write an explanation card

An explanation card is the page `problems/<slug>/index.html`. It explains one proof to a reader at a stated level,
with figures the reader can play with, in English and in French. The model to copy is
`problems/oeis-a088884/index.html`.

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

1. **Header.** The field tags, then the title in plain words (no sequence number, no jargon), two sentences that
   state the problem through the example, then badges: level, status (with "known result" when it is), model with
   tokens and cost. Then two boxes: "What you need" and "What you will learn".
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

A card may open its steps with a theater and tell the history of the problem in a section before "What the machine
did": see section 4b.

Each part after the header is a `<section class="step" id="...">` holding a `.step-no` and an `<h2>` in each
language. `site/card.js` builds the side menu from them: it appears in the left margin on wide screens once the
reader reaches the first step, and marks the section being read. Nothing to write in the card for it; a short id
and a short `<h2>` make a readable menu.

The field tags need two lines in the card: `<script src="../../site/problems.js"></script>` after `card.js` in
`<head>`, and `<div class="field-tags card-fields" id="fields" data-slug="<slug>"></div>` just before the `<h1>`.
`site/card.js` draws the tags from the `domains` of the problem's entry in `site/problems.js`, each one a link to
the home page filtered on that field.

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

- One self-contained page: link `../../site/card.css`, `../../site/card.js`, `../../site/problems.js` and the
  tab icon `../../site/favicon.svg`, put the styles and the script of the card's own figures inside the page.
  Nothing from the network: no CDN, no web font, no analytics.
- Reuse what `site/card.css` gives: `.stage` (a figure panel), `.tile` (a digit), `.res` (a labelled colour mark),
  `.keyfact` (a framed statement), `.stats` (stat tiles), `details.q` (a question), `.btn`, `.chip`, `table.data`.
  `site/card.js` gives `Card.el`, `Card.clear`, `Card.isPrime`, `Card.smallestFactor`, `Card.digits`,
  `Card.levelBadge`, `Card.statusBadge`, and the language helpers of section 5.
- Each figure answers one question and is driven by the reader's example. One control changes the example for the
  whole card.
- A figure keeps its size while the reader moves a control: the controls stay where they are and the text under
  the figure does not jump. Put the controls at the top of their column, and reserve the height of the tallest
  result (the `steady` helper of `problems/fermat-0-the-margin/index.html` draws every position once and sets a
  `min-height`). A value among a handful of ordered numbers (an exponent from 2 to 7) is a slider, not a row of
  buttons.
- Colour is a role, taken from the variables of `site/card.css`. At most three categories (`--r0`, `--r1`,
  `--r2`: they were checked for colour-blind separation on both backgrounds). Colour never carries a meaning
  alone: put a word next to it.
- Text keeps the text colours. Good and bad outcomes carry a sign and a word (✓ prime, ✗ = 3 × 1779).
- The page works in light and dark, at 375 px wide without sideways scrolling, with the keyboard, and with reduced
  motion. An SVG figure has an `aria-label` that says what it shows.
- Motion explains a change (a digit appears, a position is crossed out). It never loops, and nothing depends on
  it. The one exception is the slow movement of a theater (section 4b), which has a button to stop it.

## 4b. Theater and history (optional)

Two parts a card may add when the subject calls for them. The model to copy is
`problems/fermat-0-the-margin/index.html`.

**Theater.** A full-width 3D scene that stays in place while short texts scroll over it. Use one only when space
carries the idea (a surface, a lattice, a shape that must be turned to be understood); a flat figure is better
everywhere else.

- Link `../../site/stage.css` and `../../site/stage.js` after the card files. `Stage.create(canvas)` gives points,
  lines and translucent surfaces drawn as light on a dark background, an orbit camera, and `stage.project` to place
  HTML labels. It is plain WebGL: nothing is loaded from the network.
- The card's `<main>` takes the class `full`, and every part that is not the theater is wrapped in
  `<div class="col">`, which keeps the usual reading width.
- Markup: `<div class="theater">` holds a `.theater-sticky` (the canvas, a `.theater-labels` layer, a
  `.theater-hud` with the controls) and a `.theater-steps` list of `.theater-step` blocks, each with one
  `.theater-card`. An `IntersectionObserver` tells which step is at the middle of the screen; the scene moves to
  the state of that step.
- The theater is dark in both themes. Its texts are doubled in the two languages like the rest of the card, and the
  labels drawn in the scene go through `Card.t`.
- Each text of the scene says in words what the scene shows: a reader without WebGL gets the class `no-gl`, a note,
  and loses nothing of the argument. The figures after the theater prove what the scene only shows.
- The scene draws only while it is on screen. With reduced motion it jumps from state to state and does not drift.
  The slow drift has a pause button. A touch that moves up or down scrolls the page (`touch-action: pan-y`), a touch
  that moves sideways turns the scene, and the arrow keys turn it when the canvas has the focus.
- Every dot the scene lights up is computed in the page (the points of the grid that satisfy the equation), never
  placed by hand.

**History.** A section that tells where the problem comes from, as a list of dates (`ol.timeline`, with `.when`,
`.what`, a paragraph and a `.src` line; `li.key` marks the turning points).

- Every entry names its source with a link, and a claim comes from a page that was actually read. Prefer a
  reference history site or the original text to an encyclopedia article.
- Where historians are not sure (a date, an attribution, an anecdote), the entry says so. Legends are told as
  legends or left out.
- A quotation from an old text is given in our own translation, marked as such. Print the original language only
  for the words the sources agree on.
- An image is a file stored in the problem's folder (`problems/<slug>/img/`), never a link to another site. It is
  in the public domain or under a free licence, and its caption gives the author, the source page and the licence.
  A portrait whose sitter or origin is doubtful is left out.

## 5. Two languages

A card holds its English and its French in the same file, so that each figure is written once. Write the English
first, then the French. The conventions common to all files (what is translated, the fixed words) are in the
Languages section of `CLAUDE.md`.

- **Static text.** An element that holds text comes twice, marked `lang="en"` then `lang="fr"`:
  `<h2 lang="en">The game</h2>` followed by `<h2 lang="fr">Le jeu</h2>`. `site/card.css` hides the one that is not
  in the language of the page. Where an element cannot be doubled (`<summary>`, a `<button>` with a listener), put
  two `<span>` inside it. An element with no text of its own (the container of a figure, a number) is not doubled.
- **Attributes.** `aria-label`, `title`, `placeholder` and `alt` hold the English, and the French goes next to them
  in `data-fr-aria-label`, `data-fr-title` and so on. The `<title>` holds the English and its French is in
  `data-fr`. The description is two `<meta name="description">` tags, `lang="en"` and `lang="fr"`.
- **Text built in JavaScript** goes through `Card.t({ en: "…", fr: "…" })`. Put everything that draws text in
  functions that clear what they fill, call them all from one `renderAll`, and register it with
  `Card.onLang(renderAll)`: the page then draws itself again when the reader changes language. Never keep a
  translated text in a variable computed once.
- **Levels, statuses, numbers.** `Card.levelBadge(n)`, `Card.statusBadge(status)`, `Card.tokens(millions)`,
  `Card.usd(cost)` and `Card.decimal(x)` write them in the current language (`4.7 M tokens`, `4,7 M de tokens`).
- **Top bar.** Put `<button class="lang-toggle" type="button"></button>` before the theme button. `site/card.js`
  labels both buttons, and sets `<html lang>` and the title: from `?lang=fr` or `?lang=en` in the address, else the
  choice stored by the button, else the language of the browser, else English.
- **Links.** The French text links to the French files: `proof.fr.md`, `README.fr.md`.
- **French.** Natural French mathematics for the level of the card, not a word-for-word copy. Type ordinary spaces
  before `: ; ? !`, inside `« »` and in grouped digits (`60 000`): `site/card.js` makes them non-breaking. French
  runs longer than English, so check that no button, badge or figure label overflows.
- The French says nothing more and nothing less than the English, and neither claims more than `proof.md`.

## 6. Provenance figures

Run `python3 tools/session_usage.py <session log> --from <start> --to <end>` over the work on the proof, and
copy the result into the `## Provenance` section of the problem's `README.md` and into the stat tiles of the card.
The cost is an estimate at API list prices: say so, with the date of the prices. Report separately what the figures
leave out (for instance the search for a problem).

## 7. Before committing

1. Serve the repo (`python3 -m http.server 8000`) and open the card. Check both languages, light and dark, a desktop
   width and a 375 px width, every control, and that the browser console shows no error. Change language after
   using the figures: they must keep their state and change their text.
2. Give the card and `proof.md` to an independent reader (a fresh agent with no other context). Ask for mathematical
   errors, for claims that go beyond `proof.md`, and for steps a reader at the stated level could not follow. Fix
   what it finds.
3. Give the two languages of the card, and `proof.fr.md` with `proof.md`, to another independent reader. Ask for
   mistranslations, for a sentence present in one language only, and for French that claims more than the English.
   Fix what it finds.
4. Add or update the entry in `site/problems.js` (title and hook in both languages, fields in `domains`), the rows
   in the root `README.md` and `README.fr.md`, and the level, card link and provenance in the problem's `README.md` and
   `README.fr.md`.
5. Run `python3 tools/check_repo.py`.
