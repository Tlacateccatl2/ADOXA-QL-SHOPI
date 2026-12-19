/**
 * Adoxa — A Life in Weeks | Native Line Item Property Validation & Live Preview
 * Works with Dawn's <product-form> Add to Cart AND Shopify Buy It Now buttons
 * without altering native variant IDs, SKU mapping, or Checkout behavior.
 */
(function () {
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

    function getCheckedValue(inputs, fallback) {
      for (const input of inputs) {
        if (input.checked) return input.value;
      }
      return fallback;
    }

    function updatePreview() {
      const year = dobInput && dobInput.value ? dobInput.value.slice(0, 4) : 'YYYY';
      const subtitle = subtitleInput && subtitleInput.value.trim()
        ? subtitleInput.value.trim().toUpperCase()
        : '';
      const title = titleInput && titleInput.value.trim()
        ? titleInput.value.trim().toUpperCase()
        : 'A LIFE IN WEEKS';
      const theme = getCheckedValue(themeInputs, 'Dark Gallery');
      const span = getCheckedValue(spanInputs, '80 Years');

      if (previewCode) {
        previewCode.textContent = subtitle ? `BORN ${year} · ${subtitle}` : `BORN ${year}`;
      }
      if (previewMeta) {
        previewMeta.textContent = `${title} — ${theme} · ${span}`;
      }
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
        showDobError('Please select a birth date so we can calculate your exact weeks.');
        dobInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
        dobInput.focus({ preventScroll: true });
        return false;
      }

      const minDate = dobInput.getAttribute('min') || '1920-01-01';
      const maxDate = getTodayIso();

      if (raw < minDate || raw > maxDate) {
        showDobError(`Please enter a birth date between ${minDate.slice(0, 4)} and today.`);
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
