/* Sitio (tema de Shopify): menú, WhatsApp, carrito de la cabecera, favoritos, boletín del pie y galerías con flechas.
   Viene de prototipos/base.js y herramientas/sitio.py (SITIO_JS, FLECHAS_JS). Lo que el prototipo simulaba lo hace ahora Shopify:
   la sesión (cuenta de cliente), el carrito (API del carrito), el boletín (formulario de clientes) y el aviso de cookies
   (Configuración → Privacidad del cliente). */
(() => {
  const A = window.hqhAjustes || {};
  const anuncio = document.getElementById('anuncio');
  window.anunciar = t => { if (!anuncio) return; anuncio.textContent = ''; requestAnimationFrame(() => anuncio.textContent = t); };
  window.track = (event, datos) => (window.dataLayer = window.dataLayer || []).push({ event, ...datos });

  /* Menú: el foco entra al abrir, Esc lo cierra y el foco vuelve al botón (comportamiento nativo de dialog) */
  const menu = document.getElementById('menu');
  document.addEventListener('click', e => {
    if (e.target.closest('[data-abrir-menu]') && menu) { menu.showModal(); return; }
    const panel = e.target.closest('dialog.panel');
    if (panel && (e.target === panel || e.target.closest('[data-cerrar]'))) return panel.close();
    const wa = e.target.closest('[data-wa]');
    if (wa) { e.preventDefault(); return window.open(`https://wa.me/${A.whatsapp}?text=${encodeURIComponent('Buen día. Tengo una pregunta sobre Historias que Habitan.')}`, '_blank', 'noopener'); }
  });
  document.addEventListener('click', e => { if (e.target.closest('[data-buscar]')) setTimeout(() => document.getElementById('q')?.focus(), 60); });

  /* La pieza que se toca es la que viaja a la ficha */
  document.addEventListener('click', e => {
    const a = e.target.closest('.tarjeta a'); if (!a) return;
    document.querySelectorAll('.arte').forEach(x => x.style.viewTransitionName = '');
    const arte = a.querySelector('.arte'); if (arte) arte.style.viewTransitionName = 'pieza';
  });

  /* Aviso de cookies: el de Shopify. El botón «Cambiar mi elección» de la política de cookies lo vuelve a abrir */
  window.hqhCookies = { abrir() { if (window.privacyBanner && window.privacyBanner.showPreferences) window.privacyBanner.showPreferences(); } };

  const leer = (k, d) => { try { const v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } };
  const guardar = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const decir = t => window.anunciar(t);
  const evento = (e, x) => (window.dataLayer = window.dataLayer || []).push({ event: e, ...x });

  /* Carrito: el número de piezas, en la cabecera de todas las páginas */
  function pintarCarrito() {
    const n = hqhCarrito.piezas(hqhCarrito.leer());
    document.querySelectorAll('[data-contador]').forEach(a => {
      a.setAttribute('aria-label', `Carrito, ${n} ${n === 1 ? 'pieza' : 'piezas'}`);
      let c = a.querySelector('.contador');
      if (!c) { c = document.createElement('span'); c.className = 'contador'; c.setAttribute('aria-hidden', 'true'); a.append(c); }
      c.hidden = !n; c.textContent = n;
    });
  }

  /* Favoritos y avisos de llegada: se guardan en este navegador [POR CONFIRMAR: app de favoritos para guardarlos en la cuenta] */
  const FAV = 'hqh-favoritos';
  const favs = () => leer(FAV, []), avisos = () => leer('hqh-avisos', []);
  const urlDe = b => (b.dataset.fav === 'auto' ? location.pathname : b.dataset.fav);
  const nombreDe = b => b.dataset.nombre || document.querySelector('h1')?.textContent.trim() || 'La pieza';
  function pintarFavoritos() {
    const urls = favs().map(x => x.url);
    document.querySelectorAll('[data-fav]').forEach(b => {
      const on = urls.includes(urlDe(b)), nombre = nombreDe(b), txt = b.querySelector('.fav-txt');
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      if (txt) txt.textContent = on ? 'Guardada en favoritos' : 'Guardar en favoritos';
      else b.setAttribute('aria-label', `Guardar ${nombre} en favoritos`);
    });
    const n = favs().length + avisos().length;
    document.querySelectorAll('[data-favoritos]').forEach(a => {
      a.setAttribute('aria-label', n ? `Favoritos, ${n} ${n === 1 ? 'guardada' : 'guardadas'}` : 'Favoritos');
      let c = a.querySelector('.contador');
      if (!c) { c = document.createElement('span'); c.className = 'contador'; c.setAttribute('aria-hidden', 'true'); a.append(c); }
      c.hidden = !n; c.textContent = n;
    });
    document.dispatchEvent(new CustomEvent('hqh:favoritos'));
  }
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-fav]'); if (!b) return;
    e.preventDefault(); e.stopPropagation();
    const url = urlDe(b), nombre = nombreDe(b), ya = favs().some(x => x.url === url);
    guardar(FAV, ya ? favs().filter(x => x.url !== url) : favs().concat({ url, nombre, fecha: Date.now() }));
    pintarFavoritos();
    decir(ya ? `${nombre} salió de sus favoritos.` : `${nombre} quedó guardada en sus favoritos.`);
    evento(ya ? 'favorito_quitar' : 'favorito_agregar', { pieza: nombre });
  });
  window.hqhSitio = { favs, avisos, guardarAvisos: v => guardar('hqh-avisos', v), pintarFavoritos, pintarCarrito };
  document.addEventListener('hqh:carrito', pintarCarrito);
  addEventListener('storage', e => { if (e.key === FAV || e.key === 'hqh-avisos') pintarFavoritos(); });
  pintarCarrito(); pintarFavoritos();

  /* El contador del carrito da un saltito al agregar; con «reducir movimiento» no salta */
  const quieto = matchMedia('(prefers-reduced-motion: reduce)');
  document.addEventListener('hqh:carrito', () => {
    if (quieto.matches) return;
    document.querySelectorAll('.contador:not([hidden])').forEach(c => {
      if (!c.animate || c.getAnimations().some(a => a.playState === 'running')) return;
      c.animate([{ scale: '1', easing: 'cubic-bezier(0.23, 1, 0.32, 1)' }, { scale: '1.2', easing: 'cubic-bezier(0.77, 0, 0.175, 1)' }, { scale: '1' }], { duration: 300 });
    });
  });

  /* Boletín del pie: mismas reglas del modal de bienvenida; si los datos están bien, el formulario de clientes de Shopify lo guarda */
  const f = document.querySelector('form[data-boletin]');
  if (!f) return;
  const ventana = document.getElementById('suscribirse'), ok = ventana && ventana.querySelector('.pf-ok');
  const $ = id => document.getElementById(id);
  if (f.querySelector('[data-boletin-ok]') || leer('hqh-bienvenida', {}).suscrito) {
    if (f.querySelector('[data-boletin-ok]')) guardar('hqh-bienvenida', { suscrito: true, fecha: Date.now() });
    f.hidden = true; ok.hidden = false;
    ok.querySelector('.pf-ok-d').textContent = 'Le avisamos sobre precios especiales y nuestros nuevos productos. Gracias.';
  }
  if (ventana) document.addEventListener('click', e => {
    if (e.target.closest('[data-abrir-suscribir]')) { ventana.showModal(); (f.hidden ? ok : $('pf-correo')).focus(); return; }
    if (e.target.closest('[data-cerrar-suscribir]')) return ventana.close();
    if (e.target === ventana) {
      const r = ventana.getBoundingClientRect();
      if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) ventana.close();
    }
  });
  if (f.querySelector('.errores-form') && ventana) ventana.showModal();
  function marcar(id, m) {
    const caja = $('pf-e-' + id), campo = $('pf-' + id);
    caja.replaceChildren();
    if (m) { const p = document.createElement('p'); p.className = 'pf-error'; p.textContent = m; caja.append(p); }
    if (campo && campo.type !== 'checkbox') campo.setAttribute('aria-invalid', m ? 'true' : 'false');
  }
  f.addEventListener('change', e => { if (/^pf-novedades-/.test(e.target.id)) { marcar('datos', ''); marcar(e.target.id.endsWith('correo') ? 'correo' : 'celular', ''); } });
  f.addEventListener('submit', e => {
    const correo = $('pf-correo').value.trim(), cel = $('pf-celular').value.replace(/\D/g, '').replace(/^57(?=3\d{9}$)/, '');
    const cC = $('pf-novedades-correo').checked, cW = $('pf-novedades-wa').checked;
    const fallas = [
      ['correo', !correo ? 'Escriba su correo para avisarle.' : /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(correo) ? '' : 'Revise el correo: le falta la @ o el dominio.'],
      ['celular', !cW ? '' : !cel ? 'Escriba su celular: diez dígitos que empiecen por 3.' : /^3\d{9}$/.test(cel) ? '' : 'Escriba un celular de diez dígitos que empiece por 3. Ejemplo: 300 123 4567.'],
      ['datos', cC || cW ? '' : 'Marque cómo quiere recibir las novedades: por correo, por WhatsApp o por los dos.'],
    ];
    fallas.forEach(([id, m]) => marcar(id, m));
    const primera = fallas.find(([, m]) => m);
    if (primera) { e.preventDefault(); return $('pf-' + (primera[0] === 'datos' ? 'novedades-correo' : primera[0])).focus(); }
    // El correo es obligatorio en Shopify: es la cuenta del suscriptor. El celular viaja solo si autorizó WhatsApp.
    $('pf-celular').value = cW ? '+57' + cel : '';
    if (!cW) $('pf-celular').disabled = true;
    f.querySelector('[data-etiquetas]').value = ['boletin', cW && 'whatsapp', 'pie'].filter(Boolean).join(',');
    evento('suscripcion_boletin', { lugar: 'pie' });
  });
})();

/* Galerías que se deslizan de lado: herramientas/sitio.py · FLECHAS_JS */
__FLECHAS_JS__
