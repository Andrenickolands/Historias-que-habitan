"""Cabecera, menú y pie del sitio, con sus estilos y su comportamiento. Una sola fuente para:
- las páginas que arma construir_paginas.py (cabecera() y PIE),
- la plantilla de la ficha (ficha-producto.html, de la que salen todas las fichas), con sincronizar(),
- el inicio aprobado (inicio.html), que lo inyecta inicio_secciones.py.

Qué trae la cabecera: Lo nuevo y Precios especiales (enlace a descuentos.html) destacados; cuenta (Ingresar o «Hola, [nombre]»); Favoritos, con las piezas
guardadas y los avisos de llegada de las agotadas; carrito. En celular, cuatro atajos en 2 × 2 (Buscar, Lo nuevo, Precios especiales y Ver todos los artículos).
El pie trae una invitación al boletín que abre el formulario en una ventana (los mismos campos del modal de bienvenida)
y los enlaces en columnas."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fotos as _fotos  # noqa: E402  fotos de las piezas para las miniaturas del carrito y del pago

# ---------------------------------------------------------------- Letras
# Las letras del manual se sirven desde la tienda (20/12/2026, el negocio: «Sí, descárgalas»), ya no desde Google Fonts: la hoja
# de Google era lo único que bloqueaba el primer pintado en todas las páginas (terminaba entre 1,2 y 1,7 s en celular con red
# lenta) y abría conexiones a dos servidores más. Solo el subconjunto latino de Google, que cubre el español (tildes, ñ, ¿¡ y «»).
# Licencia SIL Open Font License 1.1. No se precargan (20/12/2026): medido en celular con red lenta, las dos precargas (63 KB con
# prioridad alta) le quitaban ancho de banda a la foto de la portada, que es el LCP, y la retrasaban cerca de 1 s. Con
# font-display:swap el texto sale de una vez con la letra de respaldo y cambia cuando llega la del manual, como con Google.
# Los archivos están en prototipos/letras/; el tema los copia a assets/ con el prefijo «letra-» y escribe snippets/letras.liquid.
LETRAS_ARCHIVOS = (   # familia, estilo, pesos, archivo, se precarga
    ('Cormorant Garamond', 'normal', '500 600', 'cormorant-garamond-500-600.woff2', False),
    ('Cormorant Garamond', 'italic', '500', 'cormorant-garamond-italica-500.woff2', False),
    ('Jost', 'normal', '400 500', 'jost-400-500.woff2', False),
)
LETRAS_INI, LETRAS_FIN = '<!-- letras:ini -->', '<!-- letras:fin -->'


def letras(ruta=lambda archivo: 'letras/' + archivo, precargar=None):
    """Bloque de la cabeza con las letras: precarga y @font-face. ruta() da la dirección de cada archivo; precargar(), si se da,
    escribe la etiqueta de precarga (el tema usa el filtro preload_tag de Shopify, que además la envía en la cabecera Link)."""
    precargar = precargar or (lambda a: '<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' % ruta(a))
    pre = ''.join(precargar(a) + '\n' for _, _, _, a, precarga in LETRAS_ARCHIVOS if precarga)
    caras = ''.join('@font-face{font-family:"%s";font-style:%s;font-weight:%s;font-display:swap;src:url(%s) format("woff2")}\n'
                    % (familia, estilo, pesos, ruta(a)) for familia, estilo, pesos, a, _ in LETRAS_ARCHIVOS)
    return '%s\n%s<style>\n%s</style>\n%s' % (LETRAS_INI, pre, caras, LETRAS_FIN)


LETRAS = letras()
_LETRAS_GOOGLE = re.compile(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*'
                            r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\s*'
                            r'<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">')


def poner_letras(html):
    """Pone LETRAS en la cabeza de una página, en lugar del enlace a Google Fonts o de un bloque de letras anterior."""
    i = html.find(LETRAS_INI)
    if i != -1:
        j = html.index(LETRAS_FIN, i) + len(LETRAS_FIN)
        return html[:i] + LETRAS + html[j:]
    return _LETRAS_GOOGLE.sub(lambda m: LETRAS, html, count=1)


# ---------------------------------------------------------------- Íconos
def icono(trazo, clase='icono'):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true" focusable="false">%s</svg>' % (clase, trazo)


I_MENU = icono('<path d="M4 7h16M4 12h16M4 17h16"/>')
I_BUSCAR = icono('<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>')
I_CUENTA = icono('<circle cx="12" cy="8.5" r="3.8"/><path d="M4.8 20.2c1.2-3.5 3.9-5.4 7.2-5.4s6 1.9 7.2 5.4"/>')
CORAZON = '<path d="M12 20.3 4.8 13.4a4.7 4.7 0 0 1 0-6.6 4.6 4.6 0 0 1 6.5 0l.7.7.7-.7a4.6 4.6 0 0 1 6.5 0 4.7 4.7 0 0 1 0 6.6Z"/>'
I_CORAZON = icono(CORAZON)
I_BOLSA = icono('<path d="M5 8h14l-1 12H6L5 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>')
I_CERRAR = icono('<path d="m6 6 12 12M18 6 6 18"/>')
I_BUSCAR_CHICO = icono('<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>', 'icono chico')
I_ANTES = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="m14.5 6-6 6 6 6"/></svg>'
I_DESPUES = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="m9.5 6 6 6-6 6"/></svg>'


# ---------------------------------------------------------------- Galerías que se deslizan de lado
def flechas(pista, que, hasta=None):
    """Flechas «anterior» y «siguiente» para una galería que se desliza de lado (decidido el 07/12/2026: toda galería
    horizontal se puede pasar sin deslizar). `pista` es el id de la lista que se desliza; `que`, lo que muestra, en plural
    («categorías»); `hasta`, el ancho en px desde el que la galería deja de deslizarse y las flechas sobran (None: siempre).
    La lista lleva la clase `pista` y va, con estas flechas, dentro de un `<div class="carrusel">`: las flechas flotan sobre
    la galería. Atributos opcionales de la lista: `data-centro` (selector de la foto, para centrar las flechas en ella; `data-centro-en=".3"` las sube a ese punto de su alto),
    `data-bucle` (fila sin fin) y `data-pasa-solo` (avanza sola, despacio; solo con data-bucle).
    En Shopify es un snippet del tema (`flechas.liquid`) que cada sección con carrusel incluye; no tiene nada que editar."""
    boton = ('<button type="button" class="flecha" data-dir="%s" aria-controls="%s" aria-label="%s">%s'
             '<span class="flecha-tip" aria-hidden="true">%s</span></button>')
    a, s = 'Ver %s anteriores' % que, 'Ver %s siguientes' % que
    return ('<div class="flechas%s" data-pista="%s">' % (' hasta-%d' % hasta if hasta else '', pista)
            + boton % ('-1', pista, a, I_ANTES, a) + boton % ('1', pista, s, I_DESPUES, s) + '</div>')


FLECHAS_CSS = r'''/* ===== Galerías que se deslizan de lado (herramientas/sitio.py · flechas()) =====
   La lista va dentro de .carrusel y las flechas flotan encima, una a cada lado, centradas en la foto (data-centro) o en
   la tarjeta. Círculos de 44 px en tinta translúcida con desenfoque y chevrón hueso: se leen igual sobre una foto clara,
   una oscura o el papel. Tu nombre sale en una etiqueta al pasar el cursor o al llegar con el teclado. En un extremo, la
   flecha de ese lado se desvanece. Sin barra de desplazamiento: la galería se pasa con las flechas, arrastrando con el
   ratón, deslizando con el dedo o con el teclado. Donde la galería deja de deslizarse, las flechas no se muestran. */
.carrusel{position:relative}
.pista{scrollbar-width:none}
.pista::-webkit-scrollbar{display:none}
.pista.en-bucle{scroll-snap-type:none}
/* Solo button.flecha: las filas de garantías de la ficha usan íconos <svg class="icono flecha"> que no son botones */
.flechas{position:absolute;top:0;bottom:0;left:var(--fl-x,0px);right:var(--fl-x,0px);z-index:3;pointer-events:none}
.flechas[hidden]{display:none}
@media (min-width:640px){.flechas.hasta-640{display:none}}
@media (min-width:960px){.flechas.hasta-960{display:none}}
button.flecha{position:absolute;top:var(--fl-centro,50%);display:grid;place-content:center;width:44px;height:44px;margin-top:-22px;padding:0;border:1px solid rgba(251,250,249,.4);border-radius:50%;background:rgba(49,38,32,.44);-webkit-backdrop-filter:blur(14px) saturate(1.4);backdrop-filter:blur(14px) saturate(1.4);color:var(--hueso);box-shadow:0 4px 14px rgba(49,38,32,.16);cursor:pointer;pointer-events:auto;transition:opacity 200ms ease-out,visibility 0s,background-color 150ms ease-out,scale 120ms ease-out}
button.flecha[data-dir="-1"]{left:0}
button.flecha[data-dir="1"]{right:0}
button.flecha svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 1px 1.5px rgba(30,22,18,.55))}
button.flecha:active{scale:.94}
button.flecha:focus-visible{outline:2px solid var(--tinta);outline-offset:2px;box-shadow:0 0 0 2px var(--hueso)}
button.flecha[aria-disabled=true]{opacity:0;visibility:hidden;transition:opacity 200ms ease-out,visibility 0s 200ms}
.flecha-tip{position:absolute;bottom:calc(100% + 8px);padding:5px 10px;border-radius:2px;background:var(--tinta);color:var(--hueso);font:400 .875rem/1.3 var(--texto);white-space:nowrap;pointer-events:none;opacity:0;transition:opacity 120ms ease-out}
button.flecha[data-dir="-1"] .flecha-tip{left:0}
button.flecha[data-dir="1"] .flecha-tip{right:0}
@media (hover:hover){
  button.flecha:hover{background:rgba(49,38,32,.68)}
  button.flecha:hover .flecha-tip{opacity:1}
}
button.flecha:focus-visible .flecha-tip{opacity:1}
@media (hover:hover) and (pointer:fine){.pista.arrastrable{cursor:grab}}
.pista.arrastrando,.pista.arrastrando a{cursor:grabbing}
.pista.arrastrando{scroll-snap-type:none;scroll-behavior:auto;-webkit-user-select:none;user-select:none}
@media (prefers-reduced-motion:reduce){button.flecha,.flecha-tip{transition:none}}
'''

FLECHAS_JS = r'''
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
'''

CATEGORIAS = [('Porcelanas y figuras', 'porcelanas.html'), ('Jarrones y recipientes', 'categoria.html'), ('Flores artificiales', 'flores-artificiales.html'),
              ('Mesa', 'mesa.html'), ('Centros de mesa', 'centros-de-mesa.html'), ('Esculturas pequeñas', 'esculturas.html'),
              ('Decoraciones del hogar', 'decoracion.html'), ('Candelabros y portavelas', 'candelabros.html'), ('Navidad y pesebres', 'navidad.html'), ('Bolsos y sombrillas', 'bolsos-y-sombrillas.html')]


def _cur(si):
    return ' aria-current="page"' if si else ''


# ---------- Carrito común: una sola fuente para el monto del envío gratis, el carrito guardado y el aviso de cuánto falta ----------
# Lo usan la cabecera, la ficha, la estantería del inicio, la página del carrito y el pago. Viaja con la cabecera (antes que
# cualquier otro guion de la página) y, en las páginas sueltas, con la capa de alta fidelidad.
# En Shopify: el monto es un ajuste del tema (o el descuento automático de envío) y el carrito es el del tema.
ENVIO_GRATIS = 150000   # confirmado por el negocio el 11/12/2026 y en las Políticas v0.5; [POR CONFIRMAR: probar en Shopify $149.999, $150.000 y $150.001 en destinos distintos]


def pesos(n):
    return '$' + format(n, ',').replace(',', '.')


CARRITO_JS = r"""/* Carrito común (herramientas/sitio.py): monto del envío gratis, carrito guardado en el navegador y aviso de cuánto falta */
window.hqhCarrito = (() => {
  const CLAVE = 'hqh-carrito', GRATIS = __GRATIS__;
  const pesos = (f => n => '$' + f.format(n))(new Intl.NumberFormat('es-CO'));   // un solo formateador: crear uno por llamada era lento
  const leer = () => { try { const c = JSON.parse(localStorage.getItem(CLAVE)); return Array.isArray(c) ? c : []; } catch (e) { return []; } };
  const guardar = c => { try { localStorage.setItem(CLAVE, JSON.stringify(c)); } catch (e) {} };
  const piezas = c => c.reduce((t, x) => t + (x.cantidad || 0), 0);
  const subtotal = c => c.reduce((t, x) => t + x.cantidad * x.precio, 0);
  const falta = sub => Math.max(0, GRATIS - sub);
  const avisoEnvio = sub => !sub ? `Envío gratis desde ${pesos(GRATIS)}.`
    : falta(sub) ? `Ya casi lo tienes: agrega algo más por ${pesos(falta(sub))} y el envío te sale gratis.` : 'Tu pedido ya tiene envío gratis.';
  // Suma una pieza y avisa a la cabecera. Con tope (las unidades que quedan) devuelve null si ya no caben más.
  function sumar(item, tope = Infinity) {
    const c = leer(), igual = c.find(x => x.nombre === item.nombre && x.variante === item.variante);
    if ((igual ? igual.cantidad : 0) + item.cantidad > tope) return null;
    igual ? igual.cantidad += item.cantidad : c.push({ ...item });
    guardar(c);
    document.dispatchEvent(new Event('hqh:carrito'));
    return c;
  }
  return { CLAVE, GRATIS, pesos, leer, guardar, piezas, subtotal, falta, avisoEnvio, sumar };
})();
""".replace('__GRATIS__', str(ENVIO_GRATIS))
CARRITO_INI, CARRITO_FIN = '<script>/* carrito-comun:ini */\n', '/* carrito-comun:fin */</script>\n'


def carrito_script():
    return CARRITO_INI + CARRITO_JS + CARRITO_FIN


def poner_envio(html):
    """Los textos fijos del envío gratis (antes de que corra el guion) con el monto de ENVIO_GRATIS."""
    html = re.sub(r'(<progress id="envio-barra" max=")\d+(")', lambda m: m.group(1) + str(ENVIO_GRATIS) + m.group(2), html)
    return re.sub(r'Envío gratis desde \$\d{1,3}(?:\.\d{3})*', 'Envío gratis desde ' + pesos(ENVIO_GRATIS), html)


def cabecera(actual=None):
    """Cabecera + atajos de celular + menú lateral. `actual` es el nombre de la categoría o de la página (Lo nuevo, Precios especiales)."""
    cats = ''.join('        <li><a href="%s"%s>%s</a></li>\n' % (u, _cur(n == actual), n) for n, u in CATEGORIAS)
    cats += '        <li><a href="lamparas.html"%s>Lámparas</a></li>\n' % _cur(actual == 'Lámparas')
    return carrito_script() + '''<a class="salto" href="#contenido">Saltar al contenido</a>
<header class="cabecera">
  <div class="ancho">
    <button class="util solo-movil" type="button" data-abrir-menu aria-haspopup="dialog" aria-controls="menu" aria-label="Abrir el menú">''' + I_MENU + '''<span class="u-txt" aria-hidden="true">Menú</span></button>
    <a class="marca" href="inicio.html" translate="no"><img src="marca/logotipo-tinta.svg" width="156" height="34" alt="Historias que Habitan, ir al inicio"></a>
    <nav class="nav-escritorio" aria-label="Principal">
      <a href="tienda.html"''' + _cur(actual == 'Todos los artículos') + '''>Tienda</a>
      <a class="nav-nuevo" href="lo-nuevo.html"''' + _cur(actual == 'Lo nuevo') + '''>Lo nuevo</a>
      <a class="nav-desc" href="descuentos.html"''' + _cur(actual in ('Precios especiales', 'Descuentos')) + '''>Precios especiales</a>
      <a href="colecciones.html">Colecciones</a>
      <a class="nav-opcional" href="historias.html">Historias</a>
    </nav>
    <div class="utiles">
      <button class="util solo-escritorio" type="button" data-abrir-menu data-buscar aria-label="Buscar en la tienda">''' + I_BUSCAR + '''<span class="u-txt" aria-hidden="true">Buscar</span></button>
      <a class="util" href="cuenta.html" data-cuenta>''' + I_CUENTA + '''<span class="u-txt"><span class="u-corto">Ingresar</span><span class="u-largo">Ingresar</span></span></a>
      <a class="util" href="favoritos.html" data-favoritos aria-label="Favoritos">''' + I_CORAZON + '''<span class="u-txt" aria-hidden="true">Favoritos</span></a>
      <a class="util" href="carrito.html" id="carrito" data-contador data-carrito aria-label="Carrito, 0 piezas">''' + I_BOLSA + '''<span class="u-txt" aria-hidden="true">Carrito</span><span class="contador" id="contador" aria-hidden="true" hidden>0</span></a>
    </div>
  </div>
</header>
<nav class="atajos" aria-label="Atajos de la tienda">
  <div class="ancho">
    <button type="button" class="atajo" data-abrir-menu data-buscar>''' + I_BUSCAR_CHICO + '''Buscar</button>
    <a class="atajo atajo-nuevo" href="lo-nuevo.html"''' + _cur(actual == 'Lo nuevo') + '''>Lo nuevo</a>
    <a class="atajo atajo-desc" href="descuentos.html"''' + _cur(actual in ('Precios especiales', 'Descuentos')) + '''>Precios especiales</a>
    <a class="atajo" href="tienda.html"''' + _cur(actual == 'Todos los artículos') + '''>Ver todos los artículos</a>
  </div>
</nav>

<dialog class="panel" id="menu" aria-labelledby="t-menu">
  <div class="panel-cab"><h2 id="t-menu" tabindex="-1">Menú</h2><button class="boton-icono" type="button" data-cerrar aria-label="Cerrar el menú">''' + I_CERRAR + '''</button></div>
  <div class="panel-cuerpo">
    <form class="buscar" role="search">
      <label class="oculto-visual" for="q">Buscar en la tienda</label>
      <input id="q" name="q" type="search" placeholder="Buscar: jarrón, vajilla…" autocomplete="off" enterkeyhint="search">
      <button class="boton secundario" type="submit">Buscar</button>
    </form>
    <nav aria-label="Menú de la tienda">
      <ul class="menu-lista menu-primero">
        <li><a href="lo-nuevo.html"''' + _cur(actual == 'Lo nuevo') + '''>Lo nuevo</a></li>
        <li><a class="menu-desc" href="descuentos.html"''' + _cur(actual in ('Precios especiales', 'Descuentos')) + '''>Precios especiales</a></li>
      </ul>
      <p class="menu-titulo" id="m-tienda">Tienda</p>
      <ul class="menu-lista" aria-labelledby="m-tienda">
''' + cats + '''        <li><a class="menu-todo" href="tienda.html"''' + _cur(actual == 'Todos los artículos') + '''>Ver todos los artículos</a></li>
      </ul>
      <ul class="menu-lista menu-primero">
        <li><a href="colecciones.html">Colecciones</a></li>
        <li><a href="historias.html">Historias</a></li>
      </ul>
      <ul class="menu-pie" aria-label="Tu cuenta y ayuda">
        <li><a href="cuenta.html" data-cuenta-menu>Ingresar a mi cuenta</a></li>
        <li><a href="favoritos.html">Mis favoritos</a></li>
        <li><a href="seguimiento.html">Seguir mi pedido</a></li>
        <li><a href="por-mayor.html">Por mayor</a></li>
        <li><a href="quiz-orientacion.html">Ayuda para elegir</a></li>
        <li><a href="#" data-wa>Ayuda por WhatsApp</a></li>
      </ul>
    </nav>
  </div>
</dialog>
'''


# ---------------------------------------------------------------- Redes sociales del pie (14/12/2026)
# Pedido del negocio: TikTok, Instagram, Facebook y Pinterest en el pie. Los enlaces llevan a la página de cada red mientras no
# estén las cuentas de la tienda [POR CONFIRMAR]; en Shopify salen de Configuración del tema → Redes sociales.
# Íconos de una tinta con la forma oficial de cada marca (trazos de Simple Icons, CC0; el de Instagram, con rect y círculos).
REDES = (
    ('Instagram', 'https://www.instagram.com/',
     '<rect x="2.5" y="2.5" width="19" height="19" rx="5.5" fill="none" stroke="currentColor" stroke-width="2"/>'
     '<circle cx="12" cy="12" r="4.4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.4" cy="6.6" r="1.3"/>'),
    ('TikTok', 'https://www.tiktok.com/',
     '<path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/>'),
    ('Facebook', 'https://www.facebook.com/',
     '<path d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/>'),
    ('Pinterest', 'https://www.pinterest.com/',
     '<path d="M12.017 0C5.396 0 .029 5.367.029 11.987c0 5.079 3.158 9.417 7.618 11.162-.105-.949-.199-2.403.041-3.439.219-.937 1.406-5.957 1.406-5.957s-.359-.72-.359-1.781c0-1.663.967-2.911 2.168-2.911 1.024 0 1.518.769 1.518 1.688 0 1.029-.653 2.567-.992 3.992-.285 1.193.6 2.165 1.775 2.165 2.128 0 3.768-2.245 3.768-5.487 0-2.861-2.063-4.869-5.008-4.869-3.41 0-5.409 2.562-5.409 5.199 0 1.033.394 2.143.889 2.741.099.12.112.225.085.345-.09.375-.293 1.199-.334 1.363-.053.225-.172.271-.401.165-1.495-.69-2.433-2.878-2.433-4.646 0-3.776 2.748-7.252 7.92-7.252 4.158 0 7.392 2.967 7.392 6.923 0 4.135-2.607 7.462-6.233 7.462-1.214 0-2.354-.629-2.758-1.379l-.749 2.848c-.269 1.045-1.004 2.352-1.498 3.146 1.123.345 2.306.535 3.55.535 6.607 0 11.985-5.365 11.985-11.987C23.97 5.39 18.592.026 11.985.026L12.017 0z"/>'),
)
PIE_REDES = ('      <div class="pie-redes">\n        <p class="pie-redes-t" id="pie-redes-t">Síguenos en redes</p>\n'
             '        <ul aria-labelledby="pie-redes-t">'
             + ''.join('<li><a href="%s" aria-label="Historias que Habitan en %s"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">%s</svg></a></li>' % (u, n, svg)
                       for n, u, svg in REDES)
             + '</ul>\n        <span class="pendiente">[POR CONFIRMAR: enlace de la cuenta de la tienda en cada red]</span>\n      </div>\n')


# ---------------------------------------------------------------- Pie con el boletín
def _col(titulo, enlaces):
    return ('      <div><h2 class="pie-h">%s</h2><ul>%s</ul></div>\n'
            % (titulo, ''.join('<li><a href="%s"%s>%s</a></li>' % (u, ' data-wa' if u == '#wa' else '', t) for t, u in enlaces))).replace('href="#wa"', 'href="#"')


# Identidad de quien vende y responde por los datos (los dio el negocio, 15/12/2026). Única fuente: de aquí salen el aviso común, el pie,
# Términos y Tratamiento de datos. Copia que no la lee: prototipos/quiz-orientacion.html (si cambia, cambiarla también).
# Se escriben tal como los dio el negocio; deben coincidir con el RUT. Antes: «[nombre completo o razón social]», «[NIT]» y «[dirección]».
NOMBRE_LEGAL = 'Paula Andrea Heredia Diaz'
NIT = '1019080941-8'
DIRECCION = 'Calle 152 B # 73-26'


def junto(dato):
    """Un dato que no se parte al final del renglón (el NIT se cortaba en el guion)."""
    return '<span class="junto">' + dato + '</span>'



# Aviso común de datos (Políticas HqH v0.5, módulo 04 «Autorizaciones y avisos para formularios», 15/12/2026). Va completo
# antes de las casillas de autorización. La plantilla de fichas lo recibe en sincronizar() y la bienvenida del inicio lo lee de aquí; la copia de
# prototipos/quiz-orientacion.html se cambia a mano. prototipos/pago.html ya no lo usa: lleva el aviso compacto
# «Privacidad de tus datos» en el paso 1 (el negocio, 15/12/2026; antes tenía una copia de este aviso).
# Responsable: «Historias que Habitan» (el negocio, 15/12/2026: «en estos responsables pues es historias que habitan y miembros»).
# Antes: «[Responsable]» y «[responsable]» (reemplazado el 15/12/2026).
AVISO_COMUN = 'Historias que Habitan, NIT ' + junto(NIT) + ', ' + junto(DIRECCION) + ', Bogotá, <a href="mailto:contactanos@historiasquehabitan.com">contactanos@historiasquehabitan.com</a>, +57 301 527 8569, tratará tus datos para el propósito que se indica a continuación. Puedes acceder, actualizar, corregir, pedir prueba, conocer el uso, solicitar supresión o revocar cuando proceda y acudir a la SIC tras agotar el trámite ante nosotros. Responder preguntas sobre datos sensibles o de menores es facultativo. Consulta la <a href="politica-de-datos.html">Política de tratamiento de datos personales</a> y ejerce tus derechos en contactanos@historiasquehabitan.com.'


# Pie. El 15/12/2026 salió «Lámparas» de la columna Tienda («quita lamparas del footer»); sigue en el menú.
FOOTER = '''<footer class="pie">
  <div class="ancho">
    <div class="pie-cols">
      <div class="pie-invita">
        <h2 class="pie-invita-t">Precios especiales solo para suscriptores</h2>
        <p>Y te avisamos cuando lleguen piezas nuevas.</p>
        <button type="button" class="boton secundario pie-invita-b" data-abrir-suscribir aria-haspopup="dialog">Quiero los precios especiales</button>
      </div>
''' + _col('Tienda', [('Ver todos los artículos', 'tienda.html'), ('Lo nuevo', 'lo-nuevo.html'), ('Precios especiales', 'descuentos.html'), ('Colecciones', 'colecciones.html'), ('Por mayor', 'por-mayor.html')]) \
  + _col('Ayuda', [('Envíos', 'envios.html'), ('Cambios y garantía', 'cambios-y-garantia.html'), ('Reportar una pieza rota', 'pieza-rota.html'), ('Seguir mi pedido', 'seguimiento.html'), ('Preguntas frecuentes', 'preguntas.html'), ('Ayuda por WhatsApp', '#wa')]) \
  + _col('Tu cuenta', [('Mi cuenta', 'cuenta.html'), ('Mis favoritos', 'favoritos.html'), ('Avisos de llegada', 'favoritos.html#avisos')]) \
  + _col('La marca', [('Nosotros', 'nosotros.html'), ('Historias', 'historias.html'), ('Términos y condiciones', 'terminos.html'), ('Tratamiento de datos', 'politica-de-datos.html'), ('Política de cookies', 'politica-de-cookies.html')]) + '''    </div>
    <div class="pie-legal">
      <a class="pie-logo" href="inicio.html"><img src="marca/logo-recortado-tinta.svg" width="131" height="96" alt="Historias que Habitan, ir al inicio" loading="lazy"></a>
      <p class="pie-lema">Objetos que se vuelven herencia.</p>
''' + PIE_REDES + '''      <p>Historias que Habitan · Decoración y objetos para el hogar · Bogotá, con envíos a todo Colombia</p>
      <p>''' + NOMBRE_LEGAL + ' · ' + junto('NIT ' + NIT) + ''' · <a href="mailto:contactanos@historiasquehabitan.com">contactanos@historiasquehabitan.com</a></p>
      <p>Superintendencia de Industria y Comercio: <a href="https://www.sic.gov.co" rel="noopener">www.sic.gov.co</a></p>
    </div>
  </div>
  <dialog class="suscribir" id="suscribirse" aria-labelledby="sus-t">
    <!-- Misma ventana que la bienvenida del inicio: foto, dos columnas en computador y un enlace corto a la política
         (19/12/2026, el negocio mostró esta ventana con el aviso largo: «así se ve el modal») -->
    <div class="sus-foto"><img src="fotos/escenas/sala-escena-m.webp" alt="" width="900" height="900" loading="lazy" decoding="async"></div>
    <div class="sus-cuerpo">
    <div class="sus-cab">
      <h2 id="sus-t">Precios especiales solo para suscriptores</h2>
      <button class="boton-icono" type="button" data-cerrar-suscribir aria-label="Cerrar">''' + I_CERRAR + '''</button>
    </div>
    <form class="pie-form" novalidate data-boletin>
      <div class="pf-campos"><div class="pf-campo"><label for="pf-correo">Correo electrónico</label>
        <input id="pf-correo" name="correo" type="email" autocomplete="email" inputmode="email" spellcheck="false" autocapitalize="off" aria-describedby="pf-e-correo"><div id="pf-e-correo" role="alert"></div></div>
      <div class="pf-campo"><label for="pf-celular">Celular para WhatsApp</label>
        <input id="pf-celular" name="celular" type="tel" autocomplete="tel-national" inputmode="tel" aria-describedby="pf-e-celular"><div id="pf-e-celular" role="alert"></div></div></div>
      <p class="pf-politica">Mira cómo tratamos tus datos en la <a href="politica-de-datos.html">Política de tratamiento de datos personales</a>.</p>
      <label class="pf-casilla"><input type="checkbox" id="pf-novedades-correo" name="novedades-correo" aria-describedby="pf-e-datos"><span>Quiero recibir novedades y ofertas de Historias que Habitan por correo. Puedo retirarme con el enlace de cada mensaje.</span></label>
      <label class="pf-casilla"><input type="checkbox" id="pf-novedades-wa" name="novedades-wa" aria-describedby="pf-e-datos"><span>Quiero recibir novedades y ofertas de Historias que Habitan por WhatsApp. Puedo responder «No quiero recibir novedades».</span></label>
      <div id="pf-e-datos" role="alert"></div>
      <button type="submit" class="pf-boton">Quiero los precios especiales</button>
      <p class="pf-chica">Puedes darte de baja cuando quieras.</p>
    </form>
    <div class="pf-ok" tabindex="-1" hidden><p class="pf-ok-t">Listo, ya te llegarán los precios especiales</p><p class="pf-ok-d"></p>
      <form class="pie-mas" novalidate>
        <p class="pie-mas-t">Si quieres, cuéntanos un poco más</p>
        <div class="pf-campo"><label for="pf-nombre">Tu nombre <small>(opcional)</small></label>
          <input id="pf-nombre" name="nombre" type="text" autocomplete="given-name"></div>
        <div class="pf-campo"><label for="pf-empresa">Empresa <small>(opcional)</small></label>
          <input id="pf-empresa" name="empresa" type="text" autocomplete="organization" aria-describedby="pf-a-empresa"><span class="pf-ayuda" id="pf-a-empresa">Si compras para un negocio, así te contamos también los precios al por mayor.</span></div>
        <button type="submit" class="pf-boton">Guardar</button>
        <button type="button" class="pf-boton sec" data-cerrar-suscribir>Seguir mirando</button>
      </form>
    </div>
    </div>
  </dialog>
</footer>
'''

# Aviso de cookies, WhatsApp flotante y avisos para lectores de pantalla: van con el pie en todas las páginas
I_WA = ('<svg class="icono" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5a8.5 8.5 0 0 0-7.3 12.85L3.5 20.5l4.3-1.1A8.5 8.5 0 1 0 12 3.5Z"/>'
        '<path d="M9.2 8.6c-.3 2.9 2.3 5.8 5.3 6.2l1-1.3-1.7-1-.7.7c-.9-.4-1.7-1.2-2.1-2.1l.7-.7-1-1.7z"/></svg>')
# Aviso de cookies (15/12/2026): texto y botones de «Autorizaciones y avisos para formularios» (Políticas HqH v0.5, módulo 04):
# «Solo necesarias» · «Configurar» · «Aceptar todas» con el mismo peso; el panel trae medición y publicidad apagadas y «Guardar
# preferencias». Antes: dos botones, «Solo las necesarias» y «Aceptar todas» (reemplazado el 15/12/2026). La lógica está en base.js.
EXTRAS = '''<div class="cookies" id="cookies" role="region" aria-label="Aviso de cookies" hidden>
  <p>Usamos tecnologías necesarias para el carrito, el pago y la seguridad. Con tu permiso, medimos visitas y resultados de anuncios. Puedes decidir por separado y cambiar tu elección cuando quieras. Consulta la <a href="politica-de-cookies.html">Política de cookies</a> y el <a href="politica-de-datos.html">aviso de Historias que Habitan</a>.</p>
  <div class="cookies-botones"><button class="boton secundario" type="button" data-cookies="necesarias">Solo necesarias</button><button class="boton secundario" type="button" data-cookies-configurar aria-expanded="false" aria-controls="cookies-panel">Configurar</button><button class="boton secundario" type="button" data-cookies="todas">Aceptar todas</button></div>
  <fieldset class="cookies-panel" id="cookies-panel" hidden>
    <legend>Elige qué permite</legend>
    <label class="casilla"><input type="checkbox" checked disabled><span>Necesarias: carrito, pago, seguridad y tu elección. Siempre activas.</span></label>
    <label class="casilla"><input type="checkbox" name="medicion"><span>Medición: visitas, páginas, búsquedas y compras.</span></label>
    <label class="casilla"><input type="checkbox" name="publicidad"><span>Publicidad: qué anuncios traen visitas o compras.</span></label>
    <button class="boton secundario" type="button" data-cookies-guardar>Guardar preferencias</button>
  </fieldset>
</div>
<a class="wa-flotante" href="#" data-wa aria-label="Ayuda por WhatsApp">''' + I_WA + '''</a>
<p id="aviso-proto" hidden style="position:fixed;left:16px;right:88px;bottom:16px;z-index:30;max-width:420px;background:var(--tinta);color:var(--hueso);padding:12px 16px;border-radius:6px;font-size:.9375rem">Prototipo: esta página todavía no existe.</p>
<p class="oculto-visual" id="anuncio" aria-live="polite"></p>
'''

# ---------------------------------------------------------------- Estilos nuevos (van después de los de base.css)
SITIO_CSS = r'''/* ===== Sitio: cabecera, atajos, menú, favoritos y pie con boletín (herramientas/sitio.py) ===== */
[hidden]{display:none!important}
/* El menú cerrado no se ve nunca, aunque la página use otra clase .panel (la galería del inicio la usa) */
dialog.panel:not([open]){display:none!important}
#menu:modal{position:fixed;flex:none}
.cabecera .ancho{display:flex;align-items:center;gap:0;min-height:64px}
.marca{margin-right:auto;max-width:10em;line-height:1.3;padding:0 var(--s2)}
.utiles{display:flex;align-items:center;gap:4px}
.util{position:relative;display:inline-flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-width:54px;min-height:56px;padding:4px 2px;background:none;border:0;border-radius:2px;color:var(--tinta);font:500 .8125rem/1.15 var(--texto);text-decoration:none;cursor:pointer}
.util:hover{background:var(--suave)}
.util .icono{width:24px;height:24px}
.util .u-txt{white-space:nowrap}   /* «Mi cuenta» (con sesión) no se parte en dos líneas: cabe en 360 px y aún sobran 36 px (11/12/2026) */
.util .contador{top:2px;right:calc(50% - 24px)}
/* Celular y tableta: Menú, Ingresar, Favoritos y Carrito llevan su palabra de 13 px bajo el ícono (decidido el 07/12/2026:
   un ícono solo no se reconoce). Áreas de 48 × 52 px con 4 px entre ellas. Para que las palabras no se toquen y la fila
   quepa en 360 px, el logo pierde su margen hasta 419 px y baja a 23 px de alto hasta 374 px */
@media (max-width:959px){
  .cabecera .ancho{gap:var(--s1)}
  .utiles{gap:4px}
  .cabecera .util{min-width:48px;min-height:52px;padding:2px}
  .utiles .util .contador{top:0;right:calc(50% - 22px)}
}
@media (max-width:419px){.cabecera .marca{padding:0}}
@media (max-width:374px){.cabecera .marca img{height:23px}}
.u-largo{display:none}
.solo-escritorio{display:none!important}
.icono.chico{width:18px;height:18px}
/* Atajos de celular y tableta: botones de verdad, todos con la misma letra (Jost). Lo nuevo en champaña y Precios especiales
   en borgoña suave: se distinguen por el color, no por otra tipografía */
.atajos{background:var(--hueso);border-bottom:1px solid var(--perla)}
/* Cuatro atajos en 2 × 2, de 44 px: todos se ven sin deslizar (decidido el 07/12/2026) */
.atajos .ancho{display:grid;grid-template-columns:1fr 1fr;gap:var(--s2);padding-top:var(--s2);padding-bottom:var(--s2)}
.atajo{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:44px;padding:4px 12px;border:0;border-radius:2px;background:var(--suave);color:var(--tinta);font:400 .9375rem/1.2 var(--texto);text-align:center;text-decoration:none;cursor:pointer;transition:background-color 160ms ease-out,color 160ms ease-out}
.atajo:hover{background:var(--oatmeal)}
.atajo[aria-current]{background:var(--tinta);color:var(--hueso)}
/* Precios especiales se distingue solo por el color de la letra (borgoña); Lo nuevo va como los demás */
:is(.atajo-desc,.nav-escritorio .nav-desc,.menu-dest.desc):not([aria-current]){color:var(--borgona);font-weight:500}
/* Menú lateral: arriba los dos botones; abajo, cada grupo con su título pequeño y filas iguales en Jost, con flecha */
.menu-destacados{display:grid;grid-template-columns:1fr 1fr;gap:var(--s2);margin:0 0 var(--s5)}
.menu-dest{display:flex;align-items:center;justify-content:center;min-height:52px;padding:0 var(--s3);border:0;border-radius:2px;background:var(--suave);color:var(--tinta);font:400 1.0625rem/1.2 var(--texto);text-decoration:none;transition:background-color 160ms ease-out}
.menu-dest:hover{background:var(--oatmeal)}
#menu .menu-titulo{margin:var(--s6) 0 var(--s1)}
#menu .menu-lista{margin:0}
#menu .menu-lista.menu-primero{margin-top:var(--s5)}
#menu nav>.menu-lista.menu-primero:first-child{margin-top:0}
#menu .menu-lista a{justify-content:space-between;gap:var(--s3);min-height:56px;font:400 1.0625rem/1.3 var(--texto);color:var(--tinta)}
#menu .menu-lista a.menu-desc{color:var(--borgona);font-weight:500}
#menu .menu-lista a.menu-todo{font-weight:500}
/* Lo secundario (cuenta, pedido, ayuda, por mayor) como enlaces pequeños al pie del menú */
#menu .menu-pie{list-style:none;margin:var(--s6) 0 0;padding:var(--s4) 0 0;border-top:1px solid var(--perla);display:grid;grid-template-columns:1fr 1fr;gap:0 var(--s4)}
#menu .menu-pie a{display:flex;align-items:center;min-height:44px;color:var(--cafe-humo);font-size:.9375rem;text-decoration:none}
#menu .menu-pie a:hover{color:var(--tinta);text-decoration:underline;text-underline-offset:3px}
#menu .menu-lista a::after{content:"";flex:none;width:7px;height:7px;margin-right:6px;border-right:1.5px solid var(--cafe-humo);border-bottom:1.5px solid var(--cafe-humo);rotate:-45deg}
#menu .menu-lista a[aria-current]{font-weight:500}
#menu .menu-lista a.sub{padding-left:var(--s4);font-size:1rem;color:var(--cafe-humo)}
/* Favoritos: el corazón sobre la foto de cada pieza */
.tarjeta{position:relative}
/* Un recuadro quieto del color del papel, con el mismo canto recto de los botones; sin sombra flotante */
.fav{position:absolute;top:var(--s2);right:var(--s2);z-index:3;width:44px;height:44px;display:grid;place-items:center;padding:0;border:1px solid rgba(49,38,32,.16);border-radius:2px;background:rgba(251,250,249,.92);color:var(--tinta);cursor:pointer;transition:background-color 160ms ease-out,border-color 160ms ease-out}
.fav:hover{background:var(--hueso);border-color:var(--tinta)}
.fav svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linejoin:round}
.fav[aria-pressed=true]{color:var(--borgona)}
.fav[aria-pressed=true] svg{fill:currentColor}
.tarjeta:has(.fav) .chips{top:60px}
/* En la ficha: botón con texto, grande y con borde */
.fav-ficha{display:inline-flex;align-items:center;justify-content:center;gap:var(--s2);width:100%;min-height:52px;margin-top:var(--s3);padding:0 var(--s5);border:2px solid var(--tinta);border-radius:2px;background:transparent;color:var(--tinta);font:500 1rem/1.2 var(--texto);cursor:pointer}
.fav-ficha:hover{background:var(--suave)}
.fav-ficha svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linejoin:round}
.fav-ficha[aria-pressed=true]{border-color:var(--borgona);color:var(--borgona)}
.fav-ficha[aria-pressed=true] svg{fill:currentColor}
@media (prefers-reduced-motion:no-preference){
  .fav[aria-pressed=true] svg,.fav-ficha[aria-pressed=true] svg{animation:latido 320ms var(--curva)}
  @keyframes latido{50%{transform:scale(1.2)}}
}
/* Pie con el boletín */
.pie{display:block;margin-top:var(--s8);border-top:1px solid var(--perla);padding:0 0 calc(var(--s8) + var(--s6));font-size:.9375rem;color:var(--cafe-humo)}
/* Invitación al boletín, dentro del pie: una línea, un botón; el formulario abre en una ventana */
.pie-invita{grid-column:1/-1;display:flex;flex-direction:column;align-items:flex-start;gap:var(--s2);padding-bottom:var(--s5);border-bottom:1px solid var(--perla)}
.pie .pie-invita-t{margin:0;font:600 1.625rem/1.15 var(--titulo);color:var(--tinta)}
.pie-invita p{margin:0;max-width:34ch;color:var(--cafe-humo)}
.pie-invita .boton{margin-top:var(--s2)}
/* Ventana de suscripción: centrada en escritorio, hoja desde abajo en celular */
.suscribir{width:min(480px,calc(100% - 32px));max-height:calc(100dvh - 32px);margin:auto;padding:0;border:0;border-radius:2px;background:var(--hueso);color:var(--tinta);box-shadow:0 16px 40px rgba(49,38,32,.18);overflow:auto;overscroll-behavior:contain}
.suscribir:not([open]){display:none}
.suscribir::backdrop{background:rgba(49,38,32,.48)}
.sus-cab{display:flex;align-items:flex-start;justify-content:space-between;gap:var(--s3);margin-bottom:var(--s4)}
.sus-cab h2{margin:0;padding-top:6px;font:600 1.75rem/1.15 var(--titulo)}
.suscribir .pf-ok{background:var(--suave)}
@media (max-width:599px){.suscribir{width:100%;max-width:none;max-height:92dvh;margin:auto 0 0;border-radius:12px 12px 0 0}}
/* Como la bienvenida del inicio (19/12/2026): franja de foto arriba en celular; en computador foto a la izquierda,
   formulario a la derecha con los dos campos en una fila y un enlace corto a la política */
.suscribir[open]{display:grid}
.sus-foto{position:relative;height:144px;overflow:hidden;background:var(--oatmeal)}
.sus-foto img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 64%}
.sus-cuerpo{padding:var(--s5)}
.pf-politica{margin:var(--s1) 0 var(--s3);font-size:.9375rem;line-height:1.5;color:var(--cafe-humo)}
.pf-politica a,.pie .pf-politica a{display:inline;min-height:0;color:inherit;text-decoration:underline;text-underline-offset:3px}
@media (min-width:760px){
  .suscribir{width:min(920px,100% - 48px);max-width:none;overflow:hidden}
  .suscribir[open]{grid-template-columns:minmax(0,38fr) minmax(0,62fr)}
  .sus-foto{height:auto}
  .sus-foto img{position:absolute;inset:0;object-position:80% 50%}
  .sus-cuerpo{max-height:calc(100dvh - 32px);overflow-y:auto;overscroll-behavior:contain;padding:var(--s6) var(--s6) var(--s5)}
  .pf-campos{display:grid;grid-template-columns:1fr 1fr;gap:0 var(--s3)}
  .suscribir .pf-boton{width:auto}
}
.pf-campo{margin-bottom:var(--s3)}
.pf-campo label{display:block;margin-bottom:var(--s1);font-weight:500;color:var(--tinta)}
.pf-campo label small{font-weight:400;font-size:.9375rem;color:var(--mocha)}
.pf-campo input{width:100%;min-height:48px;padding:var(--s3) var(--s4);font:inherit;color:var(--tinta);background:#fff;border:1px solid var(--cafe-humo);border-radius:2px}
.pf-campo [aria-invalid=true]{border-color:var(--error);box-shadow:inset 0 0 0 1px var(--error)}
.pf-ayuda{display:block;margin-top:var(--s1);font-size:.9375rem;color:var(--mocha)}
.pf-casilla{display:flex;gap:var(--s3);align-items:flex-start;min-height:44px;padding:var(--s1) 0;color:var(--tinta);cursor:pointer}
.pf-casilla input{flex:none;width:22px;height:22px;margin:1px 0 0;accent-color:var(--tinta)}
.pf-casilla a,.pie .pf-casilla a{display:inline;min-height:0}
.aviso-datos{font-size:.9375rem;line-height:1.5;color:var(--cafe-humo);margin:var(--s3) 0;max-width:68ch}
.aviso-datos a,.pie .aviso-datos a{color:inherit;text-decoration:underline;display:inline;min-height:0}
.pf-error{display:flex;gap:var(--s2);margin:var(--s1) 0 var(--s2);padding:var(--s2) var(--s3);font-size:.9375rem;color:var(--error);background:var(--error-fondo);border-radius:2px}
.pf-error::before{content:"!";flex:none;width:18px;height:18px;display:grid;place-content:center;font-weight:500;font-size:.75rem;border:1.5px solid currentColor;border-radius:50%}
.pf-boton{display:inline-flex;align-items:center;justify-content:center;width:100%;min-height:52px;margin-top:var(--s3);padding:0 var(--s6);font:500 1rem/1.25 var(--texto);letter-spacing:.005em;border:1px solid var(--tinta);border-radius:2px;background:var(--tinta);color:var(--hueso);cursor:pointer}
.pf-boton:hover{background:#3E322B}
/* Segundo botón: del mismo tamaño que el principal y con borde (el negocio quiere que se reconozca como botón) */
.pf-boton.sec{background:transparent;color:var(--tinta);border-width:2px}
.pf-boton.sec:hover{background:var(--suave)}
/* Paso 2 (ya suscrito): nombre y empresa opcionales, bajo una línea; los botones se apilan a todo el ancho */
.pie-mas{margin-top:var(--s5);padding-top:var(--s4);border-top:1px solid var(--perla);text-align:left}
.pie .pie-mas-t{margin:0 0 var(--s3);font-weight:500;color:var(--tinta)}
.pie .pf-chica{margin-top:var(--s2);font-size:.9375rem;color:var(--mocha)}
.pf-ok{padding:var(--s5);background:var(--hueso);border-radius:6px;color:var(--tinta)}
.pf-ok:focus{outline:2px solid var(--tinta);outline-offset:3px}
.pie .pf-ok-t{font:600 1.5rem/1.2 var(--titulo)}
.pie .pf-ok-d{margin-top:var(--s2)}
.pie-cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s5) var(--s4);padding:var(--s7) 0 var(--s5)}
.pie-h{margin-bottom:var(--s2);font:500 .8125rem/1.3 var(--texto);letter-spacing:.12em;text-transform:uppercase;color:var(--tinta)}
.pie .pie-cols ul{display:block;margin:0;padding:0;list-style:none}
.pie-cols a{display:flex;align-items:center;min-height:44px;color:var(--tinta);text-decoration:none}
.pie-cols a:hover{text-decoration:underline;text-underline-offset:3px}
.pie-legal{padding-top:var(--s4);border-top:1px solid var(--perla)}
.pie-legal p{margin:0 0 var(--s2)}
.pie-legal a{display:inline;min-height:0}
/* Botones de compra (ficha, barra, carrito, pago): champaña de la marca con canto ocre de 1,5 px.
   Letra tinta (10,7:1), plano: sin sombra ni brillo (11/12/2026); al pasar el cursor se entona */
.boton.comprar{background:#F4D9A0;border-color:#B8862B;border-width:1.5px;color:var(--tinta);font-weight:500;transition:background-color 180ms ease-out,border-color 180ms ease-out,scale 160ms cubic-bezier(0.23, 1, 0.32, 1)}
.boton.comprar:hover{background:#EDCB85;border-color:#9C6F22}
/* Todo lo que se toca responde al pasar el cursor (11/12/2026); también en el inicio, que no carga base.css entero */
@media (hover:hover){
  .boton:hover{background:#3E322B;border-color:#3E322B}
  :is(.boton.sec2,.boton.secundario):hover{background:var(--oatmeal)}
  :is(.hero,.temporada,.visor-inicio) .boton:hover,.boton.grande:hover{background:var(--oatmeal);border-color:var(--oatmeal)}
  .hero .boton.sec2:hover{background:rgba(251,250,249,.14);border-color:var(--hueso)}
  .chips a:hover{background:rgba(251,250,249,.14)}
  .abrir:hover{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}
  details>summary:hover{text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
  :is(.enlace,.enlace-boton,.migas a,.pie-legal a,.faq a,.doc a,main p a:not([class])):hover{text-decoration-thickness:2px}
  :is(.nueva,.combinan li) a:hover h3{text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
  .vistas button:not([aria-pressed="true"]):hover{background:var(--suave)}
}
/* Fotos de las tarjetas: el acercamiento al pasar el cursor queda dentro del marco */
.rejilla:not(.estanteria) .tarjeta .foto,.combinan .foto,.blog-foto,.cierre-foto{overflow:hidden}
@media (min-width:960px){
  .atajos{display:none}
  .solo-escritorio{display:inline-flex!important}
  .solo-movil{display:none!important}
  .cabecera .ancho{min-height:72px}
  .marca{max-width:none;margin-right:var(--s5)}
  .u-corto{display:none}.u-largo{display:inline}
  .nav-escritorio{display:flex;align-items:center;gap:var(--s3);margin-right:auto}
  .nav-escritorio a,.nav-escritorio button{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0;font:inherit;color:inherit;background:none;border:0;text-decoration:none;cursor:pointer;white-space:nowrap}
  .nav-escritorio a,.nav-escritorio button{position:relative}
  .nav-escritorio a::after,.nav-escritorio button::after{content:"";position:absolute;left:0;right:0;bottom:9px;height:1px;background:currentColor;transform:scaleX(0);transform-origin:left;transition:transform 240ms cubic-bezier(.2,.7,.2,1)}
  .nav-escritorio a:hover::after,.nav-escritorio button:hover::after{transform:scaleX(1)}
  .nav-escritorio a[aria-current]::after{transform:scaleX(1);height:2px}
  .nav-escritorio{gap:var(--s5)}
  .util{min-width:66px}
  .pf-boton{width:auto}
  .pie-cols{grid-template-columns:minmax(0,1.5fr) repeat(4,minmax(0,1fr));column-gap:var(--s5)}
  .pie-invita{grid-column:auto;padding:0 var(--s5) 0 0;border-bottom:0;border-right:1px solid var(--perla)}
}
/* Escritorio ancho: ícono y palabra en línea, a 15 px, como en una tienda de barrio con letrero */
@media (min-width:1200px){
  .util{flex-direction:row;gap:8px;min-width:0;min-height:48px;padding:0 10px;font:400 .9375rem/1 var(--texto)}
  .util .icono{width:22px;height:22px}
  .util .contador{top:6px;right:auto;left:24px}
}
@media (min-width:960px) and (max-width:1199px){
  .nav-escritorio .nav-opcional{display:none}
  .nav-escritorio{gap:var(--s3)}
  .util .u-txt{display:none}
  .util{min-width:48px;min-height:48px}
  .util .contador{right:2px}
}
@media (max-width:359px){.util .u-txt{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}.cabecera .util{min-width:44px;min-height:48px;padding:0}.utiles{gap:0}.cabecera .marca img{height:22px}}
/* Con «reducir movimiento», el menú lateral abre sin deslizarse y el subrayado de la navegación aparece sin trazarse (en todas las páginas, el inicio incluido) */
@media (prefers-reduced-motion:reduce){
  #menu[open]{animation:none}
  .nav-escritorio a::after,.nav-escritorio button::after{transition:none}
}

'''
ALTA_CSS = r'''
/* ===== Alta fidelidad: logo, fotos y detalles (herramientas/fotos.py y alta_fidelidad.py) ===== */
/* Botones: al presionar ceden un poco (0,97 en 160 ms, salida fuerte), como un botón de verdad; los secundarios con un trazo que se ve */
@media (prefers-reduced-motion:no-preference){
  :is(.boton,.pf-boton,.bv-boton,.agregar,.ver-todo a,.nuevo-cta,.fav-ficha,.arco-cta,.atajo,.menu-dest,.fav,.fav-foto,.util,.boton-icono,.cantidad button){transition-property:background-color,border-color,color,scale;transition-duration:160ms;transition-timing-function:ease-out,ease-out,ease-out,cubic-bezier(0.23, 1, 0.32, 1)}
  :is(.boton,.pf-boton,.bv-boton,.agregar,.ver-todo a,.nuevo-cta,.fav-ficha,.atajo,.menu-dest,.fav,.fav-foto,.util,.boton-icono,.cantidad button):active{scale:.97}
}
:is(.boton.secundario,.boton.sec2,.ver-todo a,.agregar){border-width:1.5px}
/* Foco de teclado: el ámbar quemado que el sistema de diseño reserva para el anillo de foco (en fondos oscuros, champaña) */
:focus-visible{outline-color:#C8792C}
html{-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale}
h1,h2,h3{text-wrap:balance}
p,li,dd{text-wrap:pretty}
::selection{background:var(--champagne);color:var(--tinta)}
.precio,.nuevo-precio,.contador,.p{font-variant-numeric:tabular-nums}
/* Logo: el logotipo del logo aprobado, sin la H, para que se lea en la cabecera (la H va en el pie y en las piezas impresas) */
.marca{display:inline-flex;align-items:center;min-height:48px;max-width:none}
.marca img{display:block;width:auto;height:26px}
/* Cierre del pie: el logo completo firma la página, centrado, con el eslogan del manual; debajo, lo legal en voz baja */
.pie .pie-legal{display:flex;flex-direction:column;align-items:center;text-align:center;padding-top:var(--s7);border-top:1px solid var(--perla)}
.pie-logo{display:inline-block;width:max-content;padding:var(--s2)}
.pie-logo img{display:block;width:auto;height:96px}
.pie .pie-lema{margin:var(--s3) 0 var(--s5);font:italic 500 1.375rem/1.3 var(--titulo);color:var(--tinta)}
/* Redes sociales: cuatro íconos de una tinta en círculos de 48 px, bajo el lema (14/12/2026) */
.junto{white-space:nowrap}
.pie-redes{display:flex;flex-direction:column;align-items:center;gap:var(--s2);margin:0 0 var(--s6)}
.pie .pie-legal .pie-redes-t{margin:0;font:500 .8125rem/1.3 var(--texto);letter-spacing:.12em;text-transform:uppercase;color:var(--tinta)}
.pie .pie-redes ul{display:flex;flex-wrap:wrap;justify-content:center;gap:var(--s3);margin:0;padding:0;list-style:none}
.pie .pie-redes a{display:inline-flex;align-items:center;justify-content:center;width:48px;height:48px;border:1px solid var(--perla);border-radius:50%;color:var(--tinta);transition:color var(--dur) var(--curva),border-color var(--dur) var(--curva)}
.pie-redes svg{width:22px;height:22px;fill:currentColor}
@media (hover:hover) and (pointer:fine){.pie .pie-redes a:hover{color:var(--borgona);border-color:currentColor}}
.pie .pie-legal p:not(.pie-lema,.pie-redes-t){max-width:62ch;margin:0 0 var(--s2);font-size:.9375rem;color:var(--cafe-humo);text-wrap:balance}.pie-notas{display:inline;min-height:0;padding:0;border:0;background:none;color:var(--tinta);font:inherit;line-height:inherit;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
@media (min-width:960px){
  .marca img{height:34px}
  .pie-logo img{height:112px}
}
/* Fotos: llenan su recuadro; un filo negro muy suave las separa del fondo claro */
.foto:has(> .foto-img),.con-foto,.mini:has(> .foto-img){position:relative;overflow:hidden}
.foto-img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;background:var(--suave);outline:1px solid rgb(0 0 0 / .06);outline-offset:-1px}
.foto-detalle{scale:1.9;object-position:50% 45%}
.tarjeta .foto:has(> .foto-img),.nuevo-foto:has(> .foto-img){background:var(--suave)}
@media (prefers-reduced-motion:no-preference){
  .foto-img{transition:scale 600ms cubic-bezier(.2,.7,.2,1)}
}
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){
  :is(.tarjeta,.nueva) a:hover .foto-img,.guias a:hover .foto-img,.arcos-foto a:hover .foto-img{scale:1.045}
}
/* Categorías del inicio: el arco conserva su color arriba, con el nombre; la foto ocupa la parte de abajo, de lado a lado */
/* Categorías del inicio: la pieza va recortada, sin fondo, de pie en la base del arco (el dibujo hasta tener el recorte) */
.arco-img .recorte-img{display:block;width:100%;height:100%;object-fit:contain;object-position:50% 100%}
/* Estanterías (tienda e inicio): en la vista de repisas va la pieza recortada, sin fondo, apoyada en la repisa
   (el recorte del negocio o, mientras tanto, el dibujo); en la cuadrícula, la foto */
.sin-fondo{display:none}
.estanteria .tarjeta .foto:has(> .sin-fondo){overflow:visible;background:none;min-height:0}
.estanteria .tarjeta .foto:has(> .sin-fondo) > .foto-img{display:none}
.estanteria .tarjeta .sin-fondo{display:flex;align-items:flex-end;justify-content:center;width:100%;height:100%}
/* Sin recorte ni dibujo (la tienda en Shopify mientras las piezas no tienen recorte, 20/12/2026): la foto, con su fondo,
   se apoya en la repisa como un cuadro. La caja no recorta, porque la repisa cuelga debajo de ella y quedaba oculta; por
   eso aquí la foto no se acerca al pasar el cursor (se saldría de su caja): basta el subrayado del nombre. */
.estanteria .tarjeta .foto:not(:has(> .sin-fondo)){overflow:visible}
.estanteria .tarjeta a:hover .foto:not(:has(> .sin-fondo)) > .foto-img{scale:none}
.sin-fondo .recorte-img{position:relative;z-index:1;display:block;width:auto;height:86%;max-width:100%;object-fit:contain;object-position:50% 100%;translate:0 7px}
/* Lo nuevo y el cierre: la escena es una foto */
.nuevo-escena:has(> .escena-img){background:var(--mocha)}
.nuevo-escena .escena-img{outline:0}
.cierre2-img .foto-img{outline:0}
.con-foto{background:var(--suave)!important;animation:none!important}
/* Carrito y pago: la miniatura de cada pieza */
.mini .foto-img{outline-offset:-1px}

/* ===== Vista para el cliente: sin las notas de estructura. ?notas las muestra y ?notas=0 las oculta ===== */
html:not(.ver-notas) :is(.nota,.proto,.pend-foto,.nota-foto,.cierre2-nota,.bv-proto,.escenario3d .etq){display:none!important}
html:not(.ver-notas) .pendiente{display:none!important}
html:not(.ver-notas) dd:has(> .pendiente)::after{content:"Por confirmar";color:var(--cafe-humo);font-style:italic}
html.captura :is(#cookies,.wa-flotante,#bienvenida,#aviso-proto){display:none!important}
'''
SITIO_CSS += ALTA_CSS
SITIO_CSS += FLECHAS_CSS

# Curvas de movimiento (skill emil:animate, 12/12/2026). Amplían los tokens; --curva y --dur siguen igual.
# --curva-sale: lo que entra o se asienta (salida fuerte). --curva-mueve: lo que se desplaza en pantalla (hoy sin
# uso: el revelado de las fotos del inicio, que la usaba, se quitó el 13/12/2026). La pulsación de los botones ya está en ALTA_CSS.
CURVAS_CSS = r'''/* ===== Curvas de movimiento (herramientas/sitio.py) ===== */
:root{--curva-sale:cubic-bezier(.23,1,.32,1);--curva-mueve:cubic-bezier(.77,0,.175,1)}
'''
SITIO_CSS += CURVAS_CSS


# ---------------------------------------------------------------- Comportamiento compartido
SITIO_JS = r'''/* Sitio: cuenta, carrito, favoritos, avisos de llegada y boletín del pie (herramientas/sitio.py) */
(() => {
  const leer = (k, d) => { try { const v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } };
  const guardar = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const decir = t => { if (window.anunciar) window.anunciar(t); };
  const evento = (e, x) => (window.dataLayer = window.dataLayer || []).push({ event: e, ...x });
  const archivo = () => location.pathname.split('/').pop() || 'inicio.html';

  /* Cuenta: con sesión saluda por el nombre; sin sesión invita a ingresar. Se repinta al ingresar o salir */
  function pintarCuenta() {
    const ses = leer('hqh-sesion', null), nombre = ses ? (ses.nombre || '').trim().split(' ')[0] : '';
    document.querySelectorAll('[data-cuenta]').forEach(a => {
      a.classList.toggle('con-sesion', !!ses);
      a.querySelector('.u-corto').textContent = ses ? 'Mi cuenta' : 'Ingresar';
      a.querySelector('.u-largo').textContent = ses ? (nombre ? 'Hola, ' + nombre : 'Mi cuenta') : 'Ingresar';
    });
    document.querySelectorAll('[data-cuenta-menu]').forEach(a => { a.textContent = ses ? (nombre ? `Mi cuenta (${nombre})` : 'Mi cuenta') : 'Ingresar a mi cuenta'; });
  }
  pintarCuenta();

  /* Buscar: abre el menú con el buscador listo para escribir */
  document.addEventListener('click', e => { if (e.target.closest('[data-buscar]')) setTimeout(() => document.getElementById('q')?.focus(), 60); });

  /* Carrito: el número de piezas guardadas, en la cabecera de todas las páginas */
  function pintarCarrito() {
    const n = hqhCarrito.piezas(hqhCarrito.leer());
    document.querySelectorAll('[data-contador]').forEach(a => {
      a.setAttribute('aria-label', `Carrito, ${n} ${n === 1 ? 'pieza' : 'piezas'}`);
      let c = a.querySelector('.contador');
      if (!c) { c = document.createElement('span'); c.className = 'contador'; c.setAttribute('aria-hidden', 'true'); a.append(c); }
      c.hidden = !n; c.textContent = n;
    });
  }

  /* Favoritos y avisos de llegada: el corazón guarda la pieza; las agotadas con aviso también cuentan como guardadas */
  const FAV = 'hqh-favoritos';
  const favs = () => leer(FAV, []), avisos = () => leer('hqh-avisos', []);
  const urlDe = b => (b.dataset.fav === 'auto' ? archivo() : b.dataset.fav);
  const nombreDe = b => (b.dataset.nombre || document.querySelector('h1')?.textContent.trim() || 'La pieza').replace(/^\[|\]$/g, '');   // sin los corchetes de los nombres de ejemplo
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
    decir(ya ? `${nombre} salió de tus favoritos.` : `${nombre} quedó guardada en tus favoritos.`);
    evento(ya ? 'favorito_quitar' : 'favorito_agregar', { pieza: nombre });
  });
  window.hqhSitio = { favs, avisos, guardarAvisos: v => guardar('hqh-avisos', v), pintarFavoritos, pintarCarrito, pintarCuenta };
  document.addEventListener('hqh:carrito', pintarCarrito);
  document.addEventListener('hqh:sesion', pintarCuenta);
  addEventListener('storage', e => { if (e.key === hqhCarrito.CLAVE) pintarCarrito(); if (e.key === FAV || e.key === 'hqh-avisos') pintarFavoritos(); if (e.key === 'hqh-sesion') pintarCuenta(); });
  pintarCarrito(); pintarFavoritos();

  /* Boletín del pie: los mismos campos y reglas del modal de bienvenida. Quien ya se suscribió ve el agradecimiento */
  const f = document.querySelector('form[data-boletin]');
  if (!f) return;
  const ok = f.parentElement.querySelector('.pf-ok');
  if ((leer('hqh-bienvenida', null) || {}).suscrito) {
    f.hidden = true; ok.hidden = false; ok.querySelector('.pf-ok-t').textContent = 'Ya está suscrito';
    ok.querySelector('.pie-mas').hidden = true;
    ok.querySelector('.pf-ok-d').textContent = 'Te avisamos sobre precios especiales y nuestros nuevos productos. Gracias.';
  }
  const $ = id => document.getElementById(id);
  /* La invitación del pie abre el formulario en su ventana; se cierra con la X, con Esc o tocando fuera de ella */
  const ventana = $('suscribirse');
  if (ventana) document.addEventListener('click', e => {
    if (e.target.closest('[data-abrir-suscribir]')) { ventana.showModal(); (f.hidden ? ok : $('pf-correo')).focus(); return; }
    if (e.target.closest('[data-cerrar-suscribir]')) return ventana.close();
    if (e.target === ventana) {
      const r = ventana.getBoundingClientRect();
      if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) ventana.close();
    }
  });
  function marcar(id, m) {
    const caja = $('pf-e-' + id), campo = $('pf-' + id);
    caja.replaceChildren();
    if (m) { const p = document.createElement('p'); p.className = 'pf-error'; p.textContent = m; caja.append(p); }
    if (campo && campo.type !== 'checkbox') campo.setAttribute('aria-invalid', m ? 'true' : 'false');
  }
  f.addEventListener('change', e => { if (/^pf-novedades-/.test(e.target.id)) { marcar('datos', ''); marcar(e.target.id.endsWith('correo') ? 'correo' : 'celular', ''); } });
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
    if (primera) return $('pf-' + (primera[0] === 'datos' ? 'novedades-correo' : primera[0])).focus();
    guardar('hqh-bienvenida', { suscrito: true, fecha: Date.now() });   // [PROTOTIPO] en producción lo guarda la plataforma; el modal ya no aparece
    evento('suscripcion_boletin', { lugar: 'pie' });
    f.hidden = true; ok.hidden = false;
    const donde = [cC && `a ${correo}`, cW && `por WhatsApp al ${cel.replace(/(\d{3})(\d{3})(\d{4})/, '$1 $2 $3')}`].filter(Boolean);
    ok.querySelector('.pf-ok-d').textContent = `Te escribiremos ${donde.join(' y ')}.`;
    ok.focus();
  });
  // Paso 2: nombre y empresa opcionales; solo se cuenta si los dejó, nunca el texto
  const mas = ok.querySelector('.pie-mas');
  mas.addEventListener('submit', e => {
    e.preventDefault();
    evento('suscripcion_datos', { lugar: 'pie', nombre: !!mas.elements.nombre.value.trim(), negocio: !!mas.elements.empresa.value.trim() });
    ventana.close();
  });
})();

'''
ALTA_JS = r'''
/* Alta fidelidad: vista para el cliente (sin notas), nombres de ejemplo sin corchetes y fotos en el carrito y el pago */
(() => {
  const raiz = document.documentElement, FOTOS = __FOTOS__;
  let notas = false;
  try { notas = localStorage.getItem('hqh-notas') === '1'; } catch (e) {}
  const q = new URLSearchParams(location.search);
  if (q.has('captura')) raiz.classList.add('captura');   // ?captura: sin avisos flotantes, para las capturas del lienzo
  if (q.has('notas')) notas = q.get('notas') !== '0';
  const clave = s => s.replace(/^\s*\[|\]\s*$/g, '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  // [EJEMPLO] Los nombres de ejemplo van entre corchetes; para el cliente se leen sin ellos (el pie lo explica)
  function limpiar(nodo) {
    if (notas || !nodo) return;
    const w = document.createTreeWalker(nodo, NodeFilter.SHOW_TEXT, { acceptNode: t =>
      /^\s*\[[^\]]*[a-zà-ÿ][^\]]*\]\s*$/.test(t.nodeValue) && !t.parentElement.closest('.pendiente,script,style,code') ? 1 : 3 });
    const cambiar = [];
    while (w.nextNode()) cambiar.push(w.currentNode);
    cambiar.forEach(t => { t.nodeValue = t.nodeValue.replace(/\[([^\]]*)\]/, '$1'); });
  }
  // Miniaturas del carrito y del pago: la foto de cada pieza por su nombre
  function minis(nodo) {
    (nodo.querySelectorAll ? nodo : document).querySelectorAll('.mini:empty').forEach(m => {
      const li = m.closest('li'), t = li && [...li.querySelectorAll('strong,.n,span')].map(e => e.firstChild && e.firstChild.nodeType === 3 ? e.firstChild.nodeValue : '').find(x => x && x.trim().length > 2);
      const src = t && FOTOS[clave(t)];
      if (!src) return;
      const img = new Image(); img.className = 'foto-img'; img.alt = ''; img.decoding = 'async'; img.src = src; m.append(img);
    });
  }
  function poner(v) {
    notas = v; raiz.classList.toggle('ver-notas', v);
    try { localStorage.setItem('hqh-notas', v ? '1' : '0'); } catch (e) {}
  }
  poner(notas);
  // El título de la pestaña tampoco lleva «[EJEMPLO]» ni corchetes en la vista para el cliente
  if (!notas) document.title = document.title.replace(/\[EJEMPLO\]\s*/g, '').replace(/\[([^\]]*)\]/g, '$1');
  const listo = () => { limpiar(document.body); minis(document); };
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', listo) : listo();
  let pendiente = false;
  new MutationObserver(() => { if (pendiente) return; pendiente = true; requestAnimationFrame(() => { pendiente = false; listo(); }); })
    .observe(document.body || raiz, { childList: true, subtree: true });
})();

/* El contador del carrito da un saltito al agregar: animación nativa del navegador, sin librerías.
   Si ya está saltando no vuelve a empezar, y con «reducir movimiento» no salta. */
(() => {
  const quieto = matchMedia('(prefers-reduced-motion: reduce)');
  document.addEventListener('hqh:carrito', () => {
    if (quieto.matches) return;
    document.querySelectorAll('.contador:not([hidden])').forEach(c => {
      if (!c.animate || c.getAnimations().some(a => a.playState === 'running')) return;
      c.animate([
        { scale: '1', easing: 'cubic-bezier(0.23, 1, 0.32, 1)' },
        { scale: '1.2', easing: 'cubic-bezier(0.77, 0, 0.175, 1)' },
        { scale: '1' }
      ], { duration: 300 });
    });
  });
})();
'''.replace('__FOTOS__', _fotos.mapa_js())
SITIO_JS += ALTA_JS
SITIO_JS += FLECHAS_JS

# ---------------------------------------------------------------- Para páginas que no traen base.css (el inicio)
PREFIJOS_BASE = ('.icono{', '.oculto-visual{', '.salto', '.cabecera', '.marca{', '.boton-icono', '.nav-escritorio{', 'dialog.panel', '.panel-cab',
                 '.panel-cuerpo', '#menu', '@keyframes de-lado', '.buscar', '.menu-lista', '.menu-titulo', '.contador{', '.cookies', '.pie{', '.pie ',
                 '.wa-flotante', '.boton.secundario')


def css_base(base_css):
    """Las reglas de base.css que necesitan la cabecera, el menú y el pie en una página que no carga base.css."""
    fuera, nivel = [], 0
    for linea in base_css.splitlines():
        if nivel == 0 and linea.startswith('@media'):
            nivel = linea.count('{') - linea.count('}')   # las de una sola línea quedan en 0 y se saltan
            continue
        if nivel > 0:
            nivel += linea.count('{') - linea.count('}')
            continue
        if linea.startswith(PREFIJOS_BASE):
            fuera.append(linea)
    return '/* Reglas de base.css que usan la cabecera, el menú y el pie */\n' + '\n'.join(fuera) + '\n'


# ---------------------------------------------------------------- Sincronizar páginas hechas a mano (plantilla de la ficha)
def _entre(s, ini, fin, desde=0):
    i = s.index(ini, desde)
    j = s.index(fin, i) + len(fin)
    return i, j


def sincronizar(html, actual=None):
    """Cambia la cabecera, el menú y el pie de una página hecha a mano por los del sitio y le agrega estilos y guion."""
    # Cabecera (con su enlace para saltar) y menú lateral
    i = html.index('<header class="cabecera">')
    salto = html.rfind('<a class="salto"', 0, i)
    if salto != -1 and i - salto < 200:
        i = salto
    comun = html.rfind(CARRITO_INI, 0, i)
    if comun != -1 and not html[html.find(CARRITO_FIN, comun) + len(CARRITO_FIN):i].strip():
        i = comun   # el guion común que va pegado a la cabecera se reemplaza con ella
    _, j = _entre(html, '<dialog class="panel" id="menu"', '</dialog>')
    html = html[:i] + cabecera(actual).rstrip('\n') + html[j:]
    # Aviso común de datos (hoja del carrito y formularios de la ficha)
    html = re.sub(r'(<p class="aviso-datos">)Historias que Habitan, NIT .*?(</p>)', lambda m: m.group(1) + AVISO_COMUN + m.group(2), html, flags=re.S)
    # Pie
    i, j = _entre(html, '<footer class="pie">', '</footer>')
    html = html[:i] + FOOTER.rstrip('\n') + html[j:]
    # Estilos y guion, entre marcadores (se reemplazan en cada pasada)
    css = '/* sitio:ini */\n' + SITIO_CSS + '/* sitio:fin */\n'
    if '/* sitio:ini */' in html:
        i, j = _entre(html, '/* sitio:ini */', '/* sitio:fin */\n')
        html = html[:i] + css + html[j:]
    else:
        k = html.index('</style>', html.find(LETRAS_FIN) + 1)   # el primer estilo de la página, no el de las letras
        html = html[:k] + css + html[k:]
    js = '<!-- sitio-js:ini -->\n<script>\n' + SITIO_JS + '</script>\n<!-- sitio-js:fin -->\n'
    if '<!-- sitio-js:ini -->' in html:
        i, j = _entre(html, '<!-- sitio-js:ini -->', '<!-- sitio-js:fin -->\n')
        html = html[:i] + js + html[j:]
    else:
        k = html.rindex('</body>')
        html = html[:k] + js + html[k:]
    return poner_envio(poner_letras(html))
