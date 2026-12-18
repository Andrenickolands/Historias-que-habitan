/* Ficha de la pieza (tema de Shopify): fotos y miniaturas, elección de variante, cantidad, «Agregar al carrito» y «Comprar ahora».
   Mismos textos y comportamiento que la ficha del prototipo (herramientas/plantillas/ficha-producto.html), con el carrito de Shopify. */
(() => {
  const datos = document.getElementById('datos-producto'), form = document.querySelector('[data-form-compra]');
  if (!datos || !form) return;
  const producto = JSON.parse(datos.textContent), $ = id => document.getElementById(id);
  const pesos = n => hqhCarrito.pesos(n / 100), decir = t => window.anunciar && window.anunciar(t);

  /* Fotos: cuenta, miniaturas y flechas (las flechas las maneja la galería común) */
  const fotos = $('fotos'), minis = $('miniaturas');
  if (fotos) {
    const items = [...fotos.children], total = items.length;
    const actual = () => Math.round(fotos.scrollLeft / Math.max(1, fotos.clientWidth));
    const pintar = () => {
      const i = Math.min(total - 1, Math.max(0, actual()));
      if ($('cuenta-ver')) $('cuenta-ver').textContent = `${i + 1} / ${total}`;
      if ($('cuenta-leer')) $('cuenta-leer').textContent = `Foto ${i + 1} de ${total}`;
      minis && minis.querySelectorAll('button').forEach((b, k) => k === i ? b.setAttribute('aria-current', 'true') : b.removeAttribute('aria-current'));
    };
    let pendiente = false;
    fotos.addEventListener('scroll', () => { if (!pendiente) { pendiente = true; requestAnimationFrame(() => { pendiente = false; pintar(); }); } }, { passive: true });
    minis && minis.addEventListener('click', e => {
      const b = e.target.closest('[data-foto]'); if (!b) return;
      items[+b.dataset.foto].scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'nearest', inline: 'start' });
    });
  }

  /* Variantes: las opciones elegidas buscan su variante; cambia precio, disponibilidad, foto y dirección */
  const idCampo = form.querySelector('[data-variante-id]'), agregar = $('agregar'), zona = $('zona-compra');
  function elegidas() { return [...form.querySelectorAll('fieldset')].map((f, i) => (form.querySelector(`[data-opcion="${i}"]:checked`) || {}).value); }
  function pintarPrecio(v) {
    const bloque = document.querySelector('[data-precio-bloque]'); if (!bloque) return;
    if (v.compare_at_price > v.price) {
      const pct = Math.round((v.compare_at_price - v.price) * 100 / v.compare_at_price);
      bloque.innerHTML = `<span id="oferta-antes"><span class="oculto-visual">Antes </span><s id="precio-antes">${pesos(v.compare_at_price)}</s><span class="oculto-visual">. </span></span><span class="oculto-visual">Ahora </span><strong id="precio">${pesos(v.price)}</strong><span class="sello-oferta"><span class="oculto-visual">. Precio especial, ${pct} % menos. </span><span aria-hidden="true">−${pct} %</span></span>`;
    } else bloque.innerHTML = `<strong id="precio">${pesos(v.price)}</strong>`;
  }
  form.addEventListener('change', e => {
    const radio = e.target.closest('[data-opcion]'); if (!radio) return;
    const elegido = document.querySelector(`[data-elegido="${radio.dataset.opcion}"]`); if (elegido) elegido.textContent = radio.value;
    const ops = elegidas(), v = producto.variants.find(x => x.options.every((o, i) => o === ops[i]));
    if (!v) { agregar.disabled = true; decir('Esa combinación no está disponible.'); return; }
    idCampo.value = v.id; agregar.dataset.variante = v.id; agregar.disabled = !v.available;
    agregar.textContent = v.available ? 'Agregar al carrito' : 'Agotada';
    if ($('bajada-color')) $('bajada-color').textContent = v.title;
    pintarPrecio(v);
    if (v.featured_media && fotos) { const li = fotos.querySelector(`[data-media="${v.featured_media.id}"]`); if (li) li.scrollIntoView({ block: 'nearest', inline: 'start' }); }
    const url = new URL(location.href); url.searchParams.set('variant', v.id); history.replaceState(null, '', url);
    decir(`${v.title}: ${pesos(v.price)}${v.available ? '' : ', agotada'}.`);
  });

  /* Cantidad */
  const cant = $('cantidad');
  const poner = n => { cant.value = Math.min(+cant.max || 20, Math.max(1, n)); };
  $('menos') && $('menos').addEventListener('click', () => poner(+cant.value - 1));
  $('mas') && $('mas').addEventListener('click', () => poner(+cant.value + 1));

  /* Agregar al carrito y comprar ahora */
  const confirmar = t => { const c = $('confirmacion'); if (c) c.textContent = t; decir(t); };
  async function agregarAlCarrito() {
    const n = Math.max(1, +cant.value || 1);
    agregar.disabled = true;
    try {
      const carro = await hqhCarrito.agregar(idCampo.value, n);
      const total = hqhCarrito.piezas(carro);
      confirmar(`Agregó ${producto.title}. ${total} ${total === 1 ? 'pieza' : 'piezas'} en el carrito. ${hqhCarrito.avisoEnvio(hqhCarrito.subtotal(carro))}`);
      return true;
    } catch (err) { confirmar(err.message); return false; }
    finally { agregar.disabled = false; }
  }
  form.addEventListener('submit', e => { e.preventDefault(); agregarAlCarrito(); });
  $('comprar-ahora') && $('comprar-ahora').addEventListener('click', async () => {
    if (await agregarAlCarrito()) location.href = ((window.hqhAjustes || {}).raiz || '/') + 'checkout';
  });
  if (zona && !producto.available) zona.hidden = true;
})();
