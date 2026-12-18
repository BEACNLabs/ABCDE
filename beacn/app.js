/* beacnpool.org — lightweight progressive enhancements.
   Core content, navigation, receipts, and poster work with JavaScript off. */
(() => {
  "use strict";

  const root = document.documentElement;
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  /* ------------------------------------------------------------------
     1. Theme toggle (dark obsidian default / warm archival paper light)
     ------------------------------------------------------------------ */
  const themeBtn = document.getElementById("theme-toggle");
  const themeLabel = themeBtn ? themeBtn.querySelector(".theme-label") : null;
  const sunIcon = themeBtn ? themeBtn.querySelector(".ico-sun") : null;
  const moonIcon = themeBtn ? themeBtn.querySelector(".ico-moon") : null;
  const metaTheme = document.querySelector('meta[name="theme-color"]');

  function syncThemeUI() {
    const isLight = root.getAttribute("data-theme") === "light";
    if (themeBtn) {
      themeBtn.hidden = false;
      themeBtn.setAttribute("aria-label", isLight ? "Switch to dark theme" : "Switch to light theme");
    }
    if (themeLabel) themeLabel.textContent = isLight ? "Dark" : "Light";
    if (sunIcon) sunIcon.toggleAttribute("hidden", isLight);
    if (moonIcon) moonIcon.toggleAttribute("hidden", !isLight);
    if (metaTheme) metaTheme.setAttribute("content", isLight ? "#f4f0e8" : "#07090e");
  }

  syncThemeUI();

  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
      if (next === "light") {
        root.setAttribute("data-theme", "light");
      } else {
        root.removeAttribute("data-theme");
      }
      try {
        localStorage.setItem("beacn-theme", next);
      } catch (_) {
        /* ignore unavailable storage */
      }
      syncThemeUI();
    });
  }

  /* ------------------------------------------------------------------
     2. Copy buttons with Clipboard API + selectable fallback + live status
     ------------------------------------------------------------------ */
  const liveRegion = document.getElementById("sr-status");

  function announce(msg) {
    if (!liveRegion) return;
    liveRegion.textContent = "";
    window.setTimeout(() => {
      liveRegion.textContent = msg;
    }, 20);
  }

  function fallbackCopy(text) {
    const ta = document.createElement("textarea");
    const previous = document.activeElement;
    try {
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      ta.style.pointerEvents = "none";
      document.body.appendChild(ta);
      ta.select();
      return document.execCommand("copy");
    } catch (_) {
      return false;
    } finally {
      ta.remove();
      previous?.focus({preventScroll: true});
    }
  }

  document.querySelectorAll("[data-copy]").forEach((btn) => {
    btn.hidden = false;
    const labelEl = btn.querySelector(".copy-text");
    const defaultText = labelEl ? labelEl.textContent : "Copy";
    let timer = null;

    btn.addEventListener("click", async () => {
      const text = btn.getAttribute("data-copy") || "";
      const name = btn.getAttribute("data-copy-label") || "Value";
      let ok = false;

      if (navigator.clipboard && window.isSecureContext) {
        try {
          await navigator.clipboard.writeText(text);
          ok = true;
        } catch (_) {
          ok = fallbackCopy(text);
        }
      } else {
        ok = fallbackCopy(text);
      }

      if (timer) window.clearTimeout(timer);
      if (ok) {
        btn.setAttribute("data-copied", "true");
        if (labelEl) labelEl.textContent = "Copied";
        announce(`${name} copied to clipboard.`);
      } else {
        btn.removeAttribute("data-copied");
        const value = btn.parentElement.querySelector("code, .receipt-val");
        if (value) window.getSelection()?.selectAllChildren(value);
        if (labelEl) labelEl.textContent = "Retry";
        announce(`Could not copy ${name} automatically.`);
      }
      timer = window.setTimeout(() => {
        btn.removeAttribute("data-copied");
        if (labelEl) labelEl.textContent = defaultText;
      }, 2200);
    });
  });

  /* ------------------------------------------------------------------
     3. Pointer spotlight on cards (fine pointer + motion allowed only)
     ------------------------------------------------------------------ */
  const finePointer = window.matchMedia("(pointer: fine)");
  if (finePointer.matches && !reducedMotion.matches) {
    const targets = document.querySelectorAll(".showcase-card, .dock-item");
    targets.forEach((el) => {
      el.addEventListener(
        "pointermove",
        (e) => {
          const r = el.getBoundingClientRect();
          el.style.setProperty("--mx", `${(e.clientX - r.left).toFixed(1)}px`);
          el.style.setProperty("--my", `${(e.clientY - r.top).toFixed(1)}px`);
        },
        { passive: true }
      );
    });
  }

  /* ------------------------------------------------------------------
     4. Subtle harbor sky dust/starlight canvas (pauses offscreen/hidden)
     ------------------------------------------------------------------ */
  const canvas = document.getElementById("harbor-sky");
  const hero = document.querySelector(".hero");

  if (canvas && hero && !reducedMotion.matches) {
    const ctx = canvas.getContext("2d");
    if (ctx) {
      let width = 0;
      let height = 0;
      let dpr = 1;
      let rafId = 0;
      let visible = true;
      const motes = [];
      const COUNT = 36;

      function seed() {
        motes.length = 0;
        for (let i = 0; i < COUNT; i++) {
          const warm = i % 3 === 0;
          const cool = i % 3 === 1;
          motes.push({
            x: Math.random() * width,
            y: Math.random() * height,
            r: 0.7 + Math.random() * 1.4,
            vx: (Math.random() - 0.5) * 0.14,
            vy: -0.04 - Math.random() * 0.12,
            phase: Math.random() * Math.PI * 2,
            speed: 0.008 + Math.random() * 0.012,
            color: warm ? "245,184,86" : cool ? "56,217,238" : "235,240,252",
          });
        }
      }

      function resize() {
        const rect = hero.getBoundingClientRect();
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        width = Math.max(1, Math.floor(rect.width));
        height = Math.max(1, Math.floor(rect.height));
        canvas.width = Math.floor(width * dpr);
        canvas.height = Math.floor(height * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        if (motes.length === 0) seed();
      }

      function draw() {
        if (!visible || document.hidden || reducedMotion.matches) {
          rafId = 0;
          return;
        }
        ctx.clearRect(0, 0, width, height);
        const isLight = root.getAttribute("data-theme") === "light";
        for (const m of motes) {
          m.x += m.vx;
          m.y += m.vy;
          m.phase += m.speed;
          if (m.y < -4) {
            m.y = height + 4;
            m.x = Math.random() * width;
          }
          if (m.x < -4) m.x = width + 4;
          if (m.x > width + 4) m.x = -4;
          const alpha = (0.14 + 0.24 * (0.5 + 0.5 * Math.sin(m.phase))) * (isLight ? 0.65 : 1);
          ctx.fillStyle = isLight ? `rgba(19,22,30,${alpha.toFixed(3)})` : `rgba(${m.color},${alpha.toFixed(3)})`;
          ctx.beginPath();
          ctx.arc(m.x, m.y, m.r, 0, Math.PI * 2);
          ctx.fill();
        }
        rafId = window.requestAnimationFrame(draw);
      }

      function start() {
        if (!rafId && visible && !document.hidden && !reducedMotion.matches) {
          rafId = window.requestAnimationFrame(draw);
        }
      }

      function stop() {
        if (rafId) {
          window.cancelAnimationFrame(rafId);
          rafId = 0;
        }
      }

      resize();
      start();

      window.addEventListener("resize", resize, { passive: true });
      document.addEventListener("visibilitychange", () => (document.hidden ? stop() : start()));
      if ("IntersectionObserver" in window) {
        const io = new IntersectionObserver(
          (entries) => {
            visible = entries.some((e) => e.isIntersecting);
            visible ? start() : stop();
          },
          { threshold: 0.01 }
        );
        io.observe(hero);
      }
      if (reducedMotion.addEventListener) {
        reducedMotion.addEventListener("change", (e) => (e.matches ? (stop(), ctx.clearRect(0, 0, width, height)) : start()));
      }
    }
  }

  /* ------------------------------------------------------------------
     5. Progressive local 3D BEACN badge (local Draco decoder, no CDN)
     ------------------------------------------------------------------ */
  const stage = document.getElementById("beacon-stage");
  const poster = document.getElementById("beacon-poster");
  const caption = document.getElementById("beacon-caption");

  function webglOK() {
    try {
      const c = document.createElement("canvas");
      return !!(window.WebGL2RenderingContext && c.getContext("webgl2")) || !!(c.getContext("webgl") || c.getContext("experimental-webgl"));
    } catch (_) {
      return false;
    }
  }

  if (stage && caption) {
    const READY_MSG = "Drag to turn the beacon and see the engraving";
    const originalCaption = caption.textContent;
    const ask = document.createElement("button");
    const openLabel = "View in 3D · 7.5\u00a0MB";
    const assetBase = stage.getAttribute("data-asset-base") || "./";
    let loadSeq = 0;

    function assetUrl(rel) {
      return new URL(rel, new URL(assetBase, document.baseURI)).href;
    }

    function showFallback(msg) {
      if (poster) poster.hidden = false;
      const mv = stage.querySelector("model-viewer");
      if (mv) mv.remove();
      ask.textContent = openLabel;
      ask.setAttribute("aria-expanded", "false");
      stage.parentElement.classList.remove("is-active");
      stage.parentElement.classList.toggle("has-error", msg !== originalCaption);
      caption.textContent = msg;
    }

    function loadBeacon() {
      const seq = ++loadSeq;
      let settled = false;
      caption.textContent = "Loading 3D beacon…";

      const watchdog = window.setTimeout(() => {
        if (!settled && seq === loadSeq) {
          caption.textContent = "3D beacon is still loading — showing still";
        }
      }, 30000);

      function mountViewer() {
        if (seq !== loadSeq) return;
        const mv = document.createElement("model-viewer");
        mv.setAttribute("src", assetUrl("beacn-20260904.glb"));
        mv.setAttribute("poster", assetUrl("beacon-poster-20260904.webp"));
        mv.setAttribute("alt", "Interactive 3D BEACN hex lighthouse mark — drag to orbit");
        mv.setAttribute("camera-controls", "");
        mv.setAttribute("disable-zoom", "");
        mv.setAttribute("environment-image", "neutral");
        mv.setAttribute("tone-mapping", "neutral");
        mv.setAttribute("exposure", "1.2");
        mv.setAttribute("shadow-intensity", "1");
        mv.setAttribute("shadow-softness", "0.9");
        mv.setAttribute("touch-action", "pan-y");
        mv.setAttribute("interaction-prompt", "none");
        mv.setAttribute("camera-orbit", "0deg 90deg 118%");

        mv.addEventListener("progress", (e) => {
          if (settled || seq !== loadSeq) return;
          const pct = Math.round((e.detail && e.detail.totalProgress ? e.detail.totalProgress : 0) * 100);
          if (pct > 0 && pct < 100) caption.textContent = `Loading 3D beacon… ${pct}%`;
        });

        mv.addEventListener("load", () => {
          if (seq !== loadSeq) return;
          settled = true;
          window.clearTimeout(watchdog);
          if (poster) poster.hidden = true;
          caption.textContent = READY_MSG;
        });

        mv.addEventListener("error", (e) => {
          if (seq !== loadSeq) return;
          settled = true;
          window.clearTimeout(watchdog);
          const lost = e.detail && e.detail.type === "webglcontextlost";
          showFallback(lost ? "3D context paused — showing still" : "3D unavailable · showing still");
        });

        stage.appendChild(mv);
      }

      if (window.customElements && window.customElements.get("model-viewer")) {
        mountViewer();
        return;
      }

      /* Configure local Draco decoder BEFORE importing model-viewer (no CDN). */
      window.ModelViewerElement = { dracoDecoderLocation: assetUrl("draco/") };
      const script = document.createElement("script");
      script.type = "module";
      script.src = assetUrl("model-viewer.min.js");
      script.onload = mountViewer;
      script.onerror = () => {
        if (seq !== loadSeq) return;
        settled = true;
        window.clearTimeout(watchdog);
        showFallback("3D unavailable · showing still");
      };
      document.head.appendChild(script);
    }

    // The badge is optional. Avoid downloading the model on an ordinary visit.
    if (webglOK()) {
      ask.type = "button";
      ask.className = "beacon-ask";
      ask.textContent = openLabel;
      ask.setAttribute("aria-controls", stage.id);
      ask.setAttribute("aria-expanded", "false");
      ask.addEventListener("click", () => {
        if (ask.getAttribute("aria-expanded") === "true") {
          loadSeq++;
          showFallback(originalCaption);
          return;
        }
        ask.setAttribute("aria-expanded", "true");
        ask.textContent = "Close 3D view";
        stage.parentElement.classList.remove("has-error");
        stage.parentElement.classList.add("is-active");
        loadBeacon();
      });
      stage.insertAdjacentElement("afterend", ask);
    }
  }
})();
