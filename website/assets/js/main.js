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

  /* ---------- Browser preview (live-wallpaper loops; not the live APK) ---------- */
  function initPreview() {
    var root = doc.querySelector("[data-preview]");
    if (!root) return;

    var stage = root.querySelector(".stage");
    var badge = root.querySelector(".stage-badge");
    var status = root.querySelector(".preview-status");
    var phoneWrap = root.querySelector(".preview-phone");
    var viewBtns = root.querySelectorAll("[data-view]");
    var swatches = root.querySelectorAll("[data-swatch]");
    var playBtn = root.querySelector("[data-play]");
    var wallpaperLayer = stage.querySelector('[data-layer="wallpaper"]');
    var homeLayer = stage.querySelector('[data-layer="home"]');

    var layers = { wallpaper: wallpaperLayer, home: homeLayer };
    var state = { view: "wallpaper" };

    function syncPlayback() {
      Object.keys(layers).forEach(function (k) {
        var el = layers[k];
        if (!el || el.tagName !== "VIDEO") return;
        if (k === state.view) {
          var playPromise = el.play();
          if (playPromise && playPromise.catch) playPromise.catch(function () {});
        } else {
          el.pause();
        }
      });
    }

    function render(message) {
      Object.keys(layers).forEach(function (k) {
        layers[k].classList.toggle("is-active", k === state.view);
      });
      Array.prototype.forEach.call(viewBtns, function (b) {
        b.setAttribute("aria-pressed", String(b.getAttribute("data-view") === state.view));
      });
      if (badge) badge.textContent = "Live loop";
      syncPlayback();
      var text = state.view === "wallpaper"
        ? "Browser preview — not the live APK. Live wallpaper loop A."
        : "Browser preview — not the live APK. Home/lock use this same live wallpaper loop.";
      if (status) status.textContent = message || text;
    }

    function setView(view) {
      state.view = view;
      render();
    }

    /* Demo loop: alternate between the two wallpaper loops. Off by default. */
    var seq = ["wallpaper", "home"];
    var idx = 0;
    var timer = null;

    function step() {
      idx = (idx + 1) % seq.length;
      state.view = seq[idx];
      render(state.view === "wallpaper"
        ? "Demo playing: wallpaper loop."
        : "Demo playing: home/lock loop (same live wallpaper).");
    }
    function play() {
      if (timer) return;
      timer = window.setInterval(step, 6400);
      playBtn.setAttribute("aria-pressed", "true");
      playBtn.textContent = "Pause swap";
      step();
    }
    function pause(silent) {
      if (!timer) return;
      window.clearInterval(timer);
      timer = null;
      playBtn.setAttribute("aria-pressed", "false");
      playBtn.textContent = "Swap loops";
      if (!silent) render("Demo paused.");
    }

    Array.prototype.forEach.call(viewBtns, function (b) {
      b.addEventListener("click", function () {
        pause(true);
        setView(b.getAttribute("data-view"));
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
