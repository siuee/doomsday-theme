/* Doomsday Theme site — minimal progressive-enhancement JS. No dependencies, no network. */
(function () {
  "use strict";

  var doc = document;

  function ready(fn) {
    if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", fn);
    else fn();
  }

  /* Shared polite live region for copy feedback. */
  var live;
  function announce(msg) {
    if (!live) {
      live = doc.createElement("div");
      live.className = "visually-hidden";
      live.setAttribute("role", "status");
      live.setAttribute("aria-live", "polite");
      doc.body.appendChild(live);
    }
    live.textContent = "";
    window.setTimeout(function () { live.textContent = msg; }, 30);
  }

  /* ---------- Mobile navigation ---------- */
  function initNav() {
    var toggle = doc.querySelector(".nav-toggle");
    var nav = doc.getElementById("site-nav");
    if (!toggle || !nav) return;

    function setOpen(open) {
      nav.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    }
    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });
    doc.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        toggle.focus();
      }
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest && e.target.closest("a")) setOpen(false);
    });
  }

  /* ---------- Copy to clipboard ---------- */
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = doc.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.className = "visually-hidden";
      doc.body.appendChild(ta);
      ta.select();
      try {
        doc.execCommand("copy") ? resolve() : reject(new Error("copy failed"));
      } catch (err) {
        reject(err);
      } finally {
        doc.body.removeChild(ta);
      }
    });
  }

  function initCopy() {
    var buttons = doc.querySelectorAll("[data-copy]");
    Array.prototype.forEach.call(buttons, function (btn) {
      btn.hidden = false;
      var original = btn.textContent;
      var timer;
      btn.addEventListener("click", function () {
        var value = btn.getAttribute("data-copy");
        copyText(value).then(function () {
          btn.textContent = "Copied";
          announce("Copied to clipboard");
        }, function () {
          btn.textContent = "Press Ctrl+C";
          announce("Copy failed. Select the text and copy it manually.");
        });
        window.clearTimeout(timer);
        timer = window.setTimeout(function () { btn.textContent = original; }, 2200);
      });
    });
  }

  /* ---------- Browser preview (not the live APK) ---------- */
  var LETTERS = {
    D: ["111.", "1..1", "1..1", "1..1", "111."],
    O: [".11.", "1..1", "1..1", "1..1", ".11."],
    M: ["1..1", "1111", "1111", "1..1", "1..1"]
  };

  function buildConcept(letter) {
    var el = doc.createElement("div");
    el.className = "concept";
    el.setAttribute("aria-hidden", "true");
    var grid = doc.createElement("div");
    grid.className = "concept-grid";
    var widget = doc.createElement("div");
    widget.className = "concept-widget";
    grid.appendChild(widget);
    LETTERS[letter].forEach(function (row) {
      row.split("").forEach(function (c) {
        var cell = doc.createElement("span");
        cell.className = "concept-cell " + (c === "1" ? "on" : "off");
        grid.appendChild(cell);
      });
    });
    var dock = doc.createElement("div");
    dock.className = "concept-dock";
    for (var i = 0; i < 4; i++) dock.appendChild(doc.createElement("span"));
    el.appendChild(grid);
    el.appendChild(dock);
    return el;
  }

  function initPreview() {
    var root = doc.querySelector("[data-preview]");
    if (!root) return;

    var stage = root.querySelector(".stage");
    var badge = root.querySelector(".stage-badge");
    var status = root.querySelector(".preview-status");
    var phoneWrap = root.querySelector(".preview-phone");
    var viewBtns = root.querySelectorAll("[data-view]");
    var pageBtns = root.querySelectorAll("[data-page]");
    var swatches = root.querySelectorAll("[data-swatch]");
    var playBtn = root.querySelector("[data-play]");
    var wallpaperImg = stage.querySelector('[data-layer="wallpaper"]');
    var homeImg = stage.querySelector('[data-layer="home"]');

    var layers = {
      wallpaper: wallpaperImg,
      "page-0": homeImg,
      "page-1": buildConcept("O"),
      "page-2": buildConcept("O"),
      "page-3": buildConcept("M")
    };
    ["page-1", "page-2", "page-3"].forEach(function (k) {
      stage.insertBefore(layers[k], badge);
    });

    var PAGE_NAMES = ["D", "O", "O", "M"];
    var state = { view: "wallpaper", page: 0 };

    function render(message) {
      var active = state.view === "wallpaper" ? "wallpaper" : "page-" + state.page;
      Object.keys(layers).forEach(function (k) {
        layers[k].classList.toggle("is-active", k === active);
      });
      Array.prototype.forEach.call(viewBtns, function (b) {
        b.setAttribute("aria-pressed", String(b.getAttribute("data-view") === state.view));
      });
      Array.prototype.forEach.call(pageBtns, function (b) {
        var on = state.view === "home" && Number(b.getAttribute("data-page")) === state.page;
        b.setAttribute("aria-pressed", String(on));
      });
      var text;
      if (state.view === "wallpaper") {
        text = "Browser preview — not the live APK. Screenshot of the live wallpaper.";
      } else if (state.page === 0) {
        text = "Browser preview — not the live APK. Screenshot of home page 1 (D).";
      } else {
        text = "Browser preview — not the live APK. Concept illustration of home page " +
          (state.page + 1) + " (" + PAGE_NAMES[state.page] + "), not a screenshot.";
      }
      badge.textContent = state.view === "wallpaper" || state.page === 0 ? "Screenshot" : "Concept illustration";
      if (status) status.textContent = message || text;
    }

    function setView(view) {
      state.view = view;
      render();
    }
    function setPage(page) {
      state.view = "home";
      state.page = page;
      render();
    }

    /* Demo loop (crossfade through wallpaper, D, O, O, M). Off by default. */
    var seq = [["wallpaper", 0], ["home", 0], ["home", 1], ["home", 2], ["home", 3]];
    var idx = 0;
    var timer = null;

    function step() {
      idx = (idx + 1) % seq.length;
      state.view = seq[idx][0];
      state.page = seq[idx][1];
      render(state.view === "wallpaper"
        ? "Demo playing: wallpaper."
        : "Demo playing: home page " + (state.page + 1) + " (" + PAGE_NAMES[state.page] + ").");
    }
    function play() {
      if (timer) return;
      timer = window.setInterval(step, 3200);
      playBtn.setAttribute("aria-pressed", "true");
      playBtn.textContent = "Pause demo";
      step();
    }
    function pause(silent) {
      if (!timer) return;
      window.clearInterval(timer);
      timer = null;
      playBtn.setAttribute("aria-pressed", "false");
      playBtn.textContent = "Play demo";
      if (!silent) render("Demo paused.");
    }

    Array.prototype.forEach.call(viewBtns, function (b) {
      b.addEventListener("click", function () {
        pause(true);
        setView(b.getAttribute("data-view"));
      });
    });
    Array.prototype.forEach.call(pageBtns, function (b) {
      b.addEventListener("click", function () {
        pause(true);
        setPage(Number(b.getAttribute("data-page")));
      });
    });
    Array.prototype.forEach.call(swatches, function (b) {
      b.addEventListener("click", function () {
        Array.prototype.forEach.call(swatches, function (o) { o.setAttribute("aria-pressed", "false"); });
        b.setAttribute("aria-pressed", "true");
        phoneWrap.style.setProperty("--glow-color", b.getAttribute("data-swatch"));
        if (status) {
          status.textContent = "Glow tinted with " + b.getAttribute("data-name") + " " + b.getAttribute("data-swatch") + ".";
        }
      });
    });
    if (playBtn) {
      playBtn.addEventListener("click", function () {
        if (timer) pause(); else play();
      });
    }
    doc.addEventListener("visibilitychange", function () {
      if (doc.hidden) pause(true);
    });

    render();
  }

  ready(function () {
    initNav();
    initCopy();
    initPreview();
  });
})();
