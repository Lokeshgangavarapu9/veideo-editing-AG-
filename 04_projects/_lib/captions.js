/**
 * EquityPoint Dynamic Caption Paging Library (`04_projects/_lib/captions.js`)
 *
 * Ports `@remotion/captions` token-paging logic (`combineTokensWithinMilliseconds`
 * and `breakOnSilenceAfterMilliseconds`) for crisp 1-3 word, 72-96px bold
 * center-lower captions with active-word highlight and automatic suppression
 * when matching visible on-screen headline/quote text.
 *
 * Usage:
 *   const pages = window.EquityCaptions.buildCaptionPages(wordTimings, {
 *     combineTokensWithinMilliseconds: 950,
 *     breakOnSilenceAfterMilliseconds: 260,
 *     maxWordsPerPage: 3
 *   });
 *   // Inside window.renderAt(t):
 *   window.EquityCaptions.renderCaptionAt('#caption-layer', pages, t, activeOnScreenText);
 */
(function (global) {
  'use strict';

  function normalizeText(str) {
    return String(str || '')
      .toLowerCase()
      .replace(/[^a-z0-9\s]/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }

  /**
   * Group word tokens into punchy 1-3 word pages using time-window and silence breaks.
   * Accepts tokens as `{ word, start, end }` (seconds) or `{ text, startMs, endMs }` (ms).
   */
  function buildCaptionPages(rawTokens, opts) {
    const o = Object.assign(
      {
        combineTokensWithinMilliseconds: 950,
        breakOnSilenceAfterMilliseconds: 260,
        maxWordsPerPage: 3,
        maxCharsPerPage: 22,
      },
      opts
    );

    const tokens = (rawTokens || []).map(function (tok) {
      const text = (tok.word != null ? tok.word : tok.text || '').trim();
      const startMs = tok.startMs != null ? Number(tok.startMs) : Math.round(Number(tok.start || 0) * 1000);
      const endMs = tok.endMs != null ? Number(tok.endMs) : Math.round(Number(tok.end || 0) * 1000);
      return { text, startMs, endMs };
    }).filter(function (t) { return t.text.length > 0; });

    const pages = [];
    let current = null;

    for (let i = 0; i < tokens.length; i++) {
      const tok = tokens[i];
      if (!current) {
        current = { startMs: tok.startMs, endMs: tok.endMs, tokens: [tok] };
        continue;
      }

      const prevTok = current.tokens[current.tokens.length - 1];
      const silenceGap = tok.startMs - prevTok.endMs;
      const pageSpan = tok.endMs - current.startMs;
      const nextTextLen = current.tokens.map(function (x) { return x.text; }).join(' ').length + 1 + tok.text.length;
      const prevEndsSentence = /[.!?—]$/.test(prevTok.text);

      const shouldBreak =
        current.tokens.length >= o.maxWordsPerPage ||
        nextTextLen > o.maxCharsPerPage ||
        silenceGap >= o.breakOnSilenceAfterMilliseconds ||
        pageSpan > o.combineTokensWithinMilliseconds ||
        prevEndsSentence;

      if (shouldBreak) {
        pages.push(finalizePage(current));
        current = { startMs: tok.startMs, endMs: tok.endMs, tokens: [tok] };
      } else {
        current.tokens.push(tok);
        current.endMs = Math.max(current.endMs, tok.endMs);
      }
    }

    if (current) {
      pages.push(finalizePage(current));
    }
    return pages;
  }

  function finalizePage(page) {
    return {
      startMs: page.startMs,
      endMs: page.endMs,
      text: page.tokens.map(function (t) { return t.text; }).join(' '),
      tokens: page.tokens,
    };
  }

  /**
   * Suppress captions when the spoken page duplicates an already-visible
   * on-screen headline, quote, or stat card (>= 65% word overlap).
   */
  function shouldSuppressCaption(pageText, activeOnScreenText) {
    const normPage = normalizeText(pageText);
    const normScreen = normalizeText(activeOnScreenText);
    if (!normPage || !normScreen) return false;
    if (normScreen.indexOf(normPage) !== -1) return true;

    const pageWords = normPage.split(' ').filter(Boolean);
    const screenSet = new Set(normScreen.split(' ').filter(Boolean));
    if (pageWords.length === 0) return false;

    let overlap = 0;
    for (let i = 0; i < pageWords.length; i++) {
      if (screenSet.has(pageWords[i])) overlap++;
    }
    return overlap / pageWords.length >= 0.65;
  }

  /**
   * Render the active caption page into `container` at timestamp `tSec`.
   * Default styling enforces 78px bold text inside safe zones (bottom >= 24.5%, sides >= 9%).
   */
  function renderCaptionAt(container, pages, tSec, activeOnScreenText, opts) {
    const el = typeof container === 'string' ? document.querySelector(container) : container;
    if (!el) return;

    const o = Object.assign(
      {
        activeColor: '#D9480F',
        baseColor: '#111111',
        pillBg: 'rgba(246, 241, 234, 0.92)',
        emphasisWords: [],
      },
      opts
    );

    const tMs = Math.round(Number(tSec) * 1000);
    const page = pages.find(function (p) { return tMs >= p.startMs && tMs <= p.endMs; });

    if (!page || shouldSuppressCaption(page.text, activeOnScreenText)) {
      el.innerHTML = '';
      el.style.opacity = '0';
      return;
    }

    const emphSet = new Set((o.emphasisWords || []).map(normalizeText));
    const html = page.tokens
      .map(function (tok) {
        const isActive = tMs >= tok.startMs && tMs <= tok.endMs;
        const isEmphasis = emphSet.has(normalizeText(tok.text));
        const color = isActive || isEmphasis ? o.activeColor : o.baseColor;
        const transform = isActive ? 'scale(1.06)' : 'scale(1)';
        return (
          '<span style="display:inline-block;margin:0 10px;color:' +
          color +
          ';transform:' +
          transform +
          ';">' +
          tok.text.replace(/</g, '&lt;').replace(/>/g, '&gt;') +
          '</span>'
        );
      })
      .join('');

    el.style.opacity = '1';
    el.innerHTML =
      '<div style="display:inline-block;padding:12px 26px;border-radius:18px;background:' +
      o.pillBg +
      ';font-size:78px;font-weight:900;line-height:1.08;letter-spacing:-0.02em;text-align:center;">' +
      html +
      '</div>';
  }

  global.EquityCaptions = {
    buildCaptionPages: buildCaptionPages,
    shouldSuppressCaption: shouldSuppressCaption,
    renderCaptionAt: renderCaptionAt,
  };
})(window);
