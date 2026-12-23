/**
 * EquityPoint Shared Motion Primitives Library v2.0 (`04_projects/_lib/motion.js`)
 *
 * Unified 2.5D Studio Motion Engine built around a single seekable GSAP master timeline
 * so `window.renderAt(t)` is 100% deterministic at 30fps (`--draft`) or 60fps (final).
 *
 * Includes v2.0 Route-1 Studio Primitives:
 *   - cardStackIn, shatterBreak, cameraPan, zoomToHighlight, drawConnector, staggerBullets
 * Plus preserved v1 primitives for backward compatibility.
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

    /** v2.0: cardStackIn — Stacked floating studio cards with depth, shadow, and subtle rotation. */
    function cardStackIn(target, at, opts) {
      const o = Object.assign(
        { duration: 0.44, fromY: 160, fromScale: 0.9, toScale: 1.0, rotation: 0, ease: 'power3.out' },
        opts
      );
      recordEvent(at, 'cardStackIn', target);
      tl.fromTo(
        target,
        { y: o.fromY, scale: o.fromScale, rotation: o.rotation + 2, autoAlpha: 0 },
        { y: 0, scale: o.toScale, rotation: o.rotation, autoAlpha: 1, duration: o.duration, ease: o.ease },
        at
      );
      return api;
    }

    /** v2.0: shatterBreak — High-impact fracture/burst exit for hook turns and reveals. */
    function shatterBreak(target, at, opts) {
      const o = Object.assign({ duration: 0.36, scaleOut: 1.18, rotation: -4, ease: 'power4.in' }, opts);
      recordEvent(at, 'shatterBreak', target);
      tl.to(
        target,
        { scale: o.scaleOut, rotation: o.rotation, autoAlpha: 0, filter: 'blur(6px)', duration: o.duration, ease: o.ease },
        at
      );
      return api;
    }

    /** v2.0: cameraPan — Smooth directional 2.5D studio canvas pan between scenes. */
    function cameraPan(outTarget, inTarget, at, opts) {
      const o = Object.assign({ duration: 0.42, direction: 'left', distance: 1120, ease: 'power3.inOut' }, opts);
      recordEvent(at, 'cameraPan', String(outTarget) + '->' + String(inTarget));
      const sign = o.direction === 'right' ? 1 : -1;
      if (outTarget) {
        tl.to(outTarget, { x: sign * o.distance, autoAlpha: 0, duration: o.duration, ease: o.ease }, at);
      }
      if (inTarget) {
        tl.fromTo(
          inTarget,
          { x: -sign * o.distance, autoAlpha: 0.4 },
          { x: 0, autoAlpha: 1, duration: o.duration, ease: o.ease },
          at
        );
      }
      return api;
    }

    /** v2.0: zoomToHighlight — Punch zoom into a focal proof region + crisp highlight reveal. */
    function zoomToHighlight(target, at, opts) {
      const o = Object.assign(
        { duration: 0.55, toScale: 1.32, toX: 0, toY: 0, ease: 'power3.out', highlightTarget: null },
        opts
      );
      recordEvent(at, 'zoomToHighlight', target);
      tl.to(target, { scale: o.toScale, x: o.toX, y: o.toY, duration: o.duration, ease: o.ease }, at);
      if (o.highlightTarget) {
        tl.fromTo(
          o.highlightTarget,
          { scaleX: 0, transformOrigin: 'left center', autoAlpha: 0.9 },
          { scaleX: 1, autoAlpha: 1, duration: 0.32, ease: 'power2.out' },
          at + 0.14
        );
      }
      return api;
    }

    /** v2.0: drawConnector — Animated SVG stroke reveal for stepped/dashed concept diagrams. */
    function drawConnector(pathSelector, at, opts) {
      const o = Object.assign({ duration: 0.55, ease: 'power2.out' }, opts);
      recordEvent(at, 'drawConnector', pathSelector);
      const el = typeof pathSelector === 'string' ? document.querySelector(pathSelector) : pathSelector;
      if (el && typeof el.getTotalLength === 'function') {
        const len = el.getTotalLength();
        tl.fromTo(
          el,
          { strokeDasharray: len, strokeDashoffset: len, autoAlpha: 1 },
          { strokeDashoffset: 0, duration: o.duration, ease: o.ease },
          at
        );
      }
      return api;
    }

    /** v2.0: staggerBullets — Crisp sequential ✦ bullet reveal synced to voice cadence. */
    function staggerBullets(selector, at, opts) {
      const o = Object.assign({ duration: 0.34, stagger: 0.24, yOffset: 24, ease: 'power3.out' }, opts);
      recordEvent(at, 'staggerBullets', selector);
      tl.fromTo(
        selector,
        { y: o.yOffset, autoAlpha: 0 },
        { y: 0, autoAlpha: 1, duration: o.duration, stagger: o.stagger, ease: o.ease },
        at
      );
      return api;
    }

    /** 1. punchIn: Snappy scale punch toward focal subject. */
    function punchIn(target, at, opts) {
      const o = Object.assign({ duration: 0.42, fromScale: 1.0, toScale: 1.12, ease: 'power3.out' }, opts);
      recordEvent(at, 'punchIn', target);
      tl.fromTo(target, { scale: o.fromScale }, { scale: o.toScale, duration: o.duration, ease: o.ease }, at);
      return api;
    }

    /** 2. whipSlide: Fast directional slide with crisp deceleration. */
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

    /** 3. springPop: Elastic/overshoot entrance for icons and hero cards. */
    function springPop(target, at, opts) {
      const o = Object.assign({ duration: 0.46, fromScale: 0.72, yOffset: 32, ease: 'back.out(1.7)' }, opts);
      recordEvent(at, 'springPop', target);
      tl.fromTo(
        target,
        { scale: o.fromScale, y: o.yOffset, autoAlpha: 0 },
        { scale: 1, y: 0, autoAlpha: 1, duration: o.duration, ease: o.ease },
        at
      );
      return api;
    }

    /** 4. numberCount: Deterministic animated counter for single-focus hero metrics. */
    function numberCount(target, at, opts) {
      const o = Object.assign(
        { duration: 0.7, from: 0, to: 100, prefix: '', suffix: '', decimals: 0, ease: 'power2.out' },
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

    /** 5. cursorFollowPan: Smooth pan/zoom tracking a UI focal region. */
    function cursorFollowPan(target, at, opts) {
      const o = Object.assign(
        { duration: 1.5, fromX: 0, toX: -60, fromY: 0, toY: -40, fromScale: 1.04, toScale: 1.14, ease: 'power2.inOut' },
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

    /** 6. parallaxDrift: Continuous gentle depth drift to prevent static holds. */
    function parallaxDrift(target, at, opts) {
      const o = Object.assign({ duration: 2.2, dx: -14, dy: -10, scaleEnd: 1.03, ease: 'none' }, opts);
      recordEvent(at, 'parallaxDrift', target);
      tl.to(target, { x: '+=' + o.dx, y: '+=' + o.dy, scale: o.scaleEnd, duration: o.duration, ease: o.ease }, at);
      return api;
    }

    /** 7. impactShake: Brief micro-shake on dramatic turns (0.18-0.24s). */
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

    /** 8. highlightSweep: Left-to-right marker highlight reveal. */
    function highlightSweep(target, at, opts) {
      const o = Object.assign({ duration: 0.36, ease: 'power2.out' }, opts);
      recordEvent(at, 'highlightSweep', target);
      tl.fromTo(
        target,
        { scaleX: 0, transformOrigin: 'left center' },
        { scaleX: 1, duration: o.duration, ease: o.ease },
        at
      );
      return api;
    }

    /** 9. flashThroughPaper: Subtle studio transition flash. */
    function flashThroughPaper(overlayTarget, at, opts) {
      const o = Object.assign({ duration: 0.2, peakOpacity: 0.6 }, opts);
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
      cardStackIn,
      shatterBreak,
      cameraPan,
      zoomToHighlight,
      drawConnector,
      staggerBullets,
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
