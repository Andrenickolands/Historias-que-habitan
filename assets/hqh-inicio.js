/* Generado desde prototipos/inicio.html: guiones propios del inicio */
/* Al volver de una ficha, la pieza regresa a su lugar en la repisa */
addEventListener('pagereveal', e => {
  if (e.viewTransition) { e.viewTransition.ready.catch(() => {}); e.viewTransition.finished.catch(() => {}); }   // si el navegador cancela la transición, no es un error
  const de = window.navigation && navigation.activation && navigation.activation.from;
  if (!e.viewTransition || !de) return;
  const archivo = de.url.split('/').pop().split(/[?#]/)[0];
  if (!/^(pieza-|ficha-|lampara-)/.test(archivo)) return;
  const arte = document.querySelector('.sec-estante .tarjeta a[href="' + archivo + '"] .arte'); if (!arte) return;
  arte.style.viewTransitionName = 'pieza';
  const limpiar = () => arte.style.viewTransitionName = '';
  e.viewTransition.finished.then(limpiar, limpiar);
});
;
// Cada punto se coloca sobre su pieza según cómo se recorte la foto en cada pantalla
function colocar(panel) {
  const svg = panel.querySelector('.dibujo'), m = svg.getScreenCTM(), caja = panel.querySelector('.escena-col').getBoundingClientRect();
  if (!m || !caja.width) return;
  panel.querySelectorAll('.punto').forEach(b => {
    const p = new DOMPoint(+b.dataset.x, +b.dataset.y).matrixTransform(m);
    const x = p.x - caja.left, y = p.y - caja.top;
    b.style.setProperty('--x', x + 'px'); b.style.setProperty('--y', y + 'px');
    b.hidden = x < 22 || y < 22 || x > caja.width - 22 || y > caja.height - 22;  // pieza recortada: sin punto
    const t = document.getElementById(b.getAttribute('aria-controls'));
    if (!t.hidden) ubicar(t, x, y, caja);
  });
}
// La tarjeta se abre al lado del punto que tenga espacio, sin salirse de la foto
function ubicar(t, x, y, caja) {
  const w = t.offsetWidth, h = t.offsetHeight;
  const tx = Math.min(Math.max(x > caja.width / 2 ? x - w + 22 : x - 22, 8), caja.width - w - 8);
  const ty = y + 30 + h < caja.height - 8 ? y + 30 : Math.max(y - 30 - h, 8);
  t.style.setProperty('--tx', tx + 'px'); t.style.setProperty('--ty', ty + 'px');
}
function activar(panel) {
  if (panel.classList.contains('activa')) return;
  cerrarTodas();
  document.querySelectorAll('[data-panel]').forEach(p => {
    const si = p === panel; p.classList.toggle('activa', si);
    p.querySelector('.abrir').setAttribute('aria-expanded', si);
  });
}
function cerrarTodas(salvo) {
  document.querySelectorAll('.punto[aria-expanded=true]').forEach(b => { if (b !== salvo) { b.setAttribute('aria-expanded', 'false'); document.getElementById(b.getAttribute('aria-controls')).hidden = true; } });
}
document.querySelectorAll('[data-panel]').forEach(panel => {
  new ResizeObserver(() => colocar(panel)).observe(panel);
  panel.querySelectorAll('.punto').forEach(b => {
    const t = document.getElementById(b.getAttribute('aria-controls'));
    b.addEventListener('click', () => {
      const abrir = t.hidden; cerrarTodas(b);
      t.hidden = !abrir; b.setAttribute('aria-expanded', abrir);
      if (abrir) colocar(panel);
    });
    const esc = e => { if (e.key === 'Escape' && !t.hidden) { t.hidden = true; b.setAttribute('aria-expanded', 'false'); b.focus(); } };
    b.addEventListener('keydown', esc); t.addEventListener('keydown', esc);
  });
  // Abrir otra colección (escritorio): al pasar el cursor, al llegar con el teclado o al tocarla
  const abrir = panel.querySelector('.abrir');
  panel.addEventListener('pointerenter', e => {
    if (e.pointerType !== 'mouse' || !matchMedia('(min-width: 960px)').matches) return;
    if (document.querySelector('.punto[aria-expanded=true]')) return;  // con una tarjeta abierta, no se mueve nada
    activar(panel);
  });
  abrir.addEventListener('focus', () => activar(panel));
  abrir.addEventListener('click', () => {
    activar(panel);
    // Al elegirla, el foco pasa al título de la colección para seguir con el teclado
    const h = panel.querySelector('.info h3'); h.tabIndex = -1; h.focus({ preventScroll: true });
  });
});
document.addEventListener('click', e => { if (!e.target.closest('.punto, .tarjeta-punto')) cerrarTodas(); });
;
// Sección 7: la pieza tocada es la que viaja a su ficha; «Agregar al carrito» la guarda en el mismo carrito de la ficha y del pago
(() => {
  const sec = document.querySelector('.sec-estante'); if (!sec) return;
  const aviso = sec.querySelector('.aviso-carrito'), estado = document.getElementById('estado-estante');
  sec.addEventListener('click', e => {
    const a = e.target.closest('.tarjeta a');
    if (a) {
      sec.querySelectorAll('.arte').forEach(x => x.style.viewTransitionName = '');
      const arte = a.querySelector('.arte'); if (arte) arte.style.viewTransitionName = 'pieza';
      return;
    }
    const b = e.target.closest('.agregar'); if (!b) return;
    const C = window.hqhCarrito, item = { nombre: b.dataset.nombre, variante: '', precio: +b.dataset.precio, cantidad: 1 };
    // Con pocas unidades, no deja agregar más de las que hay (el carrito común avisa a la cabecera)
    const tope = +b.dataset.unidades || Infinity, carro = C.sumar(item, tope);
    if (!carro) {
      const aviso_tope = `Ya tienes en el carrito ${tope === 1 ? 'la única unidad que queda' : `las ${tope} unidades que quedan`} de ${item.nombre}.`;
      aviso.querySelector('span').textContent = aviso_tope; aviso.hidden = false; estado.textContent = aviso_tope; return;
    }
    const n = C.piezas(carro);
    const texto = `Agregó ${item.nombre}. ${n} ${n === 1 ? 'pieza' : 'piezas'} en el carrito. ${C.avisoEnvio(C.subtotal(carro))}`;
    b.textContent = 'Agregada'; b.classList.add('lista');
    clearTimeout(b.t); b.t = setTimeout(() => { b.textContent = 'Agregar al carrito'; b.classList.remove('lista'); }, 1300);
    aviso.querySelector('span').textContent = texto; aviso.hidden = false;
    estado.textContent = texto;
  });
})();
;
/* Modal de bienvenida. Reglas de aparición: ver docs/handoff-desarrollo.md */
(() => {
  const d = document.getElementById('bienvenida'); if (!d || !d.showModal) return;
  // ?captura (capturas y auditorías) esconde el modal con CSS; abrirlo igual dejaría la página inerte detrás de algo invisible
  if (new URLSearchParams(location.search).has('captura')) return;
  const f = d.querySelector('form'), listo = d.querySelector('.bv-listo'), mas = d.querySelector('.bv-mas');
  const CLAVE = 'hqh-bienvenida', DIAS = 14, SEGUNDOS = 20;   // [POR CONFIRMAR con prueba A/B]
  const evento = (e, x = {}) => (window.dataLayer = window.dataLayer || []).push({ event: e, variante: 'D', ...x });
  const leer = () => { try { return JSON.parse(localStorage.getItem(CLAVE)); } catch (e) { return null; } };
  const guardar = v => { try { localStorage.setItem(CLAVE, JSON.stringify(v)); } catch (e) {} };
  // Páginas vistas en esta visita: el modal espera a la segunda (así no tapa la página al llegar desde un buscador)
  let paginas = 1; try { paginas = +(sessionStorage.getItem('hqh-paginas') || 0) + 1; sessionStorage.setItem('hqh-paginas', paginas); } catch (e) {}
  const est = leer();
  const bloqueado = !!(est && (est.suscrito || (est.cerrado && Date.now() - est.cerrado < DIAS * 864e5)));

  function reiniciar() {
    f.reset(); mas.reset(); f.hidden = false; listo.hidden = true; d.dataset.suscrito = '';
    f.querySelectorAll('[role=alert]').forEach(e => e.replaceChildren());
    f.querySelectorAll('[aria-invalid]').forEach(e => e.removeAttribute('aria-invalid'));
  }
  function abrir(motivo) {
    if (d.open || document.querySelector('dialog[open]')) return;
    reiniciar(); d.showModal(); evento('modal_bienvenida_ver', { motivo });
  }
  d.addEventListener('click', e => { if (e.target === d) d.close('fuera'); else if (e.target.closest('[data-bv-cerrar]')) d.close('cerrar'); });
  d.addEventListener('close', () => {
    if (d.dataset.suscrito) return;
    guardar({ cerrado: Date.now() }); evento('modal_bienvenida_cerrar', { como: d.returnValue || 'esc' });
  });

  if (!bloqueado && paginas >= 2) {
    let hecho = false;
    const disparar = motivo => {
      if (hecho) return;
      const a = document.activeElement;
      if (a && a.matches('input, textarea, select')) return void setTimeout(() => disparar(motivo), 5000);   // no interrumpe a quien escribe
      hecho = true; limpiar(); abrir(motivo);
    };
    const t = setTimeout(() => disparar('tiempo'), SEGUNDOS * 1000);
    const alBajar = () => { if (scrollY + innerHeight >= document.documentElement.scrollHeight * 0.5) disparar('mitad'); };
    const alSalir = e => { if (e.clientY <= 0 && !e.relatedTarget) disparar('salida'); };
    const limpiar = () => { clearTimeout(t); removeEventListener('scroll', alBajar); document.removeEventListener('mouseout', alSalir); };
    addEventListener('scroll', alBajar, { passive: true });
    if (matchMedia('(pointer: fine)').matches) document.addEventListener('mouseout', alSalir);
  }

  /* Validación junto a cada campo; el foco va al primero que falte, en el orden en que se ven */
  const $ = id => document.getElementById(id);
  function marcar(id, m) {
    const caja = $('bv-e-' + id), campo = $('bv-' + id);
    caja.replaceChildren();
    if (m) { const p = document.createElement('p'); p.className = 'bv-error'; p.textContent = m; caja.append(p); }
    if (campo && campo.type !== 'checkbox') campo.setAttribute('aria-invalid', m ? 'true' : 'false');
  }
  f.addEventListener('change', e => { if (/^bv-novedades-/.test(e.target.id)) { marcar('datos', ''); marcar(e.target.id.endsWith('correo') ? 'correo' : 'celular', ''); } });
  f.addEventListener('submit', e => {
    e.preventDefault();
    const el = f.elements, correo = el.correo.value.trim(), cel = el.celular.value.replace(/\D/g, '').replace(/^57(?=3\d{9}$)/, '');
    const cC = el['novedades-correo'].checked, cW = el['novedades-wa'].checked;   // un canal con dato pero sin su casilla no se guarda
    const fallas = [
      ['correo', !cC ? '' : !correo ? 'Escribe tu correo para avisarte.' : /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(correo) ? '' : 'Revisa el correo: le falta la @ o el dominio.'],
      ['celular', !cW ? '' : !cel ? 'Escribe tu celular: diez dígitos que empiecen por 3.' : /^3\d{9}$/.test(cel) ? '' : 'Escribe un celular de diez dígitos que empiece por 3. Ejemplo: 300 123 4567.'],
      ['datos', cC || cW ? '' : 'Marca cómo quieres recibir las novedades: por correo, por WhatsApp o por los dos.'],
    ];
    fallas.forEach(([id, m]) => marcar(id, m));
    const primera = fallas.find(([, m]) => m);
    if (primera) return $('bv-' + (primera[0] === 'datos' ? 'novedades-correo' : primera[0])).focus();
    d.dataset.suscrito = '1'; guardar({ suscrito: true, fecha: Date.now() }); if (window.hqhSuscribir) hqhSuscribir({ correo, conCorreo: cC, celular: cel, wa: cW, lugar: 'bienvenida' });   // [PROTOTIPO] en producción lo guarda la plataforma
    evento('suscripcion_bienvenida', { beneficio: 'precios_especiales' });
    const donde = [cC && `a ${correo}`, cW && `por WhatsApp al ${cel.replace(/(\d{3})(\d{3})(\d{4})/, '$1 $2 $3')}`].filter(Boolean);
    listo.querySelector('[data-bv=mensaje]').textContent = `Te escribiremos ${donde.join(' y ')}.`;
    f.hidden = true; listo.hidden = false; listo.querySelector('h3').focus();
  });
  // Paso 2: nombre y empresa son opcionales; solo se cuenta si los dejó, nunca el texto
  mas.addEventListener('submit', e => {
    e.preventDefault();
    evento('suscripcion_datos', { nombre: !!mas.elements.nombre.value.trim(), negocio: !!mas.elements.empresa.value.trim() });
    d.close('guardar');
  });

  document.getElementById('bv-proto')?.addEventListener('click', () => abrir('prototipo'));
})();
;
(function () {
  var raiz = document.documentElement;
  // El ancho de la barra de desplazamiento se mide en el aviso del vigía (ResizeObserver), con la página ya maquetada, y se
  // escribe solo si cambia (20/12/2026): leer clientWidth al cargar obligaba a maquetar la página entera (~0,8 s en celular x4).
  // En celular la barra no ocupa ancho: vale 0px, como el respaldo del CSS, y la raíz no se toca.
  var puesta = '0px';
  function barra() { var v = (innerWidth - raiz.clientWidth) + 'px'; if (v !== puesta) { puesta = v; raiz.style.setProperty('--barra', v); } }
  if ('ResizeObserver' in window) new ResizeObserver(barra).observe(raiz); else { barra(); addEventListener('resize', barra); }
  var captura = /[?&]captura/.test(location.search);
  var cel = !matchMedia('(min-width: 960px)').matches;

  var c = document.querySelector('[data-video]');
  var quieto = matchMedia('(prefers-reduced-motion: reduce)').matches || !!(navigator.connection && navigator.connection.saveData);
  if (c && !captura && !quieto) {
    var v = c.querySelector('.pv-video'), visible = true, listo = false;
    var correr = function () {
      if (!v.getAttribute('src')) v.src = c.getAttribute(cel ? 'data-celular' : 'data-escritorio');
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    };
    v.addEventListener('playing', function () { c.classList.add('pv-en-marcha'); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) {
      visible = e[0].isIntersecting;
      if (!visible) { if (!v.paused) v.pause(); } else if (listo) correr();
    }, { threshold: 0.15 }).observe(c);
    var empezar = function () { listo = true; if (visible) correr(); };
    if (document.readyState === 'complete') empezar(); else addEventListener('load', empezar);
  }

  var b = document.querySelector('[data-bodegon]');
  if (!b || captura) return;
  if (!matchMedia('(prefers-reduced-motion: no-preference)').matches || !Element.prototype.animate) return;
  var caja = b.querySelector('.bod-capas'), lista = (caja && caja.getAttribute('data-capas') || '').split('|').filter(Boolean);
  if (!lista.length) return;
  var pin = b.querySelector('.bod-pin'), escena = b.querySelector('.bod-escena'), cab = document.querySelector('.cabecera');
  b.classList.add('con-mov');   // desde ya: recorrido, fijación y frases, sin esperar a las capas
  // Fija bajo la cabecera. En celular, si la escena y sus frases no caben, la escena se achica (hasta 60 % de su ancho) para que
  // se vean enteras; solo si aun así no caben, sube lo justo para que el texto se vea. (Reemplazado el 15/12/2026: antes solo
  // subía, y a 390 × 844 la parte de arriba de la escena quedaba bajo la cabecera.)
  var celu = matchMedia('(max-width: 959px)');
  var ajustar = function () {
    var alto = cab ? cab.offsetHeight : 0;
    escena.style.height = escena.style.aspectRatio = '';
    if (celu.matches) {
      var falta = pin.offsetHeight - (innerHeight - alto);
      if (falta > 0) { escena.style.aspectRatio = 'auto'; escena.style.height = Math.round(Math.max(escena.offsetWidth * .6, escena.offsetHeight - falta)) + 'px'; }
    }
    pin.style.top = Math.min(alto, innerHeight - pin.offsetHeight) + 'px';
  };
  // Medir obliga al navegador a maquetar toda la página. La escena está más abajo de la portada: se ajusta cuando se acerca
  // (a una pantalla de distancia) y no mientras la página carga (19/12/2026: hasta 1 s de maquetación forzada medida en
  // celular con CPU x4). Un cambio de tamaño o la llegada de las letras la dejan pendiente hasta entonces.
  var cerca = !('IntersectionObserver' in window), porAjustar = true, parado = false;
  var pedir = function () { porAjustar = true; if (cerca && !parado) { porAjustar = false; ajustar(); } };
  if (!cerca) new IntersectionObserver(function (e) { cerca = e[0].isIntersecting; if (cerca && porAjustar) pedir(); }, { rootMargin: '100% 0px' }).observe(b);
  pedir(); addEventListener('resize', pedir);
  if (document.fonts) document.fonts.ready.then(pedir);   // el alto del texto cambia cuando llegan las letras
  var TRAMOS = [['.bod-frase:nth-child(1)', 'frase', 'linear', 0, 10], ['.bod-ancha', 'acerca', 'cubic-bezier(.77,0,.175,1)', 10, 44], ['.bod-plano', 'funde', 'linear', 34, 46], ['.bod-plano', 'sigue', 'linear', 34, 100], ['.bod-mano', 'mano', 'cubic-bezier(.33,1,.68,1)', 46, 76], ['.bod-sombra', 'funde', 'linear', 66, 75], ['.bod-frase:nth-child(2)', 'frase', 'linear', 56, 70], ['.bod-frase:nth-child(3)', 'frase', 'linear', 82, 94]];
  var MOV = {
    frase: [{ opacity: 0, translate: '-8px 0' }, { opacity: 1, translate: '0 0' }],
    acerca: [{ transform: 'scale(1)' }, { transform: 'scale(1.7)' }],
    funde: [{ opacity: 0 }, { opacity: 1 }],
    sigue: [{ transform: 'scale(1)' }, { transform: 'scale(1.05)' }],
    mano: [{ translate: getComputedStyle(escena).getPropertyValue('--mano-desde').trim() }, { translate: '0 0' }]
  };
  // Con línea de tiempo del scroll, el navegador mueve todo; sin ella, cada animación queda en pausa y el scroll la lleva
  var vista = 'ViewTimeline' in window ? new ViewTimeline({ subject: b, axis: 'block' }) : null, manual = [];
  var pintar = function () {
    var r = b.getBoundingClientRect(), p = 100 * Math.min(1, Math.max(0, -r.top / Math.max(1, r.height - innerHeight)));
    manual.forEach(function (m) { m[0].currentTime = 1000 * Math.min(1, Math.max(0, (p - m[1]) / (m[2] - m[1]))); });
  };
  var animar = function (cuales) {
    TRAMOS.filter(cuales).forEach(function (t) {
      var el = b.querySelector(t[0]); if (!el) return;
      var op = { fill: 'both', easing: t[2] };
      if (vista) { op.timeline = vista; op.rangeStart = 'contain ' + t[3] + '%'; op.rangeEnd = 'contain ' + t[4] + '%'; }
      else op.duration = 1000;
      var a = el.animate(MOV[t[1]], op);
      if (!vista) { a.pause(); manual.push([a, t[3], t[4]]); }
    });
    if (!vista) pintar();
  };
  if (!vista) {
    var pend = false;
    addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(function () { pend = false; pintar(); }); } }, { passive: true });
    addEventListener('resize', pintar);
  }
  var esFrase = function (t) { return t[0].indexOf('.bod-frase') === 0; };
  animar(esFrase);
  // La toma ancha va sola; el plano cercano, la sombra y la mano van juntos en .bod-plano (se funden y se acercan a la vez)
  var plano = document.createElement('div'); plano.className = 'bod-plano';
  var capas = function () {
    Promise.all(lista.map(function (par) {
      var p = par.split(' '), img = new Image();
      img.className = 'bod-capa bod-' + p[0]; img.alt = ''; img.decoding = 'async';
      // En el tema de Shopify cada capa trae sus dos direcciones (computador y celular); en el prototipo, solo el nombre
      img.src = p[2] ? p[cel ? 2 : 1] : 'fotos/escenas/' + p[1] + (cel ? '-m' : '') + '.webp';
      (p[0] === 'ancha' ? caja : plano).appendChild(img);
      return img.decode();
    })).then(function () {
      caja.appendChild(plano);
      animar(function (t) { return !esFrase(t); });
      b.classList.add('con-capas');
    }).catch(function () {   // si una capa falla: la foto quieta, sin fijar y con las frases
      b.classList.remove('con-mov'); pin.style.top = ''; escena.style.height = escena.style.aspectRatio = '';
      removeEventListener('resize', pedir); parado = true;
      manual.length = 0;   // sin esto, el scroll volvía a mover las animaciones canceladas y las frases quedaban ocultas
      (b.getAnimations ? b.getAnimations({ subtree: true }) : []).forEach(function (a) { a.cancel(); });
    });
  };
  if (!('IntersectionObserver' in window)) return capas();
  var io = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { io.disconnect(); capas(); } }, { rootMargin: '600px 0px' });
  io.observe(b);
})();
;
(function () {
  if (/[?&]captura/.test(location.search) || !('IntersectionObserver' in window)) return;
  var fotos = [].slice.call(document.querySelectorAll('.nuevo-escena:has(> .escena-img), .foto.con-foto'));
  var arcos = [].slice.call(document.querySelectorAll('.arcos'));
  if (!fotos.length && !arcos.length) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('visto'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -10% 0px' });
  fotos.forEach(function (f) { f.classList.add('revela'); io.observe(f); });
  arcos.forEach(function (l) { io.observe(l); });
  document.documentElement.classList.add('entra-on');
})();
