/**
 * Adoxa — A Life in Weeks | Native Line Item Property Validation & Live 1:1 Poster Grid Preview
 * Works with Dawn's <product-form> Add to Cart AND Shopify Buy It Now buttons
 * without altering native variant IDs, SKU mapping, or Checkout behavior.
 */
(function () {
  // Exact 1:1 color parity with generate_adoxa_poster.py (print-ready vector generator)
  const POSTER_THEMES = {
    'Dark Gallery': {
      bg: '#0D1014',
      title: '#F2F1EE',
      decade: '#838B96',
      footer: '#A9B1BC',
      blank: '#353E49',
      lived: '#EFECE6',
      current: '#E0822D',
      futureMid: '#17522E',
      futureLate: '#6977D6',
      futureFinal: '#C85A32',
    },
    'Light Archival': {
      bg: '#FFFFFF',
      title: '#141414',
      decade: '#747069',
      footer: '#47443E',
      blank: '#D6D0C6',
      lived: '#141414',
      current: '#C96A4B',
      futureMid: '#C7C1B8',
      futureLate: '#5E68B8',
      futureFinal: '#B84C27',
    },
  };

  function drawRoundedRect(ctx, x, y, w, h, r) {
    if (typeof ctx.roundRect === 'function') {
      ctx.beginPath();
      ctx.roundRect(x, y, w, h, r);
      ctx.fill();
      return;
    }
    const rad = Math.min(r, w / 2, h / 2);
    ctx.beginPath();
    ctx.moveTo(x + rad, y);
    ctx.lineTo(x + w - rad, y);
    ctx.quadraticCurveTo(x + w, y, x + w, y + rad);
    ctx.lineTo(x + w, y + h - rad);
    ctx.quadraticCurveTo(x + w, y + h, x + w - rad, y + h);
    ctx.lineTo(x + rad, y + h);
    ctx.quadraticCurveTo(x, y + h, x, y + h - rad);
    ctx.lineTo(x, y + rad);
    ctx.quadraticCurveTo(x, y, x + rad, y);
    ctx.closePath();
    ctx.fill();
  }

  function drawTrackedText(ctx, text, x, y, trackingPx, align) {
    const chars = Array.from(text);
    const widths = chars.map((ch) => ctx.measureText(ch).width);
    const totalW = widths.reduce((sum, w) => sum + w, 0) + trackingPx * Math.max(0, chars.length - 1);
    let curX = align === 'center' ? x - totalW / 2 : align === 'right' ? x - totalW : x;
    for (let i = 0; i < chars.length; i++) {
      ctx.fillText(chars[i], curX, y);
      curX += widths[i] + trackingPx;
    }
  }

  function calcWeeksLived(dobIso) {
    if (!dobIso) return null;
    const parts = dobIso.split('-').map(Number);
    if (parts.length !== 3 || parts.some(Number.isNaN)) return null;
    const dobUtc = Date.UTC(parts[0], parts[1] - 1, parts[2]);
    const now = new Date();
    const todayUtc = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate());
    const diffDays = Math.floor((todayUtc - dobUtc) / 86400000);
    return Math.max(0, Math.floor(diffDays / 7));
  }

  function renderPosterCanvas(canvas, config) {
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const W = canvas.width;
    const H = canvas.height;
    const palette = POSTER_THEMES[config.theme] || POSTER_THEMES['Dark Gallery'];
    const years = config.years === 90 ? 90 : 80;
    const cols = 52;
    const totalWeeks = cols * years;
    const hasDob = config.weeksLived !== null;
    const weeksLived = hasDob ? Math.min(totalWeeks, config.weeksLived) : 0;

    // Poster background
    ctx.fillStyle = palette.bg;
    ctx.fillRect(0, 0, W, H);

    // Subtle paper edge hairline for Light Archival
    if (config.theme === 'Light Archival') {
      ctx.strokeStyle = 'rgba(20, 20, 20, 0.08)';
      ctx.lineWidth = 2;
      ctx.strokeRect(1, 1, W - 2, H - 2);
    }

    // Header title
    const topY = Math.round(H * 0.088);
    ctx.fillStyle = palette.title;
    ctx.font = '600 18px Inter, -apple-system, BlinkMacSystemFont, sans-serif';
    ctx.textBaseline = 'middle';
    drawTrackedText(ctx, (config.title || 'A LIFE IN WEEKS').slice(0, 32), W / 2, topY, 3.6, 'center');

    // Grid geometry (matching generate_adoxa_poster.py proportions & decade spacing)
    const gridTop = H * 0.132;
    const gridBottom = H * 0.892;
    const availH = gridBottom - gridTop;
    const availW = W * 0.78;
    const decadeBreaks = Math.ceil(years / 10) - 1;
    const gapRatio = 0.27;
    const decadeGapRatio = 0.92;
    const wUnits = cols + (cols - 1) * gapRatio;
    const hUnits = years + (years - 1 - decadeBreaks) * gapRatio + decadeBreaks * decadeGapRatio;

    const cell = Math.min(availW / wUnits, availH / hUnits);
    const gap = cell * gapRatio;
    const decadeGap = cell * decadeGapRatio;
    const radius = Math.max(0.5, cell * 0.16);
    const gridW = wUnits * cell;
    const gridH = hUnits * cell;
    const startX = (W - gridW) / 2;
    const startY = gridTop + (availH - gridH) / 2;

    // Option 1 global adult averages (7.25h sleep PNAS 2025, 3.75h phone DataReportal)
    const remainingWeeks = Math.max(0, totalWeeks - weeksLived);
    const sleepWeeks = Math.round(remainingWeeks * (7.25 / 24));
    const phoneWeeks = Math.round(remainingWeeks * (3.75 / 24));
    const freeWeeks = Math.max(0, remainingWeeks - sleepWeeks - phoneWeeks);
    const midEndWeek = weeksLived + freeWeeks;
    const lateEndWeek = midEndWeek + sleepWeeks;

    ctx.font = '500 8.5px Inter, -apple-system, BlinkMacSystemFont, sans-serif';
    ctx.textBaseline = 'middle';

    let curY = startY;
    for (let r = 0; r < years; r++) {
      if (r > 0) {
        curY += r % 10 === 0 ? decadeGap : gap;
      }

      if (r % 10 === 0) {
        ctx.fillStyle = palette.decade;
        const label = String(r);
        const lw = ctx.measureText(label).width;
        ctx.fillText(label, startX - lw - 6, curY + cell / 2);
      }

      for (let c = 0; c < cols; c++) {
        const idx = r * cols + c;
        let fillHex;
        if (!hasDob) {
          // Subtle schematic preview before birth date is picked
          fillHex = idx < cols * 28 ? palette.lived : idx === cols * 28 ? palette.current : palette.blank;
        } else if (idx < weeksLived) {
          fillHex = palette.lived;
        } else if (idx === weeksLived) {
          fillHex = palette.current;
        } else if (idx < midEndWeek) {
          fillHex = palette.futureMid;
        } else if (idx < lateEndWeek) {
          fillHex = palette.futureLate;
        } else {
          fillHex = palette.futureFinal;
        }

        ctx.fillStyle = fillHex;
        drawRoundedRect(ctx, startX + c * (cell + gap), curY, cell, cell, radius);
      }

      curY += cell;
    }

    // Swiss grid-aligned footer caption left & ADOXA.APP brand right
    const footerY = Math.round(H * 0.942);
    ctx.fillStyle = palette.footer;
    ctx.font = '600 10px Inter, -apple-system, BlinkMacSystemFont, sans-serif';
    ctx.textBaseline = 'middle';
    drawTrackedText(ctx, config.captionLeft, startX, footerY, 1.6, 'left');
    drawTrackedText(ctx, 'ADOXA.APP', startX + gridW, footerY, 1.8, 'right');
  }

  function initPersonalizeBox(container) {
    if (!container || container.dataset.adoxaInitialized === 'true') return;
    container.dataset.adoxaInitialized = 'true';

    const formId = container.dataset.formId;
    const dobInput = container.querySelector('[data-adoxa-dob]');
    const dobError = container.querySelector('[data-adoxa-dob-error]');
    const subtitleInput = container.querySelector('[data-adoxa-subtitle]');
    const titleInput = container.querySelector('[data-adoxa-title]');
    const themeInputs = container.querySelectorAll('[data-adoxa-theme]');
    const spanInputs = container.querySelectorAll('[data-adoxa-span]');
    const previewCode = container.querySelector('[data-adoxa-caption-preview]');
    const previewMeta = container.querySelector('[data-adoxa-meta-preview]');
    const previewStats = container.querySelector('[data-adoxa-stats-preview]');
    const canvas = container.querySelector('[data-adoxa-canvas]');

    const i18n = {
      errorRequired:
        container.dataset.i18nErrorRequired ||
        'Please select a birth date so we can calculate your exact weeks.',
      errorRange:
        container.dataset.i18nErrorRange ||
        'Please enter a birth date between 1920 and today.',
      weeksLived: container.dataset.i18nWeeksLived || 'weeks lived',
      weeksAhead: container.dataset.i18nWeeksAhead || 'ahead',
      awaitingDob:
        container.dataset.i18nAwaitingDob ||
        'Select your birth date to preview your exact weeks.',
    };

    function getCheckedValue(inputs, fallback) {
      for (const input of inputs) {
        if (input.checked) return input.value;
      }
      return fallback;
    }

    function updatePreview() {
      const dobRaw = dobInput && dobInput.value ? dobInput.value.trim() : '';
      const year = dobRaw ? dobRaw.slice(0, 4) : 'YYYY';
      const subtitle =
        subtitleInput && subtitleInput.value.trim()
          ? subtitleInput.value.trim().toUpperCase()
          : '';
      const title =
        titleInput && titleInput.value.trim()
          ? titleInput.value.trim().toUpperCase()
          : 'A LIFE IN WEEKS';
      const theme = getCheckedValue(themeInputs, 'Dark Gallery');
      const span = getCheckedValue(spanInputs, '80 Years');
      const years = span.startsWith('90') ? 90 : 80;
      const captionLeft = subtitle ? `BORN ${year} · ${subtitle}` : `BORN ${year}`;

      if (previewCode) {
        previewCode.textContent = captionLeft;
      }
      if (previewMeta) {
        previewMeta.textContent = `${title} — ${theme} · ${span}`;
      }

      const weeksLived = calcWeeksLived(dobRaw);
      const totalWeeks = years * 52;
      if (previewStats) {
        if (weeksLived !== null) {
          const cappedLived = Math.min(totalWeeks, weeksLived);
          const ahead = Math.max(0, totalWeeks - cappedLived);
          previewStats.textContent = `${cappedLived.toLocaleString()} ${i18n.weeksLived} · ${ahead.toLocaleString()} ${i18n.weeksAhead}`;
        } else {
          previewStats.textContent = i18n.awaitingDob;
        }
      }

      renderPosterCanvas(canvas, {
        theme,
        years,
        title,
        captionLeft,
        weeksLived,
      });
    }

    function showDobError(message) {
      if (!dobError || !dobInput) return;
      dobError.textContent = message;
      dobError.hidden = false;
      dobInput.setAttribute('aria-invalid', 'true');
    }

    function clearDobError() {
      if (!dobError || !dobInput) return;
      dobError.hidden = true;
      dobInput.removeAttribute('aria-invalid');
    }

    function getTodayIso() {
      const now = new Date();
      const tzOffsetMs = now.getTimezoneOffset() * 60000;
      return new Date(now.getTime() - tzOffsetMs).toISOString().slice(0, 10);
    }

    if (dobInput) {
      dobInput.setAttribute('max', getTodayIso());
    }

    function validatePersonalization() {
      if (!dobInput) return true;
      const raw = dobInput.value ? dobInput.value.trim() : '';

      if (!raw) {
        showDobError(i18n.errorRequired);
        dobInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
        dobInput.focus({ preventScroll: true });
        return false;
      }

      const minDate = dobInput.getAttribute('min') || '1920-01-01';
      const maxDate = getTodayIso();

      if (raw < minDate || raw > maxDate) {
        showDobError(i18n.errorRange);
        dobInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
        dobInput.focus({ preventScroll: true });
        return false;
      }

      clearDobError();

      if (subtitleInput) {
        subtitleInput.value = subtitleInput.value.trim();
      }
      if (titleInput) {
        titleInput.value = titleInput.value.trim() || 'A LIFE IN WEEKS';
      }

      return true;
    }

    if (dobInput) {
      dobInput.addEventListener('change', () => {
        if (dobInput.value) clearDobError();
        updatePreview();
      });
      dobInput.addEventListener('input', () => {
        if (dobInput.value) clearDobError();
        updatePreview();
      });
    }

    if (subtitleInput) {
      subtitleInput.addEventListener('input', updatePreview);
    }

    if (titleInput) {
      titleInput.addEventListener('input', updatePreview);
    }

    themeInputs.forEach((input) => input.addEventListener('change', updatePreview));
    spanInputs.forEach((input) => input.addEventListener('change', updatePreview));

    const paymentButtonSelector =
      '.shopify-payment-button, .shopify-payment-button__button, shopify-accelerated-checkout, shopify-buy-it-now-button, [data-testid="Checkout-button"]';

    const form = formId ? document.getElementById(formId) : null;
    if (form) {
      // Intercept native Add to Cart submit in capture phase before Dawn's <product-form> handler
      form.addEventListener(
        'submit',
        (event) => {
          if (!validatePersonalization()) {
            event.preventDefault();
            event.stopImmediatePropagation();
          }
        },
        true
      );

      // Guard Shopify Dynamic Checkout (Buy It Now / Shop Pay / Apple Pay) pointer & keyboard triggers
      const guardDynamicCheckout = (event) => {
        const target = event.target instanceof Element ? event.target : null;
        const paymentTrigger = target ? target.closest(paymentButtonSelector) : null;
        if (paymentTrigger && !validatePersonalization()) {
          event.preventDefault();
          event.stopImmediatePropagation();
        }
      };

      form.addEventListener('click', guardDynamicCheckout, true);
      form.addEventListener(
        'keydown',
        (event) => {
          if (event.key === 'Enter' || event.key === ' ') {
            guardDynamicCheckout(event);
          }
        },
        true
      );
    }

    updatePreview();
  }

  function initAll(root) {
    (root || document).querySelectorAll('[data-adoxa-personalize]').forEach(initPersonalizeBox);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => initAll(document));
  } else {
    initAll(document);
  }

  document.addEventListener('shopify:section:load', (event) => {
    initAll(event.target);
  });

  document.addEventListener('product-info:loaded', (event) => {
    initAll(event.target);
  });
})();
