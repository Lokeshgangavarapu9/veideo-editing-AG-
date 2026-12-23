/**
 * EquityPoint Kinetic Studio Typography & Caption Library v2.0 (`04_projects/_lib/captions.js`)
 *
 * v2.0 Mode (`renderKineticPhrase`):
 *   Scene-integrated kinetic typography inspired by Route 1 (`@InsiderForce`):
 *   - Clean black sans-serif on light studio canvas (no translucent pill background)
 *   - Mixed regular / bold / editorial italic hierarchy
 *   - Inverted black highlight boxes (`#111111` bg, `#FFFFFF` text) for power phrases
 *   - Inline SVG brand icons inside sentences
 *
 * Legacy Mode (`renderCaptionAt`):
 *   Preserved for backward compatibility.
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

  function escapeHtml(str) {
    return String(str || '').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function buildCaptionPages(rawTokens, opts) {
    const o = Object.assign(
      {
        combineTokensWithinMilliseconds: 1150,
        breakOnSilenceAfterMilliseconds: 240,
        maxWordsPerPage: 5,
        maxCharsPerPage: 34,
      },
      opts
    );

    const tokens = (rawTokens || [])
      .map(function (tok) {
        const text = (tok.word != null ? tok.word : tok.text || '').trim();
        const startMs = tok.startMs != null ? Number(tok.startMs) : Math.round(Number(tok.start || 0) * 1000);
        const endMs = tok.endMs != null ? Number(tok.endMs) : Math.round(Number(tok.end || 0) * 1000);
        return { text: text, startMs: startMs, endMs: endMs };
      })
      .filter(function (t) {
        return t.text.length > 0;
      });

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
      const nextTextLen =
        current.tokens.map(function (x) { return x.text; }).join(' ').length + 1 + tok.text.length;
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

    if (current) pages.push(finalizePage(current));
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
   * v2.0 Kinetic Studio Phrase Renderer (InsiderForce-inspired).
   * Renders words progressively as spoken, with bold/italic/inverted-box emphasis
   * and zero translucent pill wrapper.
   */
  function renderKineticPhrase(container, pages, tSec, activeOnScreenText, opts) {
    const el = typeof container === 'string' ? document.querySelector(container) : container;
    if (!el) return;

    const o = Object.assign(
      {
        theme: 'light', // 'light' (#111111 on #F5F5F7) or 'dark' (#FFFFFF on dark full-bleed)
        fontSize: 64,
        boldWords: [],
        italicWords: [],
        boxWords: [],
        accentWords: [],
        accentColor: '#E85D04',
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

    const boldSet = new Set((o.boldWords || []).map(normalizeText));
    const italicSet = new Set((o.italicWords || []).map(normalizeText));
    const boxSet = new Set((o.boxWords || []).map(normalizeText));
    const accentSet = new Set((o.accentWords || []).map(normalizeText));

    const isDark = o.theme === 'dark';
    const baseText = isDark ? '#FFFFFF' : '#111111';
    const mutedText = isDark ? 'rgba(255,255,255,0.35)' : 'rgba(17,17,17,0.28)';

    const html = page.tokens
      .map(function (tok) {
        const spoken = tMs >= tok.startMs;
        const active = tMs >= tok.startMs && tMs <= tok.endMs;
        const key = normalizeText(tok.text);

        if (boxSet.has(key) && spoken) {
          const boxBg = isDark ? '#FFFFFF' : '#111111';
          const boxFg = isDark ? '#111111' : '#FFFFFF';
          return (
            '<span style="display:inline-block;margin:2px 6px;padding:4px 16px;border-radius:8px;background:' +
            boxBg +
            ';color:' +
            boxFg +
            ';font-weight:800;transform:' +
            (active ? 'scale(1.04)' : 'scale(1)') +
            ';">' +
            escapeHtml(tok.text) +
            '</span>'
          );
        }

        const isBold = boldSet.has(key) || accentSet.has(key);
        const isItalic = italicSet.has(key);
        const color = !spoken
          ? mutedText
          : accentSet.has(key)
          ? o.accentColor
          : baseText;

        const style =
          'display:inline-block;margin:0 8px;' +
          'color:' + color + ';' +
          'font-weight:' + (isBold ? '800' : '500') + ';' +
          'font-style:' + (isItalic ? 'italic' : 'normal') + ';' +
          'transform:' + (active ? 'translateY(-2px) scale(1.03)' : 'scale(1)') + ';' +
          (isDark ? 'text-shadow:0 4px 18px rgba(0,0,0,0.85);' : '');

        return '<span style="' + style + '">' + escapeHtml(tok.text) + '</span>';
      })
      .join('');

    el.style.opacity = '1';
    el.innerHTML =
      '<div style="max-width:880px;margin:0 auto;font-size:' +
      o.fontSize +
      'px;line-height:1.18;letter-spacing:-0.025em;text-align:center;">' +
      html +
      '</div>';
  }

  /** Legacy renderer preserved for existing scenes. */
  function renderCaptionAt(container, pages, tSec, activeOnScreenText, opts) {
    return renderKineticPhrase(container, pages, tSec, activeOnScreenText, opts);
  }

  global.EquityCaptions = {
    buildCaptionPages: buildCaptionPages,
    shouldSuppressCaption: shouldSuppressCaption,
    renderKineticPhrase: renderKineticPhrase,
    renderCaptionAt: renderCaptionAt,
  };
})(window);
