/* Historias que Habitan · comportamiento compartido de inicio y categoría (prototipo). */
const WHATSAPP = '573015278569'; // +57 301 527 8569 (Políticas HqH v0.5, 15/12/2026)
const anuncio = document.getElementById('anuncio');
window.anunciar = t => { anuncio.textContent = ''; requestAnimationFrame(() => anuncio.textContent = t); };
window.track = (event, datos) => (window.dataLayer = window.dataLayer || []).push({ event, ...datos });

/* Menú: el foco entra al abrir, Esc lo cierra y el foco vuelve al botón (comportamiento nativo de dialog) */
const menu = document.getElementById('menu');
document.addEventListener('click', e => {
  if (e.target.closest('[data-abrir-menu]')) { menu.showModal(); return; }
  const panel = e.target.closest('dialog.panel');
  if (panel && (e.target === panel || e.target.closest('[data-cerrar]'))) return panel.close();
  const wa = e.target.closest('[data-wa]');
  if (wa) { e.preventDefault(); return window.open(`https://wa.me/${WHATSAPP}?text=${encodeURIComponent('Buen día. Tengo una pregunta sobre Historias que Habitan.')}`, '_blank', 'noopener'); }
  const proto = e.target.closest('[data-proto]');
  if (proto) { e.preventDefault(); anunciar('Prototipo: esta página todavía no existe.'); const a = document.getElementById('aviso-proto'); a.hidden = false; clearTimeout(a.t); a.t = setTimeout(() => a.hidden = true, 3500); }
});
document.querySelector('.buscar')?.addEventListener('submit', e => { e.preventDefault(); const q = e.target.elements.q.value.trim(); location.href = 'buscar.html' + (q ? '?q=' + encodeURIComponent(q) : ''); });

/* La pieza que se toca es la que viaja a la ficha */
document.addEventListener('click', e => {
  const a = e.target.closest('.tarjeta a[href$=".html"]'); if (!a) return;
  document.querySelectorAll('.arte').forEach(x => x.style.viewTransitionName = '');
  const arte = a.querySelector('.arte'); if (arte) arte.style.viewTransitionName = 'pieza';
});

/* El contador del carrito, la cuenta y los favoritos de la cabecera: ver SITIO_JS en herramientas/sitio.py */

/* Aviso de cookies (15/12/2026, Políticas HqH v0.5): «Solo necesarias», «Configurar» y «Aceptar todas» pesan lo mismo; nada viene
   aceptado y cerrar no cuenta como aceptar. «hqh-cookies» guarda: necesarias, medicion, publicidad o todas.
   window.hqhCookies.abrir() lo vuelve a mostrar con el panel abierto y la elección guardada (botón «Cambiar mi elección» de la política). */
try {
  const aviso = document.getElementById('cookies');
  if (aviso) {
    const panel = aviso.querySelector('#cookies-panel'), conf = aviso.querySelector('[data-cookies-configurar]');
    const casilla = n => panel?.querySelector(`[name="${n}"]`);
    const leer = () => { try { return localStorage.getItem('hqh-cookies'); } catch (e) { return null; } };
    const guardar = v => {
      try { localStorage.setItem('hqh-cookies', v); } catch (e) {}
      aviso.hidden = true; if (panel) panel.hidden = true; conf?.setAttribute('aria-expanded', 'false');
      anunciar({ necesarias: 'Solo tecnologías necesarias', todas: 'Medición y publicidad aceptadas', medicion: 'Medición aceptada, publicidad no', publicidad: 'Publicidad aceptada, medición no' }[v]);
      document.dispatchEvent(new CustomEvent('hqh-cookies', { detail: v }));
    };
    const abrirPanel = () => {
      const v = leer();
      if (casilla('medicion')) casilla('medicion').checked = v === 'todas' || v === 'medicion';
      if (casilla('publicidad')) casilla('publicidad').checked = v === 'todas' || v === 'publicidad';
      panel.hidden = false; conf.setAttribute('aria-expanded', 'true'); casilla('medicion')?.focus();
    };
    if (!leer()) aviso.hidden = false;
    aviso.addEventListener('click', e => {
      const b = e.target.closest('[data-cookies]');
      if (b) return guardar(b.dataset.cookies);
      if (e.target.closest('[data-cookies-configurar]')) return panel.hidden ? abrirPanel() : (panel.hidden = true, conf.setAttribute('aria-expanded', 'false'));
      if (e.target.closest('[data-cookies-guardar]')) {
        const m = casilla('medicion').checked, p = casilla('publicidad').checked;
        guardar(m && p ? 'todas' : m ? 'medicion' : p ? 'publicidad' : 'necesarias');
      }
    });
    window.hqhCookies = { leer, abrir() { aviso.hidden = false; if (panel && conf) abrirPanel(); else aviso.querySelector('button')?.focus(); } };
  }
} catch (e) {}
