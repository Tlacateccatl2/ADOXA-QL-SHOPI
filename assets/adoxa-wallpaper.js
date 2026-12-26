/**
 * Adoxa — Free Lockscreen Wallpaper Generator (1179x2556 Retina PNG)
 * Renders clock-safe architectural Life-in-Weeks lockscreen wallpapers (Dark Gallery,
 * Light Archival, and Time-Budget Sleep & Screens) and pairs seamlessly with native
 * Shopify customer newsletter signup (zero paid apps).
 */
(function () {
  const STORAGE_KEY = 'adoxa_wp_state_v1';

  const STYLES = {
    dark: {
      bg: '#0D1014',
      title: '#F2F1EE',
      decade: '#7F8894',
      footer: '#A9B1BC',
      lived: '#EFECE6',
      current: '#E0822D',
      futureMid: '#1C5B35',
      futureLate: '#6977D6',
      futureFinal: '#C85A32',
      hollowStroke: '#46505C',
    },
    light: {
      bg: '#F8F7F4',
      title: '#141414',
      decade: '#747069',
      footer: '#47443E',
      lived: '#141414',
      current: '#C2593F',
      futureMid: '#C7C1B8',
      futureLate: '#5E68B8',
      futureFinal: '#B84C27',
      hollowStroke: '#B6B0A4',
    },
    timebudget: {
      bg: '#0D1014',
      title: '#F2F1EE',
      decade: '#7F8894',
      footer: '#A9B1BC',
      lived: '#3A424D',
      current: '#E0822D',
      freeStroke: '#EFECE6',
      screen: '#C85A32',
      sleep: '#5E68B8',
    },
  };

  function calcWeeksLived(dobIso) {
    if (!dobIso) return null;
    const parts = dobIso.split('-').map(Number);
    if (parts.length !== 3 || parts.some(Number.isNaN)) return null;
    const dobUtc = Date.UTC(parts[0], parts[1] - 1, parts[2]);
    const now = new Date();
    const todayUtc = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate());
    return Math.max(0, Math.floor((todayUtc - dobUtc) / 86400000 / 7));
  }

  function drawRoundedRect(ctx, x, y, w, h, r, strokeOnly) {
    ctx.beginPath();
    if (typeof ctx.roundRect === 'function') {
      ctx.roundRect(x, y, w, h, r);
    } else {
      ctx.rect(x, y, w, h);
    }
    if (strokeOnly) {
      ctx.stroke();
    } else {
      ctx.fill();
    }
  }

  function drawTracked(ctx, text, x, y, track, align) {
    const chars = Array.from(text);
    const widths = chars.map((c) => ctx.measureText(c).width);
    const total = widths.reduce((a, b) => a + b, 0) + track * Math.max(0, chars.length - 1);
    let cx = align === 'center' ? x - total / 2 : align === 'right' ? x - total : x;
    for (let i = 0; i < chars.length; i++) {
      ctx.fillText(chars[i], cx, y);
      cx += widths[i] + track;
    }
  }

  function renderWallpaper(canvas, cfg) {
    if (!canvas) return { lived: 0, remaining: 4160, freeAwake: 2080 };
    const ctx = canvas.getContext('2d');
    if (!ctx) return { lived: 0, remaining: 4160, freeAwake: 2080 };

    const W = canvas.width;
    const H = canvas.height;
    const pal = STYLES[cfg.style] || STYLES.dark;
    const years = cfg.years === 90 ? 90 : 80;
    const cols = 52;
    const total = years * cols;
    const lived = Math.min(total, Math.max(0, cfg.weeksLived || 0));
    const remaining = Math.max(0, total - lived);

    // Time-Budget split: 8h/day Sleep (33.3%) + 4h/day Screens (16.7%) -> 50% Free Awake
    const sleepWeeks = Math.round(remaining * (8 / 24));
    const screenWeeks = Math.round(remaining * (4 / 24));
    const freeAwake = Math.max(0, remaining - sleepWeeks - screenWeeks);

    ctx.fillStyle = pal.bg;
    ctx.fillRect(0, 0, W, H);

    // Top safe margin clears iOS/Android lockscreen clock cleanly (y ~ 26% of height)
    const headerY = Math.round(H * 0.255);
    ctx.fillStyle = pal.title;
    ctx.font = '600 26px Inter, -apple-system, BlinkMacSystemFont, sans-serif';
    ctx.textBaseline = 'middle';
    const headline = cfg.style === 'timebudget' ? 'TIME BUDGET · IN WEEKS' : 'A LIFE IN WEEKS';
    drawTracked(ctx, headline, W / 2, headerY, 6, 'center');

    const gridTop = Math.round(H * 0.285);
    const gridBottom = Math.round(H * 0.878);
    const availH = gridBottom - gridTop;
    const availW = W * 0.82;
    const decadeBreaks = Math.ceil(years / 10) - 1;
    const gapR = 0.28;
    const decGapR = 0.92;
    const wUnits = cols + (cols - 1) * gapR;
    const hUnits = years + (years - 1 - decadeBreaks) * gapR + decadeBreaks * decGapR;

    const cell = Math.min(availW / wUnits, availH / hUnits);
    const gap = cell * gapR;
    const decGap = cell * decGapR;
    const rad = Math.max(1.2, cell * 0.16);
    const gridW = wUnits * cell;
    const gridH = hUnits * cell;
    const startX = (W - gridW) / 2;
    const startY = gridTop + (availH - gridH) / 2;

    const midEnd = Math.floor(years * 0.65 * cols);
    const lateEnd = Math.floor(years * 0.86 * cols);
    const screenStart = total - sleepWeeks - screenWeeks;
    const sleepStart = total - sleepWeeks;

    ctx.font = '500 14px Inter, -apple-system, BlinkMacSystemFont, sans-serif';
    ctx.textBaseline = 'middle';

    let curY = startY;
    for (let r = 0; r < years; r++) {
      if (r > 0) curY += r % 10 === 0 ? decGap : gap;
      if (r % 10 === 0) {
        ctx.fillStyle = pal.decade;
        const lbl = String(r);
        ctx.fillText(lbl, startX - ctx.measureText(lbl).width - 10, curY + cell / 2);
      }

      for (let c = 0; c < cols; c++) {
        const idx = r * cols + c;
        const x = startX + c * (cell + gap);

        if (cfg.style === 'timebudget') {
          if (idx < lived) {
            ctx.fillStyle = pal.lived;
            drawRoundedRect(ctx, x, curY, cell, cell, rad, false);
          } else if (idx === lived) {
            ctx.fillStyle = pal.current;
            drawRoundedRect(ctx, x, curY, cell, cell, rad, false);
          } else if (idx >= sleepStart) {
            ctx.fillStyle = pal.sleep;
            drawRoundedRect(ctx, x, curY, cell, cell, rad, false);
          } else if (idx >= screenStart) {
            ctx.fillStyle = pal.screen;
            drawRoundedRect(ctx, x, curY, cell, cell, rad, false);
          } else {
            ctx.strokeStyle = pal.freeStroke;
            ctx.lineWidth = Math.max(1.1, cell * 0.12);
            drawRoundedRect(ctx, x + 0.6, curY + 0.6, cell - 1.2, cell - 1.2, rad, true);
          }
        } else {
          if (idx < lived) {
            ctx.fillStyle = pal.lived;
          } else if (idx === lived) {
            ctx.fillStyle = pal.current;
          } else if (idx < midEnd) {
            ctx.fillStyle = pal.futureMid;
          } else if (idx < lateEnd) {
            ctx.fillStyle = pal.futureLate;
          } else {
            ctx.fillStyle = pal.futureFinal;
          }
          drawRoundedRect(ctx, x, curY, cell, cell, rad, false);
        }
      }
      curY += cell;
    }

    // Time-Budget compact legend just below grid
    if (cfg.style === 'timebudget') {
      const legY = Math.round(H * 0.896);
      ctx.font = '600 16px Inter, -apple-system, BlinkMacSystemFont, sans-serif';
      ctx.fillStyle = pal.footer;
      const legText = `FREE AWAKE: ${freeAwake.toLocaleString()} WKS  ·  SCREENS: ${screenWeeks.toLocaleString()}  ·  SLEEP: ${sleepWeeks.toLocaleString()}`;
      drawTracked(ctx, legText, W / 2, legY, 1.4, 'center');
    }

    // Clean architectural footer above bottom home indicator
    const footY = Math.round(H * 0.928);
    ctx.fillStyle = pal.footer;
    ctx.font = '600 18px Inter, -apple-system, BlinkMacSystemFont, sans-serif';
    const yearStr = cfg.dob ? cfg.dob.slice(0, 4) : 'YYYY';
    const subClean = cfg.subtitle ? cfg.subtitle.trim().toUpperCase() : '';
    const leftText = subClean ? `BORN ${yearStr} · ${subClean}` : `BORN ${yearStr} · ${remaining.toLocaleString()} WKS LEFT`;
    drawTracked(ctx, leftText, startX, footY, 2.4, 'left');
    drawTracked(ctx, 'ADOXA.APP', startX + gridW, footY, 3, 'right');

    return { lived, remaining, freeAwake };
  }

  function triggerPngDownload(canvas, cfg) {
    if (!canvas) return;
    const yearStr = cfg.dob ? cfg.dob.slice(0, 4) : 'life';
    const filename = `adoxa-weeks-${yearStr}-${cfg.style}.png`;
    const link = document.createElement('a');
    link.download = filename;
    link.href = canvas.toDataURL('image/png');
    document.body.appendChild(link);
    link.click();
    link.remove();
  }

  function initWallpaper(root) {
    if (!root || root.dataset.adoxaWpInit === 'true') return;
    root.dataset.adoxaWpInit = 'true';

    const dobInput = root.querySelector('[data-wp-dob]');
    const dobErr = root.querySelector('[data-wp-dob-error]');
    const styleInputs = root.querySelectorAll('[data-wp-style]');
    const spanInputs = root.querySelectorAll('[data-wp-span]');
    const subInput = root.querySelector('[data-wp-subtitle]');
    const emailInput = root.querySelector('[data-wp-email]');
    const emailErr = root.querySelector('[data-wp-email-error]');
    const form = root.querySelector('.adoxa-wallpaper__form');
    const postedEl = root.querySelector('[data-wp-posted="true"]');
    const dlBtn = root.querySelector('[data-wp-download-btn]');
    const statusEl = root.querySelector('[data-wp-status]');
    const canvas = root.querySelector('[data-wp-canvas]');
    const statMain = root.querySelector('[data-wp-stat-main]');
    const statSub = root.querySelector('[data-wp-stat-sub]');
    const phoneClock = root.querySelector('.adoxa-phone-mockup__clock');

    const i18n = {
      weeksLived: root.dataset.i18nWeeksLived || 'weeks lived',
      weeksLeft: root.dataset.i18nWeeksLeft || 'ahead',
      freeAwake: root.dataset.i18nFreeAwake || 'truly free awake weeks left',
      downloaded: root.dataset.i18nDownloaded || 'Wallpaper downloaded! Set it as your lockscreen.',
    };

    // Restore persisted selections after Shopify form POST redirect
    try {
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || 'null');
      if (saved) {
        if (saved.dob && dobInput) dobInput.value = saved.dob;
        if (saved.subtitle && subInput) subInput.value = saved.subtitle;
        if (saved.style) {
          styleInputs.forEach((i) => {
            i.checked = i.value === saved.style;
          });
        }
        if (saved.years) {
          spanInputs.forEach((i) => {
            i.checked = Number(i.value) === Number(saved.years);
          });
        }
      }
    } catch (_) {
      // Ignore storage errors in private browsing
    }

    function getState() {
      let style = 'dark';
      styleInputs.forEach((i) => {
        if (i.checked) style = i.value;
      });
      let years = 80;
      spanInputs.forEach((i) => {
        if (i.checked) years = Number(i.value) === 90 ? 90 : 80;
      });
      const dob = dobInput ? dobInput.value.trim() : '';
      const subtitle = subInput ? subInput.value.trim() : '';
      return { dob, style, years, subtitle, weeksLived: calcWeeksLived(dob) };
    }

    function persistState(cfg) {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify({
          dob: cfg.dob,
          style: cfg.style,
          years: cfg.years,
          subtitle: cfg.subtitle,
        }));
      } catch (_) {}
    }

    function update() {
      const cfg = getState();
      const stats = renderWallpaper(canvas, cfg);
      if (phoneClock) {
        phoneClock.classList.toggle('is-light', cfg.style === 'light');
      }
      if (statMain) {
        if (cfg.style === 'timebudget') {
          statMain.textContent = `${stats.freeAwake.toLocaleString()} ${i18n.freeAwake}`;
        } else {
          statMain.textContent = `${stats.lived.toLocaleString()} ${i18n.weeksLived} · ${stats.remaining.toLocaleString()} ${i18n.weeksLeft}`;
        }
      }
      if (statSub && cfg.style === 'timebudget') {
        statSub.dataset.orig = statSub.dataset.orig || statSub.textContent;
      }
      persistState(cfg);
    }

    if (dobInput) {
      const now = new Date();
      const tzIso = new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
      dobInput.setAttribute('max', tzIso);
      dobInput.addEventListener('input', () => {
        if (dobErr) dobErr.hidden = true;
        update();
      });
      dobInput.addEventListener('change', update);
    }
    styleInputs.forEach((i) => i.addEventListener('change', update));
    spanInputs.forEach((i) => i.addEventListener('change', update));
    if (subInput) subInput.addEventListener('input', update);

    if (form && !postedEl) {
      form.addEventListener('submit', (event) => {
        const cfg = getState();
        if (!cfg.dob || cfg.weeksLived === null) {
          event.preventDefault();
          if (dobErr) dobErr.hidden = false;
          if (dobInput) dobInput.focus();
          return;
        }
        const emailVal = emailInput ? emailInput.value.trim() : '';
        if (!emailVal || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailVal)) {
          event.preventDefault();
          if (emailErr) emailErr.hidden = false;
          if (emailInput) emailInput.focus();
          return;
        }
        if (emailErr) emailErr.hidden = true;
        persistState(cfg);
        // Trigger immediate PNG download while native Shopify customer form posts cleanly
        triggerPngDownload(canvas, cfg);
      });
    }

    if (dlBtn) {
      dlBtn.addEventListener('click', () => {
        const cfg = getState();
        triggerPngDownload(canvas, cfg);
        if (statusEl) {
          statusEl.textContent = i18n.downloaded;
          statusEl.hidden = false;
        }
      });
    }

    update();
  }

  function initAll(scope) {
    (scope || document).querySelectorAll('[data-adoxa-wallpaper]').forEach(initWallpaper);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => initAll(document));
  } else {
    initAll(document);
  }
  document.addEventListener('shopify:section:load', (e) => initAll(e.target));
})();
