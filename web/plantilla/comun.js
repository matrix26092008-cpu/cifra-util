/* JS común a todas las páginas. Sin red, sin cookies. */
(function () {
  var raiz = document.documentElement;
  var boton = document.getElementById('boton-tema');
  function temaEfectivo() {
    if (raiz.dataset.theme) return raiz.dataset.theme;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  if (boton) {
    boton.addEventListener('click', function () {
      var nuevo = temaEfectivo() === 'dark' ? 'light' : 'dark';
      raiz.dataset.theme = nuevo;
      try { localStorage.setItem('tema', nuevo); } catch (e) { /* modo privado: sin persistencia */ }
      document.dispatchEvent(new CustomEvent('tema-cambiado'));
    });
  }
  // Huecos de anuncio y banner de cookies: solo se muestran si la plantilla los activa.
  document.querySelectorAll('.hueco-anuncio').forEach(function (h) {
    if (h.dataset.activo === 'true') { h.hidden = false; h.removeAttribute('aria-hidden'); }
  });
  var banner = document.getElementById('banner-cookies');
  if (banner && banner.dataset.activo === 'true') {
    banner.hidden = false;
    banner.querySelector('[data-cerrar-banner]').addEventListener('click', function () { banner.hidden = true; });
  }
})();
