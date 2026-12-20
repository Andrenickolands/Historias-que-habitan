/* Carrito de la tienda (tema de Shopify): la misma interfaz que window.hqhCarrito del prototipo (herramientas/sitio.py · CARRITO_JS),
   pero el carrito es el de Shopify. Lee el carrito que trae la página y lo actualiza con la API del carrito (/cart/add.js, /cart.js).
   Las piezas se agregan por su variante: el botón que se toca lleva data-variante. */
window.hqhCarrito = (() => {
  const A = window.hqhAjustes || {}, RAIZ = A.raiz || '/', GRATIS = +A.envioGratis || __ENVIO_GRATIS__;
  const pesos = (f => n => '$' + f.format(Math.round(n)))(new Intl.NumberFormat('es-CO'));   // un solo formateador
  const convertir = c => (c && c.items ? c.items.map(x => ({
    id: x.variant_id, clave: x.key, nombre: x.product_title,
    variante: x.variant_title && x.variant_title !== 'Default Title' ? x.variant_title : '',
    precio: x.final_price / 100, cantidad: x.quantity, url: x.url, foto: x.image
  })) : []);
  let carro = convertir(A.carritoInicial), ultimo = null;
  // La variante del último botón tocado (estantería del inicio, ficha): el guion de la sección llama a sumar() sin ella
  document.addEventListener('click', e => { const b = e.target.closest('[data-variante]'); if (b) ultimo = b.dataset.variante; }, true);

  const leer = () => carro.map(x => ({ ...x }));
  const guardar = c => { carro = c; };
  const piezas = c => c.reduce((t, x) => t + (x.cantidad || 0), 0);
  const subtotal = c => c.reduce((t, x) => t + x.cantidad * x.precio, 0);
  const falta = sub => Math.max(0, GRATIS - sub);
  const avisoEnvio = sub => !sub ? `Envío gratis desde ${pesos(GRATIS)}.`
    : falta(sub) ? `Ya casi lo tiene: agregue algo más por ${pesos(falta(sub))} y el envío le sale gratis.` : 'Su pedido ya tiene envío gratis.';
  const avisar = () => document.dispatchEvent(new Event('hqh:carrito'));

  async function refrescar() {
    const r = await fetch(RAIZ + 'cart.js', { headers: { Accept: 'application/json' } });
    carro = convertir(await r.json()); avisar(); return leer();
  }
  async function agregar(id, cantidad = 1, propiedades) {
    const r = await fetch(RAIZ + 'cart/add.js', {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({ items: [{ id: +id, quantity: cantidad, properties: propiedades || {} }] })
    });
    if (!r.ok) { const e = await r.json().catch(() => ({})); throw new Error(e.description || e.message || (A.textos || {}).noAgregado || 'No se pudo agregar.'); }
    return refrescar();
  }
  async function cambiar(clave, cantidad) {
    const r = await fetch(RAIZ + 'cart/change.js', {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({ id: clave, quantity: cantidad })
    });
    if (!r.ok) { const e = await r.json().catch(() => ({})); throw new Error(e.description || e.message || 'No se pudo cambiar.'); }
    carro = convertir(await r.json()); avisar(); return leer();
  }
  // Suma una pieza al momento (para que la página responda de inmediato) y la guarda en Shopify. Con tope devuelve null si no caben más.
  function sumar(item, tope = Infinity) {
    const id = item.id || ultimo; ultimo = null;
    const c = leer(), igual = c.find(x => (id && String(x.id) === String(id)) || (x.nombre === item.nombre && x.variante === (item.variante || '')));
    if ((igual ? igual.cantidad : 0) + item.cantidad > tope) return null;
    igual ? igual.cantidad += item.cantidad : c.push({ ...item, id });
    carro = c; avisar();
    if (id) agregar(id, item.cantidad).catch(err => { if (window.anunciar) window.anunciar(err.message); refrescar(); });
    return c;
  }
  return { CLAVE: 'hqh-carrito', GRATIS, pesos, leer, guardar, piezas, subtotal, falta, avisoEnvio, sumar, agregar, cambiar, refrescar };
})();

/* Suscripción al boletín desde el modal de bienvenida: la guarda como cliente de Shopify (formulario de clientes), con la etiqueta
   «boletin» y, si autorizó WhatsApp, «whatsapp». [POR CONFIRMAR al montar: que Shopify guarde el celular y no pida verificación] */
window.hqhSuscribir = datos => {
  const f = new FormData();
  f.append('form_type', 'customer'); f.append('utf8', '✓');
  f.append('contact[email]', datos.correo || '');
  f.append('contact[tags]', ['boletin', datos.wa && 'whatsapp', datos.lugar].filter(Boolean).join(','));
  if (datos.wa && datos.celular) f.append('contact[phone]', '+57' + datos.celular);
  if (datos.conCorreo) f.append('contact[accepts_marketing]', 'true');
  return fetch(((window.hqhAjustes || {}).raiz || '/') + 'contact', { method: 'POST', body: f }).catch(() => {});
};
