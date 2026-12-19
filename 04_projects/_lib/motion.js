/**
 * EquityPoint Shared Motion Primitives Library (`04_projects/_lib/motion.js`)
 *
 * Built around a single seekable GSAP master timeline so `window.renderAt(t)`
 * is 100% deterministic at any FPS (30fps `--draft` proxy or 60fps final).
 *
 * Usage in project `index.html`:
 *   <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
 *   <script src="/04_projects/_lib/motion.js"></script>
 *   <script>
 *     const studio = window.EquityMotion.createStudioTimeline(totalDuration);
 *     studio.punchIn('#hero-clip', 0.0, { duration: 0.45, fromScale: 1.0, toScale: 1.12 });
 *     studio.springPop('#stat-card', 1.2);
 *     studio.mountRenderHook(); // sets window.renderAt(t) and window.__sceneReady = true
 *   </script>
 */
(function (global) {
  'use strict';

  function requireGsap() {
    if (!global.gsap) {
      throw new Error('EquityMotion requires GSAP 3 loaded on window.gsap.');
    }
    return global.gsap;
  }

  function createStudioTimeline(totalDuration) {
    const gsap = requireGsap();
    const tl = gsap.timeline({ paused: true, defaults: { overwrite: 'auto' } });
    const visualEvents = [];

    function recordEvent(at, name, target) {
      visualEvents.push({ at: Number(at), name, target: String(target) });
    }

    /** 1. punchIn: Snappy scale punch toward focal subject (great for hooks & proof reveals). */
    function punchIn(target, at, opts) {
      const o = Object.assign({ duration: 0.42, fromScale: 1.0, toScale: 1.12, ease: 'power3.out' }, opts);
      recordEvent(at, 'punchIn', target);
      tl.fromTo(target, { scale: o.fromScale }, { scale: o.toScale, duration: o.duration, ease: o.ease }, at);
      return api;
    }

    /** 2. whipSlide: Fast directional slide with crisp deceleration for beat transitions. */
    function whipSlide(target, at, opts) {
      const o = Object.assign({ duration: 0.34, fromX: 1120, fromY: 0, ease: 'power4.out' }, opts);
      recordEvent(at, 'whipSlide', target);
      tl.fromTo(
        target,
        { x: o.fromX, y: o.fromY, autoAlpha: 0.9 },
        { x: 0, y: 0, autoAlpha: 1, duration: o.duration, ease: o.ease },
        at
      );
      return api;
    }

    /** 3. springPop: Elastic/overshoot entrance for callouts, badges, and key stat cards. */
    function springPop(target, at, opts) {
      const o = Object.assign({ duration: 0.48, fromScale: 0.72, yOffset: 36, ease: 'back.out(1.8)' }, opts);
      recordEvent(at, 'springPop', target);
      tl.fromTo(
        target,
        { scale: o.fromScale, y: o.yOffset, autoAlpha: 0 },
        { scale: 1, y: 0, autoAlpha: 1, duration: o.duration, ease: o.ease },
        at
      );
      return api;
    }

    /** 4. numberCount: Deterministic animated counter for KPI/cost/star figures. */
    function numberCount(target, at, opts) {
      const o = Object.assign(
        { duration: 0.75, from: 0, to: 100, prefix: '', suffix: '', decimals: 0, ease: 'power2.out' },
        opts
      );
      recordEvent(at, 'numberCount', target);
      const el = typeof target === 'string' ? document.querySelector(target) : target;
      const state = { val: o.from };
      tl.to(
        state,
        {
          val: o.to,
          duration: o.duration,
          ease: o.ease,
          onUpdate: function () {
            if (!el) return;
            const formatted =
              o.decimals > 0
                ? state.val.toFixed(o.decimals)
                : Math.round(state.val).toLocaleString('en-US');
            el.textContent = o.prefix + formatted + o.suffix;
          },
        },
        at
      );
      return api;
    }

    /** 5. cursorFollowPan: Smooth pan/zoom tracking a UI focal region (keep >= 40px word margin). */
    function cursorFollowPan(target, at, opts) {
      const o = Object.assign(
        { duration: 1.6, fromX: 0, toX: -60, fromY: 0, toY: -40, fromScale: 1.04, toScale: 1.14, ease: 'power2.inOut' },
        opts
      );
      recordEvent(at, 'cursorFollowPan', target);
      tl.fromTo(
        target,
        { x: o.fromX, y: o.fromY, scale: o.fromScale },
        { x: o.toX, y: o.toY, scale: o.toScale, duration: o.duration, ease: o.ease },
        at
      );
      return api;
    }

    /** 6. parallaxDrift: Continuous gentle foreground/background depth drift to prevent static holds. */
    function parallaxDrift(target, at, opts) {
      const o = Object.assign({ duration: 2.4, dx: -18, dy: -12, scaleEnd: 1.04, ease: 'none' }, opts);
      recordEvent(at, 'parallaxDrift', target);
      tl.to(target, { x: '+=' + o.dx, y: '+=' + o.dy, scale: o.scaleEnd, duration: o.duration, ease: o.ease }, at);
      return api;
    }

    /** 7. impactShake: Brief micro-shake on dramatic claims or twist moments (0.18-0.25s). */
    function impactShake(target, at, opts) {
      const o = Object.assign({ intensity: 10, duration: 0.22 }, opts);
      recordEvent(at, 'impactShake', target);
      const step = o.duration / 5;
      tl.to(target, { x: -o.intensity, y: o.intensity * 0.4, duration: step, ease: 'power1.inOut' }, at)
        .to(target, { x: o.intensity, y: -o.intensity * 0.4, duration: step, ease: 'power1.inOut' }, at + step)
        .to(target, { x: -o.intensity * 0.5, y: o.intensity * 0.2, duration: step, ease: 'power1.inOut' }, at + step * 2)
        .to(target, { x: o.intensity * 0.25, y: 0, duration: step, ease: 'power1.inOut' }, at + step * 3)
        .to(target, { x: 0, y: 0, duration: step, ease: 'power2.out' }, at + step * 4);
      return api;
    }

    /** 8. highlightSweep: Left-to-right marker highlight reveal (use mix-blend-mode: multiply over ink). */
    function highlightSweep(target, at, opts) {
      const o = Object.assign({ duration: 0.38, ease: 'power2.out' }, opts);
      recordEvent(at, 'highlightSweep', target);
      tl.fromTo(
        target,
        { scaleX: 0, transformOrigin: 'left center' },
        { scaleX: 1, duration: o.duration, ease: o.ease },
        at
      );
      return api;
    }

    /** 9. flashThroughPaper: Subtle warm #F6F1EA paper flash transition (never stark #FFFFFF). */
    function flashThroughPaper(overlayTarget, at, opts) {
      const o = Object.assign({ duration: 0.22, peakOpacity: 0.65 }, opts);
      recordEvent(at, 'flashThroughPaper', overlayTarget);
      const half = o.duration / 2;
      tl.fromTo(overlayTarget, { autoAlpha: 0 }, { autoAlpha: o.peakOpacity, duration: half, ease: 'power2.in' }, at)
        .to(overlayTarget, { autoAlpha: 0, duration: half, ease: 'power2.out' }, at + half);
      return api;
    }

    /** Audit visual-event cadence: warns if any gap exceeds maxGapSec (default 2.5s). */
    function assertVisualEventBudget(maxGapSec) {
      const limit = maxGapSec || 2.5;
      const sorted = visualEvents.slice().sort((a, b) => a.at - b.at);
      const gaps = [];
      let prev = 0;
      for (const ev of sorted) {
        if (ev.at - prev > limit) {
          gaps.push({ from: prev, to: ev.at, gap: Number((ev.at - prev).toFixed(2)) });
        }
        prev = ev.at;
      }
      if (totalDuration && totalDuration - prev > limit) {
        gaps.push({ from: prev, to: totalDuration, gap: Number((totalDuration - prev).toFixed(2)) });
      }
      return { ok: gaps.length === 0, eventCount: sorted.length, gaps };
    }

    /** Mount deterministic Playwright capture hook: window.renderAt(t). */
    function mountRenderHook(onAfterSeek) {
      global.renderAt = function (t) {
        const clamped = totalDuration ? Math.min(Math.max(0, t), totalDuration) : Math.max(0, t);
        tl.time(clamped).pause();
        if (typeof onAfterSeek === 'function') {
          onAfterSeek(clamped);
        }
      };
      global.__sceneReady = true;
      return api;
    }

    const api = {
      tl,
      punchIn,
      whipSlide,
      springPop,
      numberCount,
      cursorFollowPan,
      parallaxDrift,
      impactShake,
      highlightSweep,
      flashThroughPaper,
      assertVisualEventBudget,
      mountRenderHook,
    };
    return api;
  }

  global.EquityMotion = { createStudioTimeline };
})(window);
