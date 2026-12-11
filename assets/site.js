(() => {
  const header = document.querySelector('.site-header');
  const button = header.querySelector('.menu-button');
  const nav = header.querySelector('nav');
  const compact = matchMedia('(max-width: 52rem)');

  function closeMenu() {
    button.setAttribute('aria-expanded', 'false');
    nav.hidden = compact.matches;
  }

  function fitMenu() {
    const wasInNav = nav.contains(document.activeElement);
    button.hidden = !compact.matches;
    closeMenu();
    if (compact.matches && wasInNav) button.focus();
  }

  button.addEventListener('click', () => {
    nav.hidden = !nav.hidden;
    button.setAttribute('aria-expanded', String(!nav.hidden));
  });
  header.addEventListener('keydown', event => {
    if (event.key === 'Escape' && compact.matches && !nav.hidden) {
      closeMenu();
      button.focus();
    }
  });
  header.addEventListener('focusout', event => {
    if (event.relatedTarget && !header.contains(event.relatedTarget)) closeMenu();
  });
  document.addEventListener('pointerdown', event => {
    if (!header.contains(event.target)) closeMenu();
  });
  compact.addEventListener('change', fitMenu);
  fitMenu();
  document.getElementById('year').textContent = new Date().getFullYear();
})();
