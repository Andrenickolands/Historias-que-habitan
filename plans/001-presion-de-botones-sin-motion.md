# 001 — Quitar la capa Motion que falla y dejar la presión de los botones en CSS

- **Estado**: DONE (11/12/2026). Al ejecutarlo aparecieron tres puntos que el plan no tenía, y se arreglaron igual: la regla propia `.boton.principal.comprar` de `herramientas/plantillas/ficha-producto.html:197` y la copia de `.boton.comprar` en `prototipos/pago.html:167` también recibieron `,scale 160ms cubic-bezier(0.23, 1, 0.32, 1)`; y la `sumar()` propia de la ficha ahora avisa con `hqh:carrito`, porque sin eso el contador no saltaba al agregar desde la ficha.
- **Commit**: 8ebbff1
- **Severidad**: ALTA
- **Categoría**: Física y origen (respuesta al presionar) · Rendimiento
- **Alcance estimado**: 3 archivos (`herramientas/sitio.py`, `DESIGN.md`, `docs/handoff-desarrollo.md`); unas 45 líneas
- **Decisión del negocio**: resolverlo sin librerías, solo con CSS (11/12/2026)

## Problema

La capa de animación con Motion nunca funciona y, al fallar, apaga la respuesta al presionar de **todos** los botones del sitio.

`herramientas/sitio.py:835-857` (dentro de la cadena `ALTA_JS`). Código actual:

```js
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
```

Evidencia, medida en Chrome durante la auditoría: el módulo `motion@11.18.2/+esm` de jsDelivr exporta `animate`, pero `press` y `hover` llegan `undefined` (`TypeError: m.hover is not a function`). Por eso:

1. La línea 841 pone la clase `con-motion` en `<html>` **antes** de que la 842 falle.
2. El error se calla en la línea 856 (`.catch(() => {})`).
3. La clase `con-motion` apaga la presión de CSS que debía quedar de respaldo. Está en `herramientas/sitio.py:609-614`; código actual:

```css
/* Botones: al presionar ceden un poco, como un botón de verdad; los secundarios con un trazo que se ve */
@media (prefers-reduced-motion:no-preference){
  :is(.boton,.pf-boton,.bv-boton,.agregar,.ver-todo a,.nuevo-cta,.fav-ficha,.arco-cta){transition-property:background-color,border-color,color,scale;transition-duration:160ms;transition-timing-function:ease-out}
  :is(.boton,.pf-boton,.bv-boton,.agregar,.ver-todo a,.nuevo-cta,.fav-ficha):active{scale:.96}
  html.con-motion :is(.boton,.pf-boton,.bv-boton,.agregar,.ver-todo a,.nuevo-cta,.fav-ficha):active{scale:none}
}
```

Resultado: **ningún botón responde al presionar**. El acercamiento con Motion, el latido con Motion y el salto del contador nunca se registran. Además, cada página pide un módulo a un CDN externo que no sirve para nada.

Otros dos problemas en el mismo tramo:

- **El botón de comprar no se anima al presionar.** `.boton.comprar` (`herramientas/sitio.py:567`) tiene su propia transición, y su especificidad (0,2,0) le gana a la de `:is(…)` (0,1,1). Esa transición no incluye `scale`, así que el botón salta de tamaño sin animación:
  ```css
  .boton.comprar{background:#F4D9A0;border-color:#B8862B;border-width:1.5px;color:var(--tinta);font-weight:600;box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 8px 18px -8px rgba(49,38,32,.32);transition:background-color 180ms ease-out,box-shadow 180ms ease-out,translate 180ms ease-out}
  ```
- **Faltan botones en la lista de CSS.** Estos no tienen respuesta al presionar:
  - `.atajo`, `.menu-dest`, `.fav` y `.fav-foto` (sí estaban en la lista de Motion).
  - Los íconos de la cabecera: `.util` y `.boton-icono`, que incluye el botón de cerrar.
  - Los botones de cantidad: `.cantidad button`.

El corazón **sí** late hoy, con CSS (`herramientas/sitio.py:518-521`, ya protegido con `prefers-reduced-motion:no-preference`): se conserva tal cual.

`DESIGN.md:75` y `docs/handoff-desarrollo.md:91` describen la capa Motion como si funcionara.

## Objetivo

Sin librerías de animación:

- **Presión**: en CSS, `scale: .97` al presionar, en 160 ms, con salida fuerte `cubic-bezier(0.23, 1, 0.32, 1)` (AUDIT §3: «scale(0.97) on :active, 160ms ease-out»). Los colores siguen con `ease-out` en 160 ms, como hoy.
- **Latido del corazón**: queda el de CSS (`latido`, 320 ms, escala 1,2).
- **Salto del contador del carrito**: con la animación nativa del navegador (`element.animate`), de 1 a 1,2 y vuelta en 300 ms. No se reinicia si ya está saltando.
- **Movimiento reducido**: no hay presión ni salto; los colores siguen cambiando.

CSS objetivo, en lugar de `herramientas/sitio.py:609-614`:

```css
/* Botones: al presionar ceden un poco (0,97 en 160 ms, salida fuerte), como un botón de verdad; los secundarios con un trazo que se ve */
@media (prefers-reduced-motion:no-preference){
  :is(.boton,.pf-boton,.bv-boton,.agregar,.ver-todo a,.nuevo-cta,.fav-ficha,.arco-cta,.atajo,.menu-dest,.fav,.fav-foto,.util,.boton-icono,.cantidad button){transition-property:background-color,border-color,color,scale;transition-duration:160ms;transition-timing-function:ease-out,ease-out,ease-out,cubic-bezier(0.23, 1, 0.32, 1)}
  :is(.boton,.pf-boton,.bv-boton,.agregar,.ver-todo a,.nuevo-cta,.fav-ficha,.atajo,.menu-dest,.fav,.fav-foto,.util,.boton-icono,.cantidad button):active{scale:.97}
}
```

`.arco-cta` queda en la lista de transición, pero no en la de `:active`, como hoy: es un `<span>` dentro del enlace del arco y se presiona el arco entero.

JS objetivo, en lugar de `herramientas/sitio.py:835-857`:

```js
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
```

## Convenciones del repositorio

- `prototipos/` es salida generada. Se edita el generador (`herramientas/sitio.py`) y se reconstruye.
- La plantilla `herramientas/plantillas/ficha-producto.html` lleva **copias** de `SITIO_CSS` y `SITIO_JS` entre marcadores:
  - CSS entre `/* sitio:ini */` y `/* sitio:fin */`.
  - JS entre `<!-- sitio-js:ini -->` y `<!-- sitio-js:fin -->`.
  - `sincronizar()` las reescribe en cada construcción (`herramientas/construir_paginas.py:615-616`), así que las líneas 704-708 y 1835-1857 de la plantilla **no se editan a mano**: cambian solas al reconstruir.
- Comentarios y textos en español. La curva fuerte se escribe literal, `cubic-bezier(0.23, 1, 0.32, 1)`, como ya se escriben las curvas en este archivo (por ejemplo `herramientas/sitio.py:582`).
- Ejemplo de regla ya protegida con movimiento reducido, para imitar: `herramientas/sitio.py:518-521` (`@media (prefers-reduced-motion:no-preference){ … latido … }`).

## Pasos

1. **`herramientas/sitio.py:609-614`**: reemplaza ese bloque de seis líneas, empezando por el comentario `/* Botones: al presionar ceden un poco…`, por el «CSS objetivo» de arriba. La línea `html.con-motion …{scale:none}` desaparece.
2. **`herramientas/sitio.py:567`**: en la regla `.boton.comprar{…}`, cambia solo su `transition`.
   - De: `transition:background-color 180ms ease-out,box-shadow 180ms ease-out,translate 180ms ease-out}`
   - A: `transition:background-color 180ms ease-out,box-shadow 180ms ease-out,translate 180ms ease-out,scale 160ms cubic-bezier(0.23, 1, 0.32, 1)}`
3. **`herramientas/sitio.py:835-857`**: reemplaza el bloque completo, desde el comentario `/* Motion (motion.dev, …` hasta su `})();` final (antes de la línea `'''.replace('__FOTOS__', …)`), por el «JS objetivo» de arriba.
4. **`DESIGN.md:75`**: reemplaza el párrafo que empieza con `Motion (motion.dev) en JavaScript puro:` por:
   > Sin librerías de animación (decidido el 11/12/2026: Motion 11.18.2 no trae `press` ni `hover`, la capa fallaba en silencio y dejaba los botones sin respuesta). En CSS: al presionar, los botones ceden a 0,97 en 160 ms con salida fuerte (`cubic-bezier(0.23, 1, 0.32, 1)`); las fotos de las tarjetas se acercan al pasar el cursor; el corazón late al guardar. El contador del carrito salta al agregar con la animación nativa del navegador (`element.animate`). Duraciones de 160 a 500 ms con salida exponencial. Con «reducir movimiento» no hay presión, acercamiento, latido ni salto.

   Toca solo esa línea: el resto de `DESIGN.md` puede tener cambios de otra sesión sin guardar.
5. **`docs/handoff-desarrollo.md:91`**: reemplaza la fila de la tabla que empieza con `| Movimiento (Motion) |` por:
   ```
   | Movimiento | Que los controles respondan como objetos | Sin librerías (decidido el 11/12/2026: Motion 11.18.2 no trae `press` ni `hover` y fallaba en silencio). En CSS, los botones ceden a 0,97 al presionar (160 ms, `cubic-bezier(0.23, 1, 0.32, 1)`), las fotos de las tarjetas se acercan un 4,5 % al pasar el cursor y el corazón late al guardar; el contador del carrito salta al agregar con la animación nativa del navegador (`element.animate`) | Fuera del inicio nada se mueve por hacer scroll; el inicio sí tiene escenas con scroll (DESIGN §9, decidido el 11/12/2026). Con «reducir movimiento» no hay presión, acercamiento, latido ni salto |
   ```
6. Reconstruye: `py -3 herramientas/construir_todo.py prototipos`. En una consola de Windows con problemas de acentos, antepón `PYTHONIOENCODING=utf-8`.

## Límites

- **No toques**:
  - El latido de CSS (`herramientas/sitio.py:518-521`).
  - El acercamiento de fotos de CSS (`herramientas/sitio.py:641-645`); ese es el plan 003.
  - Las flechas (`button.flecha`).
  - El botón de WhatsApp (`.wa-flotante`): su transición de `bottom` vive en la plantilla con la misma especificidad, y meterlo en `:is(…)` la borraría.
- **No edites a mano** las copias sincronizadas dentro de `herramientas/plantillas/ficha-producto.html`, ni nada en `prototipos/`.
- **No agregues** dependencias ni otro CDN, y no actualices Motion: el negocio decidió hacerlo sin librerías.
- **No agregues** acercamiento nuevo a `.combinan`, `.blog-tarjeta`, `.cierre-foto` ni a las fotos de la galería de la ficha (`.fotos li`). Hoy no se acercan, y unificar el acercamiento es otro hallazgo.
- Si alguna línea citada no coincide con lo que encuentras (el código cambió desde el commit `8ebbff1`), **detente y avisa** en lugar de improvisar.

## Verificación

- **Mecánica**:
  - Construcción sin errores: `py -3 herramientas/construir_todo.py prototipos`.
  - `grep -rl "motion@\|con-motion" herramientas prototipos` no devuelve nada.
  - `grep -c "scale:.97" herramientas/plantillas/ficha-producto.html` da 1 o más (la copia sincronizada se actualizó).
- **Al ojo**: con el servidor (`py -3 -m http.server 4173 --bind 127.0.0.1 --directory prototipos`), abre http://localhost:4173/ficha-producto.html a 375 y a 1440 px.
  - **«Agregar al carrito»**: mantenlo presionado. Cede un poco (0,97) de inmediato, sin rebote, y al soltar vuelve a su tamaño en 160 ms. En DevTools, «Force element state → :active» debe dar `scale` computado `0.97`.
  - **Animaciones al 10 %** (panel Animations): la presión arranca rápido y frena al final; no empieza lenta.
  - **Más botones**: el corazón de la foto (`.fav-foto`), los botones de cantidad, los íconos de la cabecera y el botón de cerrar del carrito también ceden al presionar.
  - **Contador del carrito**: al agregar, salta una vez a 1,2 y vuelve en 300 ms. Si presionas «+» varias veces seguidas, el salto no vuelve a empezar desde cero mientras dura.
  - **Corazón**: al guardar en favoritos late una vez (320 ms, escala 1,2).
  - **Red** (pestaña Network): no hay ninguna petición a `cdn.jsdelivr.net/npm/motion`.
  - **Movimiento reducido** (Rendering → «Emulate CSS media feature prefers-reduced-motion: reduce»): presionar no cambia el tamaño, el contador no salta y los colores siguen cambiando al pasar el cursor.
- **Listo cuando**:
  - Todos los botones de la lista ceden a 0,97 al presionar en la ficha, en el inicio y en `categoria.html`.
  - No queda rastro de Motion en `herramientas/` ni en `prototipos/`.
  - `DESIGN.md` y `docs/handoff-desarrollo.md` describen lo que realmente pasa.
