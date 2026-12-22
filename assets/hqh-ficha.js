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
  // Los botones de comprar van dos veces: en el bloque de compra y en la barra fija de abajo; se activan y se nombran juntos
  const agregares = [agregar, $('agregar-barra')].filter(Boolean), ahoras = [$('comprar-ahora'), $('ahora-barra')].filter(Boolean);
  const activar = si => [...agregares, ...ahoras].forEach(b => { b.disabled = !si; });
  function elegidas() { return [...form.querySelectorAll('fieldset')].map((f, i) => (form.querySelector(`[data-opcion="${i}"]:checked`) || {}).value); }
  function pintarPrecio(v) {
    const bloque = document.querySelector('[data-precio-bloque]'); if (!bloque) return;
    if (v.compare_at_price > v.price) {
      const pct = Math.round((v.compare_at_price - v.price) * 100 / v.compare_at_price);
      bloque.innerHTML = `<span id="oferta-antes"><span class="oculto-visual">Antes </span><s id="precio-antes">${pesos(v.compare_at_price)}</s><span class="oculto-visual">. </span></span><span class="oculto-visual">Ahora </span><strong id="precio">${pesos(v.price)}</strong><span class="sello-oferta"><span class="oculto-visual">. Precio especial, ${pct} % menos. </span><span aria-hidden="true">−${pct} %</span></span>`;
    } else bloque.innerHTML = `<strong id="precio">${pesos(v.price)}</strong>`;
    if ($('precio-barra')) {   // la barra dice el mismo precio que el bloque de compra
      const oferta = v.compare_at_price > v.price;
      $('precio-barra').textContent = pesos(v.price);
      $('antes-barra').hidden = $('pct-barra').hidden = !oferta;
      if (oferta) { $('antes-barra').textContent = pesos(v.compare_at_price); $('pct-barra').textContent = `−${Math.round((v.compare_at_price - v.price) * 100 / v.compare_at_price)} %`; }
    }
  }
  form.addEventListener('change', e => {
    const radio = e.target.closest('[data-opcion]'); if (!radio) return;
    const elegido = document.querySelector(`[data-elegido="${radio.dataset.opcion}"]`); if (elegido) elegido.textContent = radio.value;
    const ops = elegidas(), v = producto.variants.find(x => x.options.every((o, i) => o === ops[i]));
    if (!v) { activar(false); decir('Esa combinación no está disponible.'); return; }
    idCampo.value = v.id; agregar.dataset.variante = v.id; activar(v.available);
    agregares.forEach(b => { b.textContent = v.available ? 'Agregar al carrito' : 'Agotada'; });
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

  /* Agregar al carrito y comprar ahora. Al agregar se abre la hoja del carrito; «Comprar ahora» va directo al pago */
  const confirmar = (t, conEnlace) => {
    const c = $('confirmacion'); decir(t); if (!c) return;
    c.textContent = t + (conEnlace ? ' ' : '');
    if (conEnlace) { const a = document.createElement('a'); a.href = ((window.hqhAjustes || {}).raiz || '/') + 'cart'; a.dataset.carrito = ''; a.textContent = 'Ver el carrito'; c.append(a); }
  };
  async function agregarAlCarrito(abrirHoja) {
    const n = Math.max(1, +cant.value || 1);
    activar(false);
    try {
      const carro = await hqhCarrito.agregar(idCampo.value, n);
      const total = hqhCarrito.piezas(carro);
      confirmar(`Agregó ${producto.title}. ${total} ${total === 1 ? 'pieza' : 'piezas'} en el carrito. ${hqhCarrito.avisoEnvio(hqhCarrito.subtotal(carro))}`, !!hoja);
      if (abrirHoja && hoja) hoja.abrir(hoja.agregada);
      return true;
    } catch (err) { confirmar(err.message); return false; }
    finally { activar(true); }
  }
  form.addEventListener('submit', e => { e.preventDefault(); agregarAlCarrito(true); });
  ahoras.forEach(b => b.addEventListener('click', async () => {
    if (await agregarAlCarrito(false)) location.href = ((window.hqhAjustes || {}).raiz || '/') + 'checkout';
  }));

  /* La compra acompaña a la persona al bajar (21/12/2026), igual que en la ficha del prototipo:
     1. En escritorio, el bloque de compra queda fijo junto a las fotos (sticky); si es más alto que la pantalla, se fija por abajo.
     2. Cuando el formulario ya quedó arriba, aparece la barra fija de abajo con el precio y los dos botones.
     Los altos llegan en el aviso del vigía (ResizeObserver) y se escriben solo si cambian: así no se maqueta la página de más. */
  const bloqueCompra = document.querySelector('.compra'), raiz = document.documentElement, barra = $('barra-compra');
  const alto = e => Math.round(e.borderBoxSize ? e.borderBoxSize[0].blockSize : e.target.offsetHeight);
  if (bloqueCompra) {
    let mide = 0, puesto = '';
    const fijar = () => { const v = Math.min(88, innerHeight - mide - 24) + 'px'; if (v !== puesto) { puesto = v; bloqueCompra.style.setProperty('--compra-top', v); } };
    new ResizeObserver(([e]) => { mide = alto(e); fijar(); }).observe(bloqueCompra);
    addEventListener('resize', fijar);
  }
  if (barra) {
    let altoBarra = '';
    new ResizeObserver(([e]) => { const v = alto(e) + 'px'; if (v !== altoBarra) { altoBarra = v; raiz.style.setProperty('--alto-barra', v); } }).observe(barra);
    new IntersectionObserver(([z]) => {
      const ver = !z.isIntersecting && z.boundingClientRect.top < 0;   // solo al bajar: ya pasó el formulario
      barra.classList.toggle('visible', ver); raiz.classList.toggle('con-barra', ver);
    }).observe(form);
  } else raiz.style.setProperty('--alto-barra', '0px');   // agotada: sin barra, el pie no le guarda espacio

  /* Hoja del carrito (20/12/2026): la misma de la ficha del prototipo (herramientas/plantillas/ficha-producto.html), con el carrito de
     Shopify. Barra y texto de lo que falta para el envío gratis, líneas con cantidad y quitar, subtotal y dos piezas que combinan */
  const hoja = (() => {
    const panel = $('carrito-panel'); if (!panel) return null;
    const lista = $('lineas'), titulo = $('t-carrito'), base = titulo.textContent, T = lista.dataset;   // textos: data-texto-* (no data-quitar…, que son los botones)
    const con = (plantilla, nombre) => plantilla.replace('__N__', nombre);
    const icono = d => `<svg class="icono" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="${d}"/></svg>`;
    const LINEA = '<div class="mini"></div><div class="linea-info"><strong></strong><span class="var"></span></div>'
      + `<button class="boton-icono" type="button" data-quitar>${icono('m7 7 10 10M17 7 7 17')}</button>`
      + `<div class="linea-pie"><div class="paso-cant"><button type="button" data-menos>${icono('M7 12h10')}</button>`
      + `<span class="cant"></span><button type="button" data-mas>${icono('M7 12h10M12 7v10')}</button></div><span class="sub"></span></div>`;
    const clave = x => String(x.clave || x.id);
    const quieto = matchMedia('(prefers-reduced-motion: reduce)');
    let visto = 0, anim = 0, fin = 0, ocupado = false;
    function contar(hasta) {   // el subtotal cuenta hasta el valor nuevo en 300 ms
      cancelAnimationFrame(anim);
      const desde = visto, t0 = performance.now();
      const paso = t => {
        const k = quieto.matches ? 1 : Math.min(1, (t - t0) / 300);
        visto = k === 1 ? hasta : Math.round((desde + (hasta - desde) * (1 - Math.pow(1 - k, 3))) / 100) * 100;
        $('subtotal').textContent = hqhCarrito.pesos(visto);
        if (k < 1) anim = requestAnimationFrame(paso);
      };
      anim = requestAnimationFrame(paso);
      clearTimeout(fin); fin = setTimeout(() => { cancelAnimationFrame(anim); visto = hasta; $('subtotal').textContent = hqhCarrito.pesos(hasta); }, 360);
    }
    function pintar() {
      const carro = hqhCarrito.leer(), piezas = hqhCarrito.piezas(carro), sub = hqhCarrito.subtotal(carro), GRATIS = hqhCarrito.GRATIS;
      let libres = 0;
      panel.querySelectorAll('[data-rec]').forEach(r => { const ya = carro.some(x => String(x.id) === r.dataset.variante); r.closest('li').hidden = ya; if (!ya) libres++; });
      $('envio-barra').value = Math.min(sub, GRATIS);
      $('envio-pct').textContent = Math.floor(Math.min(1, sub / GRATIS) * 100) + ' %';
      $('envio-texto').textContent = hqhCarrito.avisoEnvio(sub);
      $('carrito-vacio').hidden = !!piezas; $('recomendadas').hidden = !piezas || !libres;
      $('pagar').hidden = $('fila-subtotal').hidden = !piezas;
      $('n-piezas').textContent = piezas ? `(${piezas === 1 ? T.una : T.varias.replace(/\d+/, piezas)})` : '';
      contar(sub);
      // Cada línea conserva su elemento: así entra, cambia y sale sin que la lista parpadee
      const vivas = new Set(carro.map(clave));
      [...lista.children].forEach(li => {
        if (vivas.has(li.dataset.clave) || li.classList.contains('sale')) return;
        li.classList.add('sale'); li.inert = true; setTimeout(() => li.remove(), 220);
      });
      carro.forEach(x => {
        let li = [...lista.children].find(l => l.dataset.clave === clave(x) && !l.classList.contains('sale'));
        if (!li) {
          li = document.createElement('li'); li.dataset.clave = clave(x); li.className = 'entra'; li.innerHTML = LINEA;
          li.querySelector('strong').textContent = x.nombre;
          if (x.foto) { const img = new Image(64, 64); img.alt = ''; img.src = x.foto + (x.foto.includes('?') ? '&' : '?') + 'width=128'; li.querySelector('.mini').append(img); }
          li.querySelector('[data-quitar]').setAttribute('aria-label', con(T.textoQuitar, x.nombre));
          li.querySelector('[data-menos]').setAttribute('aria-label', con(T.textoMenos, x.nombre));
          li.querySelector('[data-mas]').setAttribute('aria-label', con(T.textoMas, x.nombre));
          lista.append(li); requestAnimationFrame(() => requestAnimationFrame(() => li.classList.remove('entra')));
        }
        li.querySelector('.var').textContent = `${x.variante ? x.variante + ' · ' : ''}${hqhCarrito.pesos(x.precio)} ${T.cu}`;
        li.querySelector('.cant').textContent = x.cantidad;
        li.querySelector('.sub').textContent = hqhCarrito.pesos(x.cantidad * x.precio);
        li.querySelector('[data-menos]').disabled = x.cantidad === 1;
        li.querySelector('[data-mas]').disabled = x.cantidad >= 20;
      });
    }
    function abrir(t) {
      titulo.textContent = t || base;
      pintar();
      if (!panel.open) panel.showModal();
      titulo.focus();
    }
    const envio = () => $('envio-texto').textContent;
    panel.addEventListener('click', async e => {
      if (e.target === panel || e.target.closest('[data-cerrar-carrito]')) return panel.close();
      const rec = e.target.closest('[data-rec]');
      if (rec) {
        rec.disabled = true;
        try { await hqhCarrito.agregar(rec.dataset.variante, 1); decir(`Agregó ${rec.dataset.rec}. ${envio()}`); }
        catch (err) { decir(err.message); }
        finally { rec.disabled = false; }
        return;
      }
      const li = e.target.closest('#lineas li'); if (!li || ocupado) return;
      const x = hqhCarrito.leer().find(y => clave(y) === li.dataset.clave); if (!x) return;
      const n = e.target.closest('[data-quitar]') ? 0 : e.target.closest('[data-mas]') ? Math.min(20, x.cantidad + 1)
        : e.target.closest('[data-menos]') ? Math.max(1, x.cantidad - 1) : null;
      if (n === null || n === x.cantidad) return;
      ocupado = true; lista.setAttribute('aria-busy', 'true');
      try {
        await hqhCarrito.cambiar(x.clave, n);
        decir(n ? `${x.nombre}: ${n}. ${envio()}` : `Quitó ${x.nombre}. ${envio()}`);
        if (!n) titulo.focus();
      } catch (err) { decir(err.message); hqhCarrito.refrescar().catch(() => {}); }
      finally { ocupado = false; lista.removeAttribute('aria-busy'); }
    });
    // El ícono del carrito de la cabecera (y «Ver el carrito» de la confirmación) abre la hoja en vez de ir a la página del carrito
    document.addEventListener('click', e => { if (e.target.closest('[data-carrito]')) { e.preventDefault(); abrir(); } });
    document.addEventListener('hqh:carrito', () => { if (panel.open) pintar(); });
    return { abrir, agregada: panel.dataset.agregada };
  })();
  if (zona && !producto.available) zona.hidden = true;
})();
