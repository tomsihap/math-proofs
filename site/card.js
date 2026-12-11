// Shared helpers of the site: language and theme switches, small DOM helpers, level and status badges, number
// formats, exact arithmetic on small integers. No dependency, no network request. Every page loads this file with
// a plain <script> tag in <head>, so that the language is set before the body is drawn.

(function () {
  "use strict";

  var root = document.documentElement;
  function read(key) { try { return localStorage.getItem(key); } catch (e) { return null; } }
  function write(key, value) { try { localStorage.setItem(key, value); } catch (e) { /* storage unavailable */ } }

  // ---- language ----
  // A page holds its two languages. Static text comes in twin elements marked lang="en" and lang="fr", and
  // site/card.css hides the ones that do not match <html lang>. Text built in JavaScript goes through Card.t, and
  // the page draws it again when the language changes (Card.onLang).
  // Choice, in this order: ?lang=fr|en in the address, the choice stored by the button, the browser, English.
  var LANGS = ["en", "fr"];
  function initialLang() {
    var fromUrl = /[?&]lang=([a-z]+)/.exec(window.location.search);
    if (fromUrl && LANGS.indexOf(fromUrl[1]) >= 0) { write("lang", fromUrl[1]); return fromUrl[1]; }
    var stored = read("lang");
    if (LANGS.indexOf(stored) >= 0) return stored;
    var wanted = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];
    for (var i = 0; i < wanted.length; i++) {
      var code = String(wanted[i]).slice(0, 2).toLowerCase();
      if (LANGS.indexOf(code) >= 0) return code;
    }
    return "en";
  }
  var lang = initialLang();
  root.setAttribute("lang", lang);
  var listeners = [];

  // Sources are written with ordinary spaces. This puts a non-breaking space where a line must not break: inside
  // grouped digits (60 000) in both languages, and in French before : ; ? ! » % $ and after «.
  function spaces(text, language) {
    text = text.replace(/(\d) (?=\d{3}(?!\d))/g, "$1\u00a0");
    if (language === "fr") {
      text = text.replace(/ ([:;?!»%$])/g, "\u00a0$1").replace(/« /g, "«\u00a0").replace(/(\d) (?=M\b)/g, "$1\u00a0");
    }
    return text;
  }

  // t({ en: "prime", fr: "premier" }) -> the text in the current language. A plain string is returned as it is.
  function t(text) {
    if (text === null || typeof text !== "object") return text;
    var value = text[lang] !== undefined ? text[lang] : text.en;
    return typeof value === "string" ? spaces(value, lang) : value;
  }

  // <title data-fr="..."> and attributes such as aria-label with a data-fr-aria-label twin follow the language.
  var ATTRS = ["aria-label", "title", "placeholder", "alt"];
  function applyTitle() {
    var title = document.querySelector("title");
    if (!title || !title.hasAttribute("data-fr")) return;
    if (!title.hasAttribute("data-en")) title.setAttribute("data-en", title.textContent);
    title.textContent = spaces(title.getAttribute("data-" + lang), lang);
  }
  function applyAttributes() {
    ATTRS.forEach(function (name) {
      var nodes = document.querySelectorAll("[data-fr-" + name + "]");
      Array.prototype.forEach.call(nodes, function (node) {
        if (!node.hasAttribute("data-en-" + name)) node.setAttribute("data-en-" + name, node.getAttribute(name) || "");
        node.setAttribute(name, spaces(node.getAttribute("data-" + lang + "-" + name), lang));
      });
    });
  }
  function fixStaticSpaces() {
    LANGS.forEach(function (code) {
      var blocks = document.querySelectorAll("body [lang='" + code + "']");
      Array.prototype.forEach.call(blocks, function (block) {
        var walker = document.createTreeWalker(block, NodeFilter.SHOW_TEXT, null);
        var node;
        while ((node = walker.nextNode())) {
          var fixed = spaces(node.nodeValue, code);
          if (fixed !== node.nodeValue) node.nodeValue = fixed;
        }
      });
    });
  }

  // ---- theme: follows the system, the button overrides it for this browser ----
  var storedTheme = read("theme");
  if (storedTheme === "light" || storedTheme === "dark") root.setAttribute("data-theme", storedTheme);

  function currentTheme() {
    var forced = root.getAttribute("data-theme");
    if (forced) return forced;
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  // ---- the two buttons of the top bar ----
  function labelButtons() {
    var themeButton = document.querySelector(".theme-toggle");
    if (themeButton) {
      themeButton.textContent = currentTheme() === "dark"
        ? t({ en: "Light mode", fr: "Mode clair" })
        : t({ en: "Dark mode", fr: "Mode sombre" });
    }
    var langButton = document.querySelector(".lang-toggle");
    if (langButton) {
      var other = lang === "fr" ? "en" : "fr";
      langButton.textContent = other === "fr" ? "Français" : "English";
      langButton.setAttribute("lang", other);
    }
  }

  function setLang(next) {
    if (LANGS.indexOf(next) < 0 || next === lang) return;
    lang = next;
    root.setAttribute("lang", lang);
    write("lang", lang);
    try {
      // Keep the address in step: a reload or a copied link then shows the same language.
      var url = new URL(window.location.href);
      url.searchParams.set("lang", lang);
      window.history.replaceState(null, "", url);
    } catch (e) { /* address left as it is */ }
    applyTitle(); applyAttributes(); labelButtons(); drawFields(); buildToc();
    listeners.forEach(function (redraw) { redraw(lang); });
  }

  applyTitle();
  document.addEventListener("DOMContentLoaded", function () {
    applyTitle(); applyAttributes(); fixStaticSpaces(); labelButtons(); drawFields(); buildToc();
    var themeButton = document.querySelector(".theme-toggle");
    if (themeButton) {
      themeButton.addEventListener("click", function () {
        var next = currentTheme() === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", next);
        write("theme", next);
        labelButtons();
      });
    }
    var langButton = document.querySelector(".lang-toggle");
    if (langButton) langButton.addEventListener("click", function () { setLang(lang === "fr" ? "en" : "fr"); });
  });

  // ---- DOM ----
  // el("span.tile.pop", {title: "x"}, "5", otherNode) -> element
  function el(spec, attrs) {
    var parts = spec.split(".");
    var node = document.createElement(parts[0] || "div");
    if (parts.length > 1) node.className = parts.slice(1).join(" ");
    var start = 1;
    if (attrs && typeof attrs === "object" && !(attrs instanceof Node)) {
      Object.keys(attrs).forEach(function (key) {
        if (key === "style") node.style.cssText = attrs[key];
        else node.setAttribute(key, attrs[key]);
      });
      start = 2;
    }
    for (var i = start; i < arguments.length; i++) {
      var child = arguments[i];
      if (child === null || child === undefined || child === false) continue;
      node.appendChild(child instanceof Node ? child : document.createTextNode(String(child)));
    }
    return node;
  }

  function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); return node; }

  // ---- levels and statuses ----
  // The names of CLAUDE.md. The status vocabulary stays in English in the files; French shows a translation first.
  var LEVELS = {
    en: { 1: "Curious", 2: "High school", 3: "Undergraduate", 4: "Advanced", 5: "Research" },
    fr: { 1: "Curieux", 2: "Lycée", 3: "Licence", 4: "Avancé", 5: "Recherche" }
  };
  var STATUS_FR = {
    "in progress": "en cours",
    "conjecture": "conjecture",
    "proof sketch": "esquisse de preuve",
    "proved": "démontré",
    "formally verified": "vérifié formellement",
    "refuted": "réfuté",
    "abandoned": "abandonné"
  };

  // Five dots, the first `level` filled. The text label next to it carries the same information.
  function levelDots(level) {
    var wrap = el("span.level-dots", { "aria-hidden": "true" });
    for (var i = 1; i <= 5; i++) wrap.appendChild(el(i <= level ? "i.on" : "i"));
    return wrap;
  }
  function levelText(level) {
    return t({ en: "Level " + level + ": " + LEVELS.en[level], fr: "Niveau " + level + " : " + LEVELS.fr[level] });
  }
  function levelBadge(level) {
    var text = levelText(level);
    return el("span.badge", { title: text }, levelDots(level), el("strong", text));
  }
  function statusBadge(status) {
    var french = STATUS_FR[status];
    var cls = "span.badge.st-" + String(status).replace(/ /g, "-");
    if (lang !== "fr" || !french) return el(cls, el("strong", status));
    return el(cls, el("strong", french), french === status ? null : " (" + status + ")");
  }

  // ---- fields of mathematics ----
  // The vocabulary of CLAUDE.md, in display order. tools/check_repo.py checks that every key used in
  // site/problems.js is here. Each field has one colour (--d-<key> in site/card.css), always shown with its name.
  var DOMAINS = {
    "number-theory": { en: "Number theory", fr: "Arithmétique",
      hint: { en: "Whole numbers, primes, divisibility", fr: "Nombres entiers, nombres premiers, divisibilité" } },
    "algebra": { en: "Algebra", fr: "Algèbre",
      hint: { en: "Equations, structures, symmetries", fr: "Équations, structures, symétries" } },
    "combinatorics": { en: "Combinatorics", fr: "Combinatoire",
      hint: { en: "Counting and arranging", fr: "Compter et dénombrer" } },
    "graph-theory": { en: "Graph theory", fr: "Théorie des graphes",
      hint: { en: "Points joined by lines or arrows", fr: "Des points reliés par des traits ou des flèches" } },
    "analysis": { en: "Analysis", fr: "Analyse",
      hint: { en: "Limits, series, functions", fr: "Limites, séries, fonctions" } },
    "geometry": { en: "Geometry", fr: "Géométrie",
      hint: { en: "Shapes, distances, angles", fr: "Figures, distances, angles" } },
    "topology": { en: "Topology", fr: "Topologie",
      hint: { en: "Shapes up to stretching", fr: "Les formes, à déformation près" } },
    "probability": { en: "Probability", fr: "Probabilités",
      hint: { en: "Chance and randomness", fr: "Le hasard et ses lois" } },
    "logic": { en: "Logic", fr: "Logique",
      hint: { en: "Proofs, sets, foundations", fr: "Preuves, ensembles, fondements" } },
    "computer-science": { en: "Computer science", fr: "Informatique théorique",
      hint: { en: "Algorithms and computation", fr: "Algorithmes et calcul" } }
  };
  var DOMAIN_KEYS = Object.keys(DOMAINS);
  function domainName(key) { return DOMAINS[key] ? t(DOMAINS[key]) : key; }
  // A tag is a span; with href it is a link (the cards link each field to the home page filtered on it).
  function domainTag(key, href) {
    var d = DOMAINS[key];
    var attrs = { style: "--c: var(--d-" + key + ", var(--text-2))", title: d ? t(d.hint) : key };
    if (href) attrs.href = href;
    return el((href ? "a" : "span") + ".field-tag", attrs, domainName(key));
  }

  // ---- the fields of a card ----
  // A card holds <div class="field-tags card-fields" id="fields" data-slug="<slug>"></div> and loads
  // site/problems.js: the fields come from its entry there, so they are written in one place only.
  function drawFields() {
    var box = document.getElementById("fields");
    if (!box || !window.PROBLEMS) return;
    var slug = box.getAttribute("data-slug");
    var entry = window.PROBLEMS.filter(function (p) { return p.slug === slug; })[0];
    clear(box);
    if (!entry) return;
    box.setAttribute("aria-label", t({ en: "Fields of mathematics", fr: "Domaines des mathématiques" }));
    (entry.domains || []).forEach(function (key) {
      box.appendChild(domainTag(key, "../../?field=" + key + "&lang=" + lang));
    });
  }

  // ---- the side menu of a card ----
  // Built from the sections of the page: every <section class="step" id="..."> with its .step-no and <h2> in the
  // current language. It stays hidden while the reader is in the header, fades in once the first step reaches the
  // middle of the screen, and marks the section being read. site/card.css shows it only on wide screens.
  var toc = null, tocLinks = [], tocSections = [], tocTicking = false;
  function textIn(section, selector) {
    var node = section.querySelector(selector + "[lang='" + lang + "']") || section.querySelector(selector);
    return node ? node.textContent.replace(/\s+/g, " ").trim() : "";
  }
  function buildToc() {
    tocSections = Array.prototype.slice.call(document.querySelectorAll("main section.step[id]"));
    if (tocSections.length < 2) return;
    if (!toc) {
      toc = el("nav.toc");
      document.body.appendChild(toc);
      window.addEventListener("scroll", scheduleToc, { passive: true });
      window.addEventListener("resize", scheduleToc);
    }
    clear(toc);
    toc.setAttribute("aria-label", t({ en: "On this page", fr: "Sur cette page" }));
    toc.appendChild(el("a.toc-title", { href: "#" }, t({ en: "On this page", fr: "Sur cette page" })));
    var list = el("ol");
    tocLinks = tocSections.map(function (section) {
      var number = /\d+/.exec(textIn(section, ".step-no"));
      var link = el("a", { href: "#" + section.id },
        el("span.toc-no", number ? number[0] : "·"), el("span.toc-text", textIn(section, "h2")));
      list.appendChild(el("li", link));
      return link;
    });
    toc.appendChild(list);
    toc.querySelector(".toc-title").addEventListener("click", function (event) {
      event.preventDefault();
      window.scrollTo({ top: 0 });
    });
    updateToc();
  }
  function scheduleToc() {
    if (tocTicking) return;
    tocTicking = true;
    window.requestAnimationFrame(function () { tocTicking = false; updateToc(); });
  }
  function updateToc() {
    if (!toc) return;
    var line = window.innerHeight * 0.4, current = -1;
    tocSections.forEach(function (section, i) { if (section.getBoundingClientRect().top <= line) current = i; });
    // Past the end of the page, the last section is the one being read even if it is too short to reach the line.
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) current = tocSections.length - 1;
    toc.classList.toggle("shown", current >= 0);
    tocLinks.forEach(function (link, i) {
      if (i === current) link.setAttribute("aria-current", "true"); else link.removeAttribute("aria-current");
      link.classList.toggle("done", i < current);
    });
  }

  // ---- numbers, written the way the language writes them ----
  function decimal(value, places) {
    var text = value.toFixed(places === undefined ? 1 : places);
    return lang === "fr" ? text.replace(".", ",") : text;
  }
  // usd(3.38) -> "$3.38" or "3,38 $"; tokens(4.7) -> "4.7 M tokens" or "4,7 M de tokens" (millions of tokens).
  function usd(value) { return lang === "fr" ? decimal(value, 2) + "\u00a0$" : "$" + decimal(value, 2); }
  function tokens(millions) {
    return decimal(millions) + (lang === "fr" ? "\u00a0M de tokens" : "\u00a0M tokens");
  }

  // ---- arithmetic (exact for integers below 2^53) ----
  // Smallest prime factor of n >= 2, by trial division. Fine up to about 10^13.
  function smallestFactor(n) {
    if (n % 2 === 0) return 2;
    if (n % 3 === 0) return 3;
    for (var f = 5; f * f <= n; f += 6) {
      if (n % f === 0) return f;
      if (n % (f + 2) === 0) return f + 2;
    }
    return n;
  }
  function isPrime(n) { return n >= 2 && smallestFactor(n) === n; }
  function digits(n) { return String(n).split("").map(Number); }
  function digitSum(n) { return digits(n).reduce(function (a, b) { return a + b; }, 0); }
  function group(n) { return n.toLocaleString("en-US").replace(/,/g, " "); }

  window.Card = {
    t: t, setLang: setLang, onLang: function (redraw) { listeners.push(redraw); },
    el: el, clear: clear,
    levelDots: levelDots, levelText: levelText, levelBadge: levelBadge, statusBadge: statusBadge,
    DOMAINS: DOMAINS, DOMAIN_KEYS: DOMAIN_KEYS, domainName: domainName, domainTag: domainTag,
    decimal: decimal, usd: usd, tokens: tokens,
    smallestFactor: smallestFactor, isPrime: isPrime, digits: digits, digitSum: digitSum, group: group
  };
  // Card.lang is the current language; Card.LEVELS holds the level names in that language.
  Object.defineProperty(window.Card, "lang", { get: function () { return lang; } });
  Object.defineProperty(window.Card, "LEVELS", { get: function () { return LEVELS[lang]; } });
})();
