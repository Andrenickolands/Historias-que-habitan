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

/* Galerías que se deslizan de lado (herramientas/sitio.py · flechas()).
   · Cada flecha avanza las tarjetas que se ven completas y deja la galería en el borde de una tarjeta. En un extremo, la
     flecha de ese lado se esconde (aria-disabled) y, si tenía el foco, lo pasa a la otra. Si todo cabe o la galería no
     se desliza en ese ancho, no hay flechas.
   · Con el ratón, toda .pista también se arrastra; al soltar, se acomoda en la tarjeta más cercana y el clic no abre nada.
   · data-bucle: la fila no tiene fin. Se copian las tarjetas al final, ocultas para lectores de pantalla y teclado (inert).
   · data-pasa-solo: la fila avanza sola, despacio. Se detiene con el cursor encima, con el foco dentro, al tocarla (queda
     quieta hasta que sale de la pantalla), fuera de pantalla, en las capturas (?captura) y siempre que la persona pidió menos movimiento. */
(() => {
  const quieto = matchMedia('(prefers-reduced-motion: reduce)');
  const modo = () => quieto.matches ? 'auto' : 'smooth';
  const desliza = p => p.scrollWidth - p.clientWidth > 1 && /auto|scroll/.test(getComputedStyle(p).overflowX);
  // Medidas en dos tiempos (19/12/2026): un solo vigía (ResizeObserver) lee todas las filas y después escribe clases, flechas
  // y su altura. Leer una medida justo después de escribir obliga al navegador a maquetar la página otra vez; con varias filas,
  // y mientras llegan fotos y letras, eso sumaba hasta 1 s de maquetación forzada en el inicio (celular, CPU x4). El vigía avisa
  // después de maquetar, así que leer ahí no cuesta otra maquetación; al desplazarse solo se lee la posición.
  // Cada fila va aislada: si una falla, el error sale en la consola y las demás se actualizan igual.
  const tareas = new Map();
  const aparte = f => { try { return f(); } catch (e) { setTimeout(() => { throw e; }); return aparte; } };
  const medir = lista => { const v = lista.map(t => aparte(t.leer)); lista.forEach((t, i) => { if (v[i] !== aparte) aparte(() => t.escribir(v[i])); }); };
  const vigia = 'ResizeObserver' in window && new ResizeObserver(es => medir(es.flatMap(e => tareas.get(e.target) || [])));
  const vigilar = (p, t) => {
    if (!tareas.has(p)) { tareas.set(p, []); if (vigia) vigia.observe(p); }
    tareas.get(p).push(t);
    if (!vigia) medir([t]);
  };
  const puestos = p => {   // dónde empieza cada tarjeta, medido desde la primera
    const li = p.querySelectorAll(':scope > li');
    return li.length ? [...li].map(x => x.offsetLeft - li[0].offsetLeft) : [0];
  };
  const cercano = (lista, meta) => lista.reduce((a, b) => Math.abs(b - meta) < Math.abs(a - meta) ? b : a);
  const alTerminar = (p, hecho) => {   // cuando acaba un desplazamiento suave (o a los 600 ms, si no hubo)
    let listo = false; const una = () => { if (!listo) { listo = true; hecho(); } };
    p.addEventListener('scrollend', una, { once: true }); setTimeout(una, 600);
  };

  function arrastrar(p) {
    let x0 = 0, s0 = 0, xa = 0, ta = 0, v = 0, activo = false, movio = false;
    vigilar(p, { leer: () => desliza(p), escribir: si => { if (p.classList.contains('arrastrable') !== si) p.classList.toggle('arrastrable', si); } });
    p.addEventListener('dragstart', e => e.preventDefault());
    p.addEventListener('pointerdown', e => {
      if (e.pointerType !== 'mouse' || e.button !== 0 || !desliza(p)) return;
      activo = true; movio = false; x0 = xa = e.clientX; ta = e.timeStamp; s0 = p.scrollLeft; v = 0;
    });
    p.addEventListener('pointermove', e => {
      if (!activo) return;
      const dx = e.clientX - x0;
      if (!movio) {
        if (Math.abs(dx) < 6) return;
        movio = true; p.setPointerCapture(e.pointerId); p.classList.add('arrastrando');
      }
      if (e.timeStamp > ta) { v = (e.clientX - xa) / (e.timeStamp - ta); xa = e.clientX; ta = e.timeStamp; }
      p.scrollLeft = s0 - dx;
    });
    const soltar = () => {
      if (!activo) return;
      activo = false;
      if (!movio) return;
      setTimeout(() => { movio = false; }, 0);   // el clic que sigue a un arrastre no abre la tarjeta
      const max = p.scrollWidth - p.clientWidth, meta = p.scrollLeft - v * 180;   // un poco de impulso
      p.scrollTo({ left: Math.max(0, Math.min(max, cercano(puestos(p), meta))), behavior: modo() });
      alTerminar(p, () => p.classList.remove('arrastrando'));
    };
    p.addEventListener('pointerup', soltar);
    p.addEventListener('pointercancel', soltar);
    p.addEventListener('click', e => { if (movio) { e.preventDefault(); e.stopPropagation(); } }, true);
  }

  function bucle(p) {
    const orig = [...p.children];
    if (orig.length < 2) return null;
    const copiar = () => orig.forEach(li => {
      const c = li.cloneNode(true);
      c.setAttribute('aria-hidden', 'true'); c.setAttribute('inert', '');
      c.removeAttribute('id'); c.querySelectorAll('[id]').forEach(n => n.removeAttribute('id'));
      p.append(c);
    });
    const vuelta = () => p.children[orig.length].offsetLeft - orig[0].offsetLeft;
    copiar();
    // Si la fila no alcanza a correr una vuelta entera, faltan copias (cada una suma una vuelta). Se cuentan en el aviso del
    // vigía, con la página ya maquetada (20/12/2026): medir aquí al cargar obligaba a maquetar la página entera (~1 s, celular x4).
    vigilar(p, {
      leer: () => { const w = vuelta(), falta = w - (p.scrollWidth - p.clientWidth); return w > 0 && falta > 0 ? Math.ceil(falta / w) : 0; },
      escribir: n => { for (let i = 0; i < n && p.children.length < orig.length * 5; i++) copiar(); }
    });
    p.classList.add('en-bucle');
    // Quieta en una punta, la fila salta a la vuelta idéntica: el salto no se ve y siempre se puede seguir
    let espera = 0;
    p.addEventListener('scroll', () => {
      clearTimeout(espera);
      espera = setTimeout(() => {
        if (p.classList.contains('arrastrando')) return;
        const w = vuelta();
        if (p.scrollLeft >= w + 1) p.scrollLeft -= w; else if (p.scrollLeft < 1) p.scrollLeft += w;
      }, 160);
    }, { passive: true });
    return vuelta;
  }

  function pasaSolo(p, vuelta) {
    const zona = p.closest('.carrusel') || p, motivos = new Set(['fuera']);
    const VEL = 28;   // px por segundo: se alcanza a leer sin perseguir la tarjeta
    let pos = 0, t0 = 0, raf = 0;
    const cuadro = t => {
      raf = 0;
      if (motivos.size) return;
      const dt = t0 ? Math.min(t - t0, 50) : 0; t0 = t;
      if (Math.abs(p.scrollLeft - pos) > 2) pos = p.scrollLeft;   // la persona la movió
      pos += VEL * dt / 1000;
      const w = vuelta(); if (pos >= w) pos -= w;
      p.scrollLeft = pos;
      raf = requestAnimationFrame(cuadro);
    };
    const poner = (m, si) => {
      si ? motivos.add(m) : motivos.delete(m);
      if (motivos.size) { cancelAnimationFrame(raf); raf = 0; }
      else if (!raf) { t0 = 0; pos = p.scrollLeft; raf = requestAnimationFrame(cuadro); }
    };
    poner('quieto', quieto.matches);
    quieto.addEventListener('change', () => poner('quieto', quieto.matches));
    if (document.documentElement.classList.contains('captura')) poner('captura', true);
    zona.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') poner('cursor', true); });
    zona.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') poner('cursor', false); });
    zona.addEventListener('focusin', () => poner('foco', true));
    zona.addEventListener('focusout', e => { if (!zona.contains(e.relatedTarget)) poner('foco', false); });
    // Al tocarla queda quieta para leer con calma; vuelve a pasar sola cuando sale de la pantalla y regresa
    zona.addEventListener('touchstart', () => poner('toque', true), { passive: true });
    if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => { poner('fuera', !e.isIntersecting); if (!e.isIntersecting) poner('toque', false); }).observe(p);
    else poner('fuera', false);
  }

  document.querySelectorAll('.pista').forEach(arrastrar);

  document.querySelectorAll('.flechas[data-pista]').forEach(caja => {
    const p = document.getElementById(caja.dataset.pista); if (!p) return;
    const [antes, despues] = caja.querySelectorAll('.flecha');
    const vuelta = 'bucle' in p.dataset ? bucle(p) : null;
    const paso = () => {   // las tarjetas que se ven completas
      const li = p.querySelectorAll(':scope > li');
      if (li.length < 2) return p.clientWidth;
      const salto = li[1].offsetLeft - li[0].offsetLeft;   // una tarjeta más el hueco
      const visible = p.clientWidth - parseFloat(getComputedStyle(p).paddingLeft);
      return Math.max(1, Math.floor((visible + 1) / salto)) * salto;
    };
    const marcar = (b, otra, fin) => {
      if ((b.getAttribute('aria-disabled') === 'true') === fin) return;
      b.setAttribute('aria-disabled', fin);
      if (fin && document.activeElement === b) otra.focus({ preventScroll: true });
    };
    const centro = () => {   // con data-centro, las flechas quedan a media altura de la foto (o a data-centro-en de su alto)
      const m = p.dataset.centro && p.querySelector(p.dataset.centro);
      if (!m) return null;
      const a = m.getBoundingClientRect(), b = caja.getBoundingClientRect(), en = parseFloat(p.dataset.centroEn) || .5;
      return Math.round(a.top - b.top + a.height * en) + 'px';
    };
    let puede = false, max = 0, pendiente = false;
    const flechasEn = x => {
      marcar(antes, despues, !vuelta && x < 2);
      marcar(despues, antes, !vuelta && x > max - 2);
    };
    vigilar(p, {
      leer: () => { const si = desliza(p); return { si, max: p.scrollWidth - p.clientWidth, x: p.scrollLeft, c: si && !caja.hidden ? centro() : null }; },
      escribir: m => {
        puede = m.si; max = m.max;
        if (caja.hidden !== !puede) caja.hidden = !puede;
        if (!puede) return;
        flechasEn(m.x);
        const c = m.c !== null ? m.c : centro();   // recién mostradas, se miden aquí (pasa una vez)
        if (c !== null && caja.style.getPropertyValue('--fl-centro') !== c) caja.style.setProperty('--fl-centro', c);
      }
    });
    const estado = () => {   // al desplazarse: solo la posición; las medidas las trae el vigía
      pendiente = false;
      if (!puede) return;
      const x = p.scrollLeft;
      if (x > max - 2) max = p.scrollWidth - p.clientWidth;   // cerca del final, por si la fila creció
      flechasEn(x);
    };
    // A dónde va la fila tras un clic: mientras se desliza, el siguiente clic cuenta desde ahí y no desde donde va pasando,
    // así dos clics rápidos avanzan dos pasos. Se olvida al llegar, cuando la fila se queda quieta 150 ms, cuando la toman
    // con el ratón o el dedo, o al segundo: las reseñas que pasan solas disparan «scroll» sin parar y no deben heredar una meta vieja.
    let meta = null, metaHasta = 0, quietud = 0;
    const olvidar = () => { meta = null; };
    p.addEventListener('scroll', () => {
      if (meta !== null && Math.abs(p.scrollLeft - meta) < 2) meta = null;
      clearTimeout(quietud); quietud = setTimeout(olvidar, 150);
    }, { passive: true });
    p.addEventListener('pointerdown', olvidar, { passive: true });
    const ir = dir => {
      const d = paso();
      let base = meta !== null && performance.now() < metaHasta ? meta : p.scrollLeft;
      if (vuelta) {   // en la fila sin fin, antes de llegar a una punta salta a la vuelta idéntica (desde la meta pendiente, si la hay)
        const w = vuelta(), max = p.scrollWidth - p.clientWidth;
        const salto = dir < 0 && base < d + 1 ? w : dir > 0 && base + d > max - 1 ? -w : 0;
        if (salto) { p.scrollLeft += salto; base += salto; }   // se mueve desde donde está, no desde la meta: la vuelta es idéntica y el salto no se ve
      }
      const lista = puestos(p), ahora = base;
      let destino = cercano(lista, ahora + dir * d);
      if (dir > 0 && destino <= ahora + 1) destino = lista.find(x => x > ahora + 1) ?? destino;
      if (dir < 0 && destino >= ahora - 1) destino = [...lista].reverse().find(x => x < ahora - 1) ?? destino;
      meta = destino; metaHasta = performance.now() + 1000;
      p.scrollTo({ left: destino, behavior: modo() });
    };
    [[antes, -1], [despues, 1]].forEach(([b, dir]) => b.addEventListener('click', () => {
      if (b.getAttribute('aria-disabled') !== 'true') ir(dir);
    }));
    p.addEventListener('scroll', () => { if (!pendiente) { pendiente = true; requestAnimationFrame(estado); } }, { passive: true });
    if (vuelta && 'pasaSolo' in p.dataset) pasaSolo(p, vuelta);
  });
})();

