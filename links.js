/* VolpSound Static Interactions — Pure Vanilla JS, Zero NPM */
(function () {
  "use strict";

  var html = document.documentElement;
  var lang = (html.getAttribute("lang") || "en").slice(0, 2).toLowerCase();

  // Optional zero-cookie analytics hook (set your GoatCounter site code when ready)
  // Example: window.VOLPSOUND_GOATCOUNTER = "https://yourcode.goatcounter.com/count";
  function trackEvent(name, title) {
    try {
      if (window.goatcounter && typeof window.goatcounter.count === "function") {
        window.goatcounter.count({ path: name, title: title || name, event: true });
      }
    } catch (e) {}
  }

  // 1. Theme toggle (Dark default, Light optional, persisted in localStorage)
  function applyTheme(theme) {
    if (theme === "light") {
      html.setAttribute("data-theme", "light");
    } else {
      html.removeAttribute("data-theme");
    }
    document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", theme === "light" ? "true" : "false");
      btn.innerHTML = theme === "light"
        ? '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>'
        : '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>';
    });
  }

  var savedTheme = "dark";
  try { savedTheme = localStorage.getItem("volpsound_theme") || "dark"; } catch (e) {}
  applyTheme(savedTheme);

  document.addEventListener("click", function (e) {
    var toggle = e.target.closest("[data-theme-toggle]");
    if (!toggle) return;
    var next = html.getAttribute("data-theme") === "light" ? "dark" : "light";
    try { localStorage.setItem("volpsound_theme", next); } catch (err) {}
    applyTheme(next);
    trackEvent("theme/" + next, "Theme " + next);
  });

  // 2. Language selector (preserves ?utm and #hash)
  document.querySelectorAll(".lang-select").forEach(function (selector) {
    selector.addEventListener("change", function (e) {
      var targetUrl = e.target.value;
      var opt = e.target.options[e.target.selectedIndex];
      var chosenLang = opt ? opt.getAttribute("data-lang") : null;
      if (chosenLang) {
        try { localStorage.setItem("volpsound_lang", chosenLang); } catch (err) {}
      }
      if (targetUrl) {
        window.location.href = targetUrl + window.location.search + window.location.hash;
      }
    });
  });

  // Footer language links also persist manual choice
  document.querySelectorAll("a[data-lang-choice]").forEach(function (a) {
    a.addEventListener("click", function () {
      try { localStorage.setItem("volpsound_lang", a.getAttribute("data-lang-choice")); } catch (e) {}
    });
  });

  // 3. Mobile navigation drawer
  var menuBtn = document.getElementById("mobile-menu-btn");
  var drawer = document.getElementById("mobile-drawer");
  if (menuBtn && drawer) {
    menuBtn.addEventListener("click", function () {
      var open = drawer.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    drawer.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        drawer.classList.remove("open");
        menuBtn.setAttribute("aria-expanded", "false");
      });
    });
  }

  // 4. Gumroad pack category filtering
  var filterTabs = document.querySelectorAll(".filter-tab[data-filter]");
  var packCards = document.querySelectorAll(".pack-card[data-category]");
  if (filterTabs.length && packCards.length) {
    filterTabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        var filter = tab.getAttribute("data-filter");
        filterTabs.forEach(function (t) {
          t.setAttribute("aria-pressed", t === tab ? "true" : "false");
        });
        packCards.forEach(function (card) {
          var show = filter === "all" || card.getAttribute("data-category") === filter;
          card.classList.toggle("hidden", !show);
        });
        trackEvent("filter/" + filter, "Pack Filter " + filter);
      });
    });
  }

  // 5. Outbound click tracking hook
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[data-track]");
    if (a) trackEvent("click/" + a.getAttribute("data-track"), a.textContent.trim().slice(0, 60));
  });

  // 6. Interactive Frequency Finder + Safe Low-Volume Web Audio Reference Tone
  var catalog = window.VOLPSOUND_CATALOG;
  var finderEl = document.getElementById("freq-finder");
  if (catalog && finderEl && Array.isArray(catalog.freqs)) {
    var chipsWrap = document.getElementById("freq-chips");
    var hzBig = document.getElementById("freq-selected-hz");
    var statsLine = document.getElementById("freq-stats-line");
    var amLink = document.getElementById("freq-am-link");
    var ytLink = document.getElementById("freq-yt-link");
    var ytSub = document.getElementById("freq-yt-sub");
    var gumLink = document.getElementById("freq-gum-link");
    var gumSub = document.getElementById("freq-gum-sub");
    var colorWrap = document.getElementById("freq-colors-wrap");
    var colorGrid = document.getElementById("freq-colors-grid");
    var notchPath = document.getElementById("spectrum-notch-path");
    var notchMarker = document.getElementById("spectrum-notch-marker");
    var notchLabel = document.getElementById("spectrum-notch-label");
    var toneBtn = document.getElementById("tone-toggle-btn");
    var toneVol = document.getElementById("tone-volume-slider");

    var currentHz = 6000; // #1 Apple Music revenue frequency
    var audioCtx = null;
    var osc = null;
    var gainNode = null;
    var autoStopTimer = null;
    var isPlaying = false;

    function stopTone() {
      if (autoStopTimer) { clearTimeout(autoStopTimer); autoStopTimer = null; }
      if (gainNode && audioCtx) {
        try {
          var now = audioCtx.currentTime;
          gainNode.gain.cancelScheduledValues(now);
          gainNode.gain.setValueAtTime(gainNode.gain.value, now);
          gainNode.gain.linearRampToValueAtTime(0.0001, now + 0.12);
        } catch (e) {}
      }
      var oldOsc = osc;
      osc = null;
      if (oldOsc) {
        setTimeout(function () {
          try { oldOsc.stop(); oldOsc.disconnect(); } catch (e) {}
        }, 140);
      }
      isPlaying = false;
      if (toneBtn) {
        toneBtn.textContent = catalog.labels.play;
        toneBtn.setAttribute("aria-pressed", "false");
      }
    }

    function startTone(freqHz) {
      stopTone();
      try {
        var AC = window.AudioContext || window.webkitAudioContext;
        if (!AC) return;
        if (!audioCtx) audioCtx = new AC();
        if (audioCtx.state === "suspended") audioCtx.resume();
        var vol = toneVol ? (parseFloat(toneVol.value) / 100) * 0.08 : 0.03;
        osc = audioCtx.createOscillator();
        gainNode = audioCtx.createGain();
        osc.type = "sine";
        osc.frequency.setValueAtTime(freqHz, audioCtx.currentTime);
        gainNode.gain.setValueAtTime(0.0001, audioCtx.currentTime);
        gainNode.gain.linearRampToValueAtTime(vol, audioCtx.currentTime + 0.15);
        osc.connect(gainNode);
        gainNode.connect(audioCtx.destination);
        osc.start();
        isPlaying = true;
        if (toneBtn) {
          toneBtn.textContent = catalog.labels.stop;
          toneBtn.setAttribute("aria-pressed", "true");
        }
        trackEvent("tone/" + freqHz, "Tone Preview " + freqHz + "Hz");
        // Safety auto-stop after 10 seconds
        autoStopTimer = setTimeout(stopTone, 10000);
      } catch (e) {
        stopTone();
      }
    }

    if (toneBtn) {
      toneBtn.addEventListener("click", function () {
        if (isPlaying) stopTone();
        else startTone(currentHz);
      });
    }

    if (toneVol) {
      toneVol.addEventListener("input", function () {
        if (isPlaying && gainNode && audioCtx) {
          var v = (parseFloat(toneVol.value) / 100) * 0.08;
          gainNode.gain.setTargetAtTime(v, audioCtx.currentTime, 0.04);
        }
      });
    }

    function drawSpectrum(hz) {
      if (!notchPath) return;
      // Map 4000..12000 Hz cleanly onto SVG x: 70..530
      var t = (hz - 4000) / (12000 - 4000);
      var cx = 70 + t * 460;
      var w = 34;
      var d = "M 10 38 L " + (cx - w).toFixed(1) + " 38 "
            + "C " + (cx - w * 0.45).toFixed(1) + " 38, " + (cx - 10).toFixed(1) + " 96, " + cx.toFixed(1) + " 96 "
            + "C " + (cx + 10).toFixed(1) + " 96, " + (cx + w * 0.45).toFixed(1) + " 38, " + (cx + w).toFixed(1) + " 38 "
            + "L 590 38";
      notchPath.setAttribute("d", d);
      if (notchMarker) {
        notchMarker.setAttribute("cx", cx.toFixed(1));
        notchMarker.setAttribute("cy", "96");
      }
      if (notchLabel) {
        notchLabel.setAttribute("x", cx.toFixed(1));
        notchLabel.textContent = (hz / 1000).toFixed(1) + " kHz";
      }
    }

    function selectFreq(hz) {
      var item = catalog.freqs.find(function (f) { return f.hz === hz; }) || catalog.freqs[4];
      currentHz = item.hz;

      if (isPlaying && osc && audioCtx) {
        osc.frequency.setTargetAtTime(currentHz, audioCtx.currentTime, 0.03);
      }

      if (chipsWrap) {
        chipsWrap.querySelectorAll(".freq-btn").forEach(function (b) {
          b.setAttribute("aria-pressed", Number(b.getAttribute("data-hz")) === item.hz ? "true" : "false");
        });
      }

      if (hzBig) hzBig.textContent = item.label;
      if (statsLine) {
        var parts = [];
        if (item.note && catalog.notes[item.note]) parts.push(catalog.notes[item.note]);
        if (item.yt_views) parts.push("YT: " + item.yt_views.toLocaleString() + " v · " + item.yt_hours + " h");
        if (item.am_streams) parts.push("AM: " + item.am_streams.toLocaleString() + " streams");
        statsLine.textContent = parts.join(" · ");
      }

      if (amLink) {
        amLink.setAttribute("href", item.am);
        amLink.setAttribute("data-track", "apple_single_" + item.hz);
      }

      var useEs = (lang === "es");
      var ytUrl = useEs ? item.yt_es : item.yt_en;
      var ytDesc = useEs ? item.yt_es_label : item.yt_en_label;
      if (ytLink) {
        ytLink.setAttribute("href", ytUrl);
        ytLink.setAttribute("data-track", "yt_freq_" + item.hz);
      }
      if (ytSub) ytSub.textContent = ytDesc;

      if (gumLink) {
        gumLink.setAttribute("href", "https://volpsound.gumroad.com/l/" + item.gumroad + "?utm_source=volpsoundm&utm_medium=freq_finder&utm_campaign=" + item.gumroad + "_" + lang);
        gumLink.setAttribute("data-track", "gumroad_freq_" + item.hz);
      }
      if (gumSub) gumSub.textContent = catalog.packNames[item.gumroad] || catalog.labels.gumSub;

      if (colorWrap && colorGrid) {
        colorGrid.innerHTML = "";
        if (item.colors && item.colors.length) {
          colorWrap.style.display = "block";
          item.colors.forEach(function (pair) {
            var a = document.createElement("a");
            a.className = "color-track-link";
            a.href = pair[1];
            a.target = "_blank";
            a.rel = "noopener noreferrer";
            a.setAttribute("data-track", "apple_color_" + pair[0].toLowerCase() + "_" + item.hz);
            a.textContent = pair[0] + " · " + item.label;
            colorGrid.appendChild(a);
          });
        } else {
          colorWrap.style.display = "none";
        }
      }

      drawSpectrum(item.hz);
    }

    if (chipsWrap) {
      chipsWrap.addEventListener("click", function (e) {
        var btn = e.target.closest(".freq-btn[data-hz]");
        if (!btn) return;
        selectFreq(Number(btn.getAttribute("data-hz")));
      });
    }

    selectFreq(currentHz);
    window.addEventListener("pagehide", stopTone);
  }

  // 7. Compact scroll-revealed device bar (never blocks arrival!)
  (function initSmartBar() {
    var dismissed = false;
    try { dismissed = sessionStorage.getItem("volpsound_bar_closed") === "1"; } catch (e) {}
    if (dismissed) return;

    var bar = document.getElementById("volp-smart-cta-bar");
    if (!bar) return;

    var ua = (navigator.userAgent || "").toLowerCase();
    var isAndroid = /android/i.test(ua);
    var playUrl = "https://play.google.com/store/apps/details?id=com.volpcs.volptasksapp&referrer=" +
      encodeURIComponent("utm_source=volpsoundm&utm_medium=web&utm_campaign=smart_bar_" + lang);
    var freeUrl = "https://volpsound.gumroad.com/l/free-sampler?utm_source=volpsoundm&utm_medium=web&utm_campaign=smart_bar_" + lang;
    var appleUrl = "https://music.apple.com/artist/volpsound/1885946987";

    var primary = bar.querySelector("[data-smart-primary]");
    var secondary = bar.querySelector("[data-smart-secondary]");
    if (isAndroid) {
      if (primary) { primary.href = playUrl; primary.textContent = primary.getAttribute("data-android-label") || "Google Play"; }
      if (secondary) { secondary.href = freeUrl; secondary.textContent = secondary.getAttribute("data-free-label") || "Free WAV"; }
    } else {
      if (primary) { primary.href = freeUrl; }
      if (secondary) { secondary.href = appleUrl; }
    }

    var closeBtn = bar.querySelector(".smart-cta-close");
    if (closeBtn) {
      closeBtn.addEventListener("click", function () {
        bar.classList.remove("visible");
        try { sessionStorage.setItem("volpsound_bar_closed", "1"); } catch (e) {}
      });
    }

    var ticking = false;
    function onScroll() {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(function () {
        bar.classList.toggle("visible", window.scrollY > 520);
        ticking = false;
      });
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  })();
})();
