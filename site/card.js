// Shared helpers of the site: theme toggle, small DOM helpers, level dots, exact arithmetic on small integers.
// No dependency, no network request. Every page loads this file with a plain <script> tag.

(function () {
  "use strict";

  // ---- theme: follows the system, the button overrides it for this browser ----
  var root = document.documentElement;
  var stored = null;
  try { stored = localStorage.getItem("theme"); } catch (e) { /* storage unavailable */ }
  if (stored === "light" || stored === "dark") root.setAttribute("data-theme", stored);

  function currentTheme() {
    var forced = root.getAttribute("data-theme");
    if (forced) return forced;
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  document.addEventListener("DOMContentLoaded", function () {
    var button = document.querySelector(".theme-toggle");
    if (!button) return;
    function label() { button.textContent = currentTheme() === "dark" ? "Light mode" : "Dark mode"; }
    label();
    button.addEventListener("click", function () {
      var next = currentTheme() === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("theme", next); } catch (e) { /* storage unavailable */ }
      label();
    });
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

  // Five dots, the first `level` filled. The text label next to it carries the same information.
  function levelDots(level) {
    var wrap = el("span.level-dots", { "aria-hidden": "true" });
    for (var i = 1; i <= 5; i++) wrap.appendChild(el(i <= level ? "i.on" : "i"));
    return wrap;
  }

  var LEVELS = {
    1: "Curious",
    2: "High school",
    3: "Undergraduate",
    4: "Advanced",
    5: "Research"
  };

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
  function group(n) { return n.toLocaleString("en-US").replace(/,/g, " "); }

  window.Card = {
    el: el, clear: clear, levelDots: levelDots, LEVELS: LEVELS,
    smallestFactor: smallestFactor, isPrime: isPrime, digits: digits, digitSum: digitSum, group: group
  };
})();
