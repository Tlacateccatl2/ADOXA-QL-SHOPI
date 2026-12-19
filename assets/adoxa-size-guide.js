/**
 * Adoxa — Accessible Size & Framing Guide Dialog Controller
 */
(function () {
  if (window.__adoxaSizeGuideBound) return;
  window.__adoxaSizeGuideBound = true;

  document.addEventListener('click', (event) => {
    const target = event.target instanceof Element ? event.target : null;
    if (!target) return;

    const opener = target.closest('[data-adoxa-open-modal]');
    if (opener) {
      const dialogId = opener.getAttribute('data-adoxa-open-modal');
      const dialog = dialogId ? document.getElementById(dialogId) : null;
      if (dialog) {
        if (typeof dialog.showModal === 'function') {
          dialog.showModal();
        } else {
          dialog.setAttribute('open', '');
        }
      }
      return;
    }

    const closer = target.closest('[data-adoxa-close-modal]');
    if (closer) {
      const dialog = closer.closest('dialog[data-adoxa-size-dialog]');
      if (dialog) {
        if (typeof dialog.close === 'function') {
          dialog.close();
        } else {
          dialog.removeAttribute('open');
        }
      }
      return;
    }

    // Close when clicking the native <dialog> backdrop directly
    if (target.matches('dialog[data-adoxa-size-dialog]')) {
      if (typeof target.close === 'function') {
        target.close();
      } else {
        target.removeAttribute('open');
      }
    }
  });
})();
