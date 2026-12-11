(() => {
  const gallery = document.querySelector('.photo-grid');
  const dialog = document.querySelector('.photo-viewer');
  if (!gallery || typeof dialog.showModal !== 'function') return;

  const links = Array.from(gallery.querySelectorAll('a'));
  const photo = dialog.querySelector('img');
  const counter = dialog.querySelector('output');
  const close = dialog.querySelector('.viewer-close');
  let index = 0;

  function show(next) {
    index = (next + links.length) % links.length;
    const link = links[index];
    photo.alt = link.querySelector('img').alt;
    photo.src = link.href;
    counter.textContent = (index + 1) + ' / ' + links.length;
  }

  gallery.addEventListener('click', event => {
    const link = event.target.closest('a');
    if (!link || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    show(links.indexOf(link));
    dialog.showModal();
    close.focus();
  });
  dialog.querySelector('.viewer-prev').addEventListener('click', () => show(index - 1));
  dialog.querySelector('.viewer-next').addEventListener('click', () => show(index + 1));
  close.addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      show(index + (event.key === 'ArrowRight' ? 1 : -1));
    }
  });
  dialog.addEventListener('close', () => {
    photo.removeAttribute('src');
    links[index].focus({ preventScroll: true });
  });
})();
