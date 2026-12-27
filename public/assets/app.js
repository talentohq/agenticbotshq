(() => {
  const timers = new WeakMap();
  let lastMessage = '';

  function legacyCopy(text) {
    const previousFocus = document.activeElement;
    const field = Object.assign(document.createElement('textarea'), { value: text });
    field.setAttribute('readonly', '');
    field.style.cssText = 'position:fixed;inset-block-start:0;opacity:0';
    document.body.append(field);
    field.select();
    try {
      return document.execCommand('copy');
    } finally {
      field.remove();
      previousFocus?.focus({ preventScroll: true });
    }
  }

  function report(button, ok) {
    const tip = button.nextElementSibling;
    if (!tip) return;
    clearTimeout(timers.get(button));
    button.removeAttribute('data-copied');
    button.removeAttribute('data-failed');
    let message = ok
      ? (button.dataset.copiedLabel || 'Copied')
      : (button.dataset.failedLabel || 'Copy failed');
    if (message === lastMessage) message += '\u00A0';
    lastMessage = message;
    tip.textContent = '';
    void button.offsetWidth;
    button.setAttribute(ok ? 'data-copied' : 'data-failed', '');
    requestAnimationFrame(() => { tip.textContent = message; });
    timers.set(button, setTimeout(() => {
      button.removeAttribute('data-copied');
      button.removeAttribute('data-failed');
      tip.textContent = '';
    }, 2000));
  }

  async function copy(button, target) {
    const text = target.matches('input, textarea')
      ? target.value
      : target.innerText.trim();
    if (!text) return;
    try {
      await navigator.clipboard.writeText(text);
      report(button, true);
    } catch {
      report(button, legacyCopy(text));
    }
  }

  if ('CommandEvent' in window) {
    document.addEventListener('command', (event) => {
      if (event.command === '--copy') copy(event.source, event.target);
    }, true);
  } else {
    document.addEventListener('click', (event) => {
      if (event.defaultPrevented) return;
      const button = event.target.closest('button[command="--copy"]');
      if (!button) return;
      const target = document.getElementById(button.getAttribute('commandfor'));
      if (target) copy(button, target);
    });
  }

  // Responsive navigation popover sync
  const menu = document.getElementById('site-menu');
  if (menu) {
    const wideQuery = window.matchMedia('(min-width: 961px)');
    const syncMenu = () => {
      if (wideQuery.matches) {
        menu.removeAttribute('popover');
      } else {
        menu.setAttribute('popover', 'auto');
      }
    };
    syncMenu();
    wideQuery.addEventListener('change', syncMenu);
    menu.addEventListener('click', (event) => {
      const link = event.target.closest('a[href^="#"]');
      if (!link || wideQuery.matches) return;
      if (typeof menu.hidePopover === 'function' && menu.matches(':popover-open')) {
        menu.hidePopover();
      }
    });
  }

  // Monthly / yearly billing fallback for browsers without :has()
  const pricingSection = document.querySelector('.pricing');
  if (pricingSection) {
    pricingSection.addEventListener('change', (event) => {
      const input = event.target;
      if (input.name === 'billing') {
        pricingSection.classList.toggle('is-yearly', input.value === 'yearly');
      }
    });
  }
})();
