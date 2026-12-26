/**
 * Adoxa — Mobile Sticky Quick-Buy Bar Controller
 * Appears ONLY on mobile viewports once native Buy Buttons scroll out of view.
 * Always delegates to the native Shopify <product-form> submit button to preserve
 * Gelato variant IDs and Personalized Line Item Property validation.
 */
(function () {
  function initStickyBuy(bar) {
    if (!bar || bar.dataset.adoxaStickyInit === 'true') return;
    bar.dataset.adoxaStickyInit = 'true';

    const sectionId = bar.dataset.sectionId;
    const formId = bar.dataset.formId;
    const ctaBtn = bar.querySelector('[data-adoxa-sticky-cta]');
    const priceEl = bar.querySelector('[data-adoxa-sticky-price]');

    function getNativeSubmit() {
      return (
        document.getElementById(`ProductSubmitButton-${sectionId}`) ||
        (formId ? document.querySelector(`#${CSS.escape(formId)} [type="submit"]`) : null)
      );
    }

    function syncFromDom() {
      const priceWrap = document.getElementById(`price-${sectionId}`);
      if (priceWrap && priceEl) {
        const activePrice =
          priceWrap.querySelector('.price__sale .price-item--sale') ||
          priceWrap.querySelector('.price-item--regular');
        if (activePrice && activePrice.textContent.trim()) {
          priceEl.textContent = activePrice.textContent.trim();
        }
      }

      const nativeSubmit = getNativeSubmit();
      if (nativeSubmit && ctaBtn) {
        ctaBtn.disabled = nativeSubmit.disabled;
      }
    }

    const nativeSubmit = getNativeSubmit();
    const buyArea = nativeSubmit
      ? nativeSubmit.closest('.product-form__buttons') || nativeSubmit
      : null;

    let rafPending = false;

    function updateVisibility() {
      rafPending = false;
      const cartOpen = document.querySelector('cart-drawer.active') !== null;
      const passedBuyButtons = buyArea ? buyArea.getBoundingClientRect().bottom < 0 : false;
      const shouldShow = passedBuyButtons && !cartOpen;
      bar.classList.toggle('is-visible', shouldShow);
      bar.setAttribute('aria-hidden', shouldShow ? 'false' : 'true');
    }

    function scheduleVisibility() {
      if (rafPending) return;
      rafPending = true;
      window.requestAnimationFrame(updateVisibility);
    }

    if (buyArea) {
      window.addEventListener('scroll', scheduleVisibility, { passive: true });
      window.addEventListener('resize', scheduleVisibility, { passive: true });
      if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver(scheduleVisibility, { threshold: [0, 0.05] });
        observer.observe(buyArea);
      }
      updateVisibility();
    }

    const priceWrap = document.getElementById(`price-${sectionId}`);
    if (priceWrap && 'MutationObserver' in window) {
      const priceObserver = new MutationObserver(syncFromDom);
      priceObserver.observe(priceWrap, { childList: true, subtree: true, characterData: true });
    }

    const cartDrawer = document.querySelector('cart-drawer');
    if (cartDrawer && 'MutationObserver' in window) {
      const cartObserver = new MutationObserver(updateVisibility);
      cartObserver.observe(cartDrawer, { attributes: true, attributeFilter: ['class'] });
    }

    if (ctaBtn) {
      ctaBtn.addEventListener('click', () => {
        const dobInput = document.querySelector('[data-adoxa-dob]');
        if (dobInput && !dobInput.value.trim()) {
          dobInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
          setTimeout(() => dobInput.focus({ preventScroll: true }), 260);
          const submitBtn = getNativeSubmit();
          if (submitBtn) submitBtn.click();
          return;
        }
        const submitBtn = getNativeSubmit();
        if (submitBtn && !submitBtn.disabled) {
          submitBtn.click();
        }
      });
    }

    syncFromDom();
  }

  function initAll(root) {
    (root || document).querySelectorAll('[data-adoxa-sticky-buy]').forEach(initStickyBuy);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => initAll(document));
  } else {
    initAll(document);
  }

  document.addEventListener('shopify:section:load', (e) => initAll(e.target));
})();
