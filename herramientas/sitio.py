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
   una oscura o el papel. Su nombre sale en una etiqueta al pasar el cursor o al llegar con el teclado. En un extremo, la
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
    const marca = () => p.classList.toggle('arrastrable', desliza(p));
    if ('ResizeObserver' in window) new ResizeObserver(marca).observe(p);
    marca();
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
    while (p.children.length < orig.length * 5 && p.scrollWidth - p.clientWidth < vuelta()) copiar();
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
    const centrar = () => {   // con data-centro, las flechas quedan a media altura de la foto (o a data-centro-en de su alto)
      const m = p.dataset.centro && p.querySelector(p.dataset.centro);
      if (!m) return;
      const a = m.getBoundingClientRect(), b = caja.getBoundingClientRect(), en = parseFloat(p.dataset.centroEn) || .5;
      caja.style.setProperty('--fl-centro', Math.round(a.top - b.top + a.height * en) + 'px');
    };
    let pendiente = false;
    const estado = () => {
      pendiente = false;
      caja.hidden = !desliza(p);
      if (caja.hidden) return;
      const max = p.scrollWidth - p.clientWidth;
      marcar(antes, despues, !vuelta && p.scrollLeft < 2);
      marcar(despues, antes, !vuelta && p.scrollLeft > max - 2);
    };
    const ir = dir => {
      const d = paso();
      if (vuelta) {   // en la fila sin fin, antes de llegar a una punta salta a la vuelta idéntica
        const w = vuelta(), max = p.scrollWidth - p.clientWidth;
        if (dir < 0 && p.scrollLeft < d + 1) p.scrollLeft += w;
        else if (dir > 0 && p.scrollLeft + d > max - 1) p.scrollLeft -= w;
      }
      const lista = puestos(p), ahora = p.scrollLeft;
      let destino = cercano(lista, ahora + dir * d);
      if (dir > 0 && destino <= ahora + 1) destino = lista.find(x => x > ahora + 1) ?? destino;
      if (dir < 0 && destino >= ahora - 1) destino = [...lista].reverse().find(x => x < ahora - 1) ?? destino;
      p.scrollTo({ left: destino, behavior: modo() });
    };
    [[antes, -1], [despues, 1]].forEach(([b, dir]) => b.addEventListener('click', () => {
      if (b.getAttribute('aria-disabled') !== 'true') ir(dir);
    }));
    p.addEventListener('scroll', () => { if (!pendiente) { pendiente = true; requestAnimationFrame(estado); } }, { passive: true });
    if ('ResizeObserver' in window) new ResizeObserver(() => { estado(); centrar(); }).observe(p);
    estado(); centrar();
    if (vuelta && 'pasaSolo' in p.dataset) pasaSolo(p, vuelta);
  });
})();
'''

CATEGORIAS = [('Porcelanas y figuras', 'porcelanas.html'), ('Jarrones y recipientes', 'categoria.html'), ('Flores artificiales', 'flores-artificiales.html'),
              ('Mesa', 'mesa.html'), ('Centros de mesa', 'centros-de-mesa.html'), ('Esculturas pequeñas', 'esculturas.html'),
              ('Decoraciones del hogar', 'decoracion.html')]


def _cur(si):
    return ' aria-current="page"' if si else ''


# ---------- Carrito común: una sola fuente para el monto del envío gratis, el carrito guardado y el aviso de cuánto falta ----------
# Lo usan la cabecera, la ficha, la estantería del inicio, la página del carrito y el pago. Viaja con la cabecera (antes que
# cualquier otro guion de la página) y, en las páginas sueltas, con la capa de alta fidelidad.
# En Shopify: el monto es un ajuste del tema (o el descuento automático de envío) y el carrito es el del tema.
ENVIO_GRATIS = 300000   # [POR CONFIRMAR: monto real y cobertura]


def pesos(n):
    return '$' + format(n, ',').replace(',', '.')


CARRITO_JS = r"""/* Carrito común (herramientas/sitio.py): monto del envío gratis, carrito guardado en el navegador y aviso de cuánto falta */
window.hqhCarrito = (() => {
  const CLAVE = 'hqh-carrito', GRATIS = __GRATIS__;
  const pesos = n => '$' + new Intl.NumberFormat('es-CO').format(n);
  const leer = () => { try { const c = JSON.parse(localStorage.getItem(CLAVE)); return Array.isArray(c) ? c : []; } catch (e) { return []; } };
  const guardar = c => { try { localStorage.setItem(CLAVE, JSON.stringify(c)); } catch (e) {} };
  const piezas = c => c.reduce((t, x) => t + (x.cantidad || 0), 0);
  const subtotal = c => c.reduce((t, x) => t + x.cantidad * x.precio, 0);
  const falta = sub => Math.max(0, GRATIS - sub);
  const avisoEnvio = sub => !sub ? `Envío gratis desde ${pesos(GRATIS)}.`
    : falta(sub) ? `Ya casi lo tiene: agregue algo más por ${pesos(falta(sub))} y el envío le sale gratis.` : 'Su pedido ya tiene envío gratis.';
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
      <button type="button" data-abrir-menu aria-haspopup="dialog" aria-controls="menu">Tienda</button>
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
      <ul class="menu-pie" aria-label="Su cuenta y ayuda">
        <li><a href="cuenta.html" data-cuenta-menu>Ingresar a mi cuenta</a></li>
        <li><a href="favoritos.html">Mis favoritos</a></li>
        <li><a href="seguimiento.html">Seguir mi pedido</a></li>
        <li><a href="quiz-orientacion.html">Ayuda para elegir</a></li>
        <li><a href="por-mayor.html">Por mayor</a></li>
        <li><a href="#" data-wa>Ayuda por WhatsApp</a></li>
      </ul>
    </nav>
  </div>
</dialog>
'''


# ---------------------------------------------------------------- Pie con el boletín
def _col(titulo, enlaces):
    return ('      <div><h2 class="pie-h">%s</h2><ul>%s</ul></div>\n'
            % (titulo, ''.join('<li><a href="%s"%s>%s</a></li>' % (u, ' data-wa' if u == '#wa' else '', t) for t, u in enlaces))).replace('href="#wa"', 'href="#"')


FOOTER = '''<footer class="pie">
  <div class="ancho">
    <div class="pie-cols">
      <div class="pie-invita">
        <h2 class="pie-invita-t">Suscríbase y entérese de todo</h2>
        <p>Le avisamos sobre precios especiales y nuestros nuevos productos.</p>
        <button type="button" class="boton secundario pie-invita-b" data-abrir-suscribir aria-haspopup="dialog">Sí, quiero suscribirme</button>
      </div>
''' + _col('Tienda', [('Ver todos los artículos', 'tienda.html'), ('Lo nuevo', 'lo-nuevo.html'), ('Precios especiales', 'descuentos.html'), ('Colecciones', 'colecciones.html'), ('Lámparas', 'lamparas.html'), ('Por mayor', 'por-mayor.html')]) \
  + _col('Ayuda', [('Envíos', 'envios.html'), ('Cambios y garantía', 'cambios-y-garantia.html'), ('Reportar una pieza rota', 'pieza-rota.html'), ('Seguir mi pedido', 'seguimiento.html'), ('Preguntas frecuentes', 'preguntas.html'), ('Ayuda por WhatsApp', '#wa')]) \
  + _col('Su cuenta', [('Mi cuenta', 'cuenta.html'), ('Mis favoritos', 'favoritos.html'), ('Avisos de llegada', 'favoritos.html#avisos')]) \
  + _col('La marca', [('Nosotros', 'nosotros.html'), ('Historias', 'historias.html'), ('Términos y condiciones', 'terminos.html'), ('Tratamiento de datos', 'politica-de-datos.html'), ('Política de cookies', 'politica-de-cookies.html')]) + '''    </div>
    <div class="pie-legal">
      <a class="pie-logo" href="inicio.html"><img src="marca/logo-recortado-tinta.svg" width="131" height="96" alt="Historias que Habitan, ir al inicio" loading="lazy"></a>
      <p class="pie-lema">Objetos que se vuelven herencia.</p>
      <p>Historias que Habitan · Decoración y objetos para el hogar · Bogotá, con envíos a todo Colombia<span class="pendiente"> · [POR CONFIRMAR: razón social, NIT y correo]</span></p>
      <p>Superintendencia de Industria y Comercio: <a href="https://www.sic.gov.co" rel="noopener">www.sic.gov.co</a></p>
    </div>
  </div>
  <dialog class="suscribir" id="suscribirse" aria-labelledby="sus-t">
    <div class="sus-cab">
      <h2 id="sus-t">Suscríbase al boletín</h2>
      <button class="boton-icono" type="button" data-cerrar-suscribir aria-label="Cerrar">''' + I_CERRAR + '''</button>
    </div>
    <form class="pie-form" novalidate data-boletin>
      <div class="pf-dos">
        <div class="pf-campo"><label for="pf-nombre">Nombre y apellido</label>
          <input id="pf-nombre" name="nombre" type="text" autocomplete="name" aria-describedby="pf-e-nombre"><div id="pf-e-nombre" role="alert"></div></div>
        <div class="pf-campo"><label for="pf-correo">Correo electrónico</label>
          <input id="pf-correo" name="correo" type="email" autocomplete="email" inputmode="email" spellcheck="false" autocapitalize="off" aria-describedby="pf-e-correo"><div id="pf-e-correo" role="alert"></div></div>
      </div>
      <div class="pf-dos">
        <div class="pf-campo"><label for="pf-celular">Celular</label>
          <input id="pf-celular" name="celular" type="tel" autocomplete="tel-national" inputmode="tel" aria-describedby="pf-a-celular pf-e-celular"><span class="pf-ayuda" id="pf-a-celular">Diez dígitos. Por ahí le avisamos por WhatsApp.</span><div id="pf-e-celular" role="alert"></div></div>
        <div class="pf-campo"><label for="pf-empresa">Empresa <small>(opcional)</small></label>
          <input id="pf-empresa" name="empresa" type="text" autocomplete="organization" aria-describedby="pf-a-empresa"><span class="pf-ayuda" id="pf-a-empresa">Si compra para un negocio, le contamos también sobre los precios al por mayor.</span></div>
      </div>
      <label class="pf-casilla"><input type="checkbox" id="pf-datos" name="datos" aria-describedby="pf-e-datos"><span>Autorizo el tratamiento de mis datos para recibir novedades y precios especiales por correo y WhatsApp, según la <a href="politica-de-datos.html">política de privacidad</a>.</span></label>
      <div id="pf-e-datos" role="alert"></div>
      <button type="submit" class="pf-boton">Sí, quiero suscribirme</button>
      <p class="pf-chica">Puede darse de baja cuando quiera, desde cualquier correo.</p>
    </form>
    <div class="pf-ok" tabindex="-1" hidden><p class="pf-ok-t">Listo, le avisaremos</p><p class="pf-ok-d"></p></div>
  </dialog>
</footer>
'''

# Aviso de cookies, WhatsApp flotante y avisos para lectores de pantalla: van con el pie en todas las páginas
I_WA = ('<svg class="icono" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5a8.5 8.5 0 0 0-7.3 12.85L3.5 20.5l4.3-1.1A8.5 8.5 0 1 0 12 3.5Z"/>'
        '<path d="M9.2 8.6c-.3 2.9 2.3 5.8 5.3 6.2l1-1.3-1.7-1-.7.7c-.9-.4-1.7-1.2-2.1-2.1l.7-.7-1-1.7z"/></svg>')
EXTRAS = '''<div class="cookies" id="cookies" role="region" aria-label="Aviso de cookies" hidden>
  <p>Usamos cookies necesarias para que la tienda funcione y, si usted acepta, otras para medir las visitas. <a href="politica-de-cookies.html">Política de cookies</a> <span class="pendiente">[POR CONFIRMAR: texto legal]</span></p>
  <div><button class="boton secundario" type="button" data-cookies="necesarias">Solo las necesarias</button><button class="boton secundario" type="button" data-cookies="todas">Aceptar todas</button></div>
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
.util.con-sesion .icono{color:var(--borgona)}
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
.suscribir{width:min(600px,calc(100% - 32px));max-height:calc(100dvh - 32px);margin:auto;padding:var(--s5);border:0;border-radius:2px;background:var(--hueso);color:var(--tinta);box-shadow:0 16px 40px rgba(49,38,32,.18);overflow:auto;overscroll-behavior:contain}
.suscribir:not([open]){display:none}
.suscribir::backdrop{background:rgba(49,38,32,.48)}
.sus-cab{display:flex;align-items:flex-start;justify-content:space-between;gap:var(--s3);margin-bottom:var(--s4)}
.sus-cab h2{margin:0;padding-top:6px;font:600 1.75rem/1.15 var(--titulo)}
.suscribir .pf-ok{background:var(--suave)}
@media (max-width:599px){.suscribir{width:100%;max-width:none;max-height:92dvh;margin:auto 0 0;border-radius:12px 12px 0 0}}
.pf-dos{display:grid;gap:0 var(--s3)}
@media (min-width:480px){.pf-dos{grid-template-columns:1fr 1fr}}
.pf-campo{margin-bottom:var(--s3)}
.pf-campo label{display:block;margin-bottom:var(--s1);font-weight:500;color:var(--tinta)}
.pf-campo label small{font-weight:400;font-size:.9375rem;color:var(--mocha)}
.pf-campo input{width:100%;min-height:48px;padding:var(--s3) var(--s4);font:inherit;color:var(--tinta);background:#fff;border:1px solid var(--cafe-humo);border-radius:2px}
.pf-campo [aria-invalid=true]{border-color:var(--error);box-shadow:inset 0 0 0 1px var(--error)}
.pf-ayuda{display:block;margin-top:var(--s1);font-size:.9375rem;color:var(--mocha)}
.pf-casilla{display:flex;gap:var(--s3);align-items:flex-start;min-height:44px;padding:var(--s1) 0;color:var(--tinta);cursor:pointer}
.pf-casilla input{flex:none;width:22px;height:22px;margin:1px 0 0;accent-color:var(--tinta)}
.pf-casilla a,.pie .pf-casilla a{display:inline;min-height:0}
.pf-error{display:flex;gap:var(--s2);margin:var(--s1) 0 var(--s2);padding:var(--s2) var(--s3);font-size:.9375rem;color:var(--error);background:var(--error-fondo);border-radius:2px}
.pf-error::before{content:"!";flex:none;width:18px;height:18px;display:grid;place-content:center;font-weight:500;font-size:.75rem;border:1.5px solid currentColor;border-radius:50%}
.pf-boton{display:inline-flex;align-items:center;justify-content:center;width:100%;min-height:52px;margin-top:var(--s3);padding:0 var(--s6);font:500 1rem/1.25 var(--texto);letter-spacing:.005em;border:1px solid var(--tinta);border-radius:2px;background:var(--tinta);color:var(--hueso);cursor:pointer}
.pf-boton:hover{background:#3E322B}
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
   Letra tinta (10,7:1), brillo fino arriba y sombra neutra; al pasar el cursor se entona y sube 1 px */
.boton.comprar{background:#F4D9A0;border-color:#B8862B;border-width:1.5px;color:var(--tinta);font-weight:600;box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 8px 18px -8px rgba(49,38,32,.32);transition:background-color 180ms ease-out,box-shadow 180ms ease-out,translate 180ms ease-out}
.boton.comprar:hover{background:#EDCB85;border-color:#9C6F22;translate:0 -1px;box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 12px 22px -10px rgba(49,38,32,.38)}
.boton.comprar:active{translate:0 0;box-shadow:inset 0 1px 2px rgba(49,38,32,.2),0 4px 10px -6px rgba(49,38,32,.28)}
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

'''
ALTA_CSS = r'''
/* ===== Alta fidelidad: logo, fotos y detalles (herramientas/fotos.py y alta_fidelidad.py) ===== */
/* Botones: al presionar ceden un poco, como un botón de verdad; los secundarios con un trazo que se ve */
@media (prefers-reduced-motion:no-preference){
  :is(.boton,.pf-boton,.bv-boton,.agregar,.ver-todo a,.nuevo-cta,.fav-ficha,.arco-cta){transition-property:background-color,border-color,color,scale;transition-duration:160ms;transition-timing-function:ease-out}
  :is(.boton,.pf-boton,.bv-boton,.agregar,.ver-todo a,.nuevo-cta,.fav-ficha):active{scale:.96}
  html.con-motion :is(.boton,.pf-boton,.bv-boton,.agregar,.ver-todo a,.nuevo-cta,.fav-ficha):active{scale:none}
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
.pie .pie-lema{margin:var(--s3) 0 var(--s6);font:italic 500 1.375rem/1.3 var(--titulo);color:var(--tinta)}
.pie .pie-legal p:not(.pie-lema){max-width:62ch;margin:0 0 var(--s2);font-size:.9375rem;color:var(--cafe-humo);text-wrap:balance}.pie-notas{display:inline;min-height:0;padding:0;border:0;background:none;color:var(--tinta);font:inherit;line-height:inherit;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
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
  :is(.tarjeta,.nueva) a:is(:hover,:focus-visible) .foto-img,.guias a:is(:hover,:focus-visible) .foto-img,
  .arcos-foto a:is(:hover,:focus-visible) .foto-img{scale:1.045}
}
/* Categorías del inicio: el arco conserva su color arriba, con el nombre; la foto ocupa la parte de abajo, de lado a lado */
/* Categorías del inicio: la pieza va recortada, sin fondo, de pie en la base del arco (el dibujo hasta tener el recorte) */
.arco-img .recorte-img{display:block;width:100%;height:100%;object-fit:contain;object-position:50% 100%}
/* Estanterías (tienda e inicio): en la vista de repisas va la pieza recortada, sin fondo, apoyada en la repisa
   (el recorte del negocio o, mientras tanto, el dibujo); en la cuadrícula, la foto */
.sin-fondo{display:none}
.estanteria .tarjeta .foto:has(> .sin-fondo){overflow:visible;background:none}
.estanteria .tarjeta .foto:has(> .sin-fondo) > .foto-img{display:none}
.estanteria .tarjeta .sin-fondo{display:flex;align-items:flex-end;justify-content:center;width:100%;height:100%}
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
    decir(ya ? `${nombre} salió de sus favoritos.` : `${nombre} quedó guardada en sus favoritos.`);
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
    ok.querySelector('.pf-ok-d').textContent = 'Le avisamos sobre precios especiales y nuestros nuevos productos. Gracias.';
  }
  const $ = id => document.getElementById(id);
  /* La invitación del pie abre el formulario en su ventana; se cierra con la X, con Esc o tocando fuera de ella */
  const ventana = $('suscribirse');
  if (ventana) document.addEventListener('click', e => {
    if (e.target.closest('[data-abrir-suscribir]')) { ventana.showModal(); (f.hidden ? ok : $('pf-nombre')).focus(); return; }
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
    if (campo.type !== 'checkbox') campo.setAttribute('aria-invalid', m ? 'true' : 'false');
  }
  f.addEventListener('change', e => { if (e.target.id === 'pf-datos' && e.target.checked) marcar('datos', ''); });
  f.addEventListener('submit', e => {
    e.preventDefault();
    const el = f.elements, correo = el.correo.value.trim(), cel = el.celular.value.replace(/\D/g, '').replace(/^57(?=3\d{9}$)/, '');
    const fallas = [
      ['nombre', el.nombre.value.trim().includes(' ') ? '' : 'Escriba su nombre y su apellido.'],
      ['correo', !correo ? 'Escriba su correo para avisarle.' : /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(correo) ? '' : 'Revise el correo: le falta la @ o el dominio.'],
      ['celular', !cel ? 'Escriba su celular: diez dígitos que empiecen por 3.' : /^3\d{9}$/.test(cel) ? '' : 'Escriba un celular de diez dígitos que empiece por 3. Ejemplo: 300 123 4567.'],
      ['datos', el.datos.checked ? '' : 'Para avisarle, autorice el tratamiento de sus datos.'],
    ];
    fallas.forEach(([id, m]) => marcar(id, m));
    const primera = fallas.find(([, m]) => m);
    if (primera) return $('pf-' + primera[0]).focus();
    guardar('hqh-bienvenida', { suscrito: true, fecha: Date.now() });   // [PROTOTIPO] en producción lo guarda la plataforma; el modal ya no aparece
    evento('suscripcion_boletin', { lugar: 'pie', negocio: !!el.empresa.value.trim() });
    f.hidden = true; ok.hidden = false;
    ok.querySelector('.pf-ok-d').textContent = `Le escribiremos a ${correo} y por WhatsApp al ${cel.replace(/(\d{3})(\d{3})(\d{4})/, '$1 $2 $3')} cuando lleguen piezas nuevas o haya precios especiales.`;
    ok.focus();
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

/* Motion (motion.dev, en JavaScript puro): los botones bajan con un resorte al presionarlos, las fotos se acercan
   un poco al pasar el cursor, el corazón late al guardar y el contador del carrito salta al agregar.
   Nada se mueve por hacer scroll. Con «reducir movimiento» no carga. */
(() => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  import('https://cdn.jsdelivr.net/npm/motion@11.18.2/+esm').then(({ animate, press, hover }) => {
    document.documentElement.classList.add('con-motion');
    press('.boton, .pf-boton, .bv-boton, .agregar, .nuevo-cta, .arco-cta, .atajo, .menu-dest, .fav, .fav-foto', el => {
      animate(el, { scale: 0.96 }, { type: 'spring', stiffness: 700, damping: 32 });
      return () => animate(el, { scale: 1 }, { type: 'spring', stiffness: 500, damping: 18 });
    });
    hover('.rejilla:not(.estanteria) .tarjeta a, .combinan a, .fotos li, .blog-tarjeta, .cierre-foto', el => {
      const img = el.querySelector('img'); if (!img) return;
      animate(img, { scale: 1.03 }, { duration: 0.5, ease: [0.2, 0.7, 0.2, 1] });
      return () => animate(img, { scale: 1 }, { duration: 0.35, ease: 'easeOut' });
    });
    document.addEventListener('click', e => {
      const b = e.target.closest('[data-fav]'); if (!b) return;
      requestAnimationFrame(() => { if (b.getAttribute('aria-pressed') === 'true') animate(b.querySelector('svg'), { scale: [1, 1.3, 1] }, { duration: 0.4, ease: 'easeOut' }); });
    });
    document.addEventListener('hqh:carrito', () => document.querySelectorAll('.contador:not([hidden])').forEach(c => animate(c, { scale: [1, 1.35, 1] }, { duration: 0.45, ease: 'easeOut' })));
  }).catch(() => {});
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
    # Pie
    i, j = _entre(html, '<footer class="pie">', '</footer>')
    html = html[:i] + FOOTER.rstrip('\n') + html[j:]
    # Estilos y guion, entre marcadores (se reemplazan en cada pasada)
    css = '/* sitio:ini */\n' + SITIO_CSS + '/* sitio:fin */\n'
    if '/* sitio:ini */' in html:
        i, j = _entre(html, '/* sitio:ini */', '/* sitio:fin */\n')
        html = html[:i] + css + html[j:]
    else:
        k = html.index('</style>')
        html = html[:k] + css + html[k:]
    js = '<!-- sitio-js:ini -->\n<script>\n' + SITIO_JS + '</script>\n<!-- sitio-js:fin -->\n'
    if '<!-- sitio-js:ini -->' in html:
        i, j = _entre(html, '<!-- sitio-js:ini -->', '<!-- sitio-js:fin -->\n')
        html = html[:i] + js + html[j:]
    else:
        k = html.rindex('</body>')
        html = html[:k] + js + html[k:]
    return poner_envio(html)
