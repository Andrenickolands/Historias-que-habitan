# 002 — Que el menú lateral y el subrayado de la navegación respeten «reducir movimiento»

- **Estado**: DONE (11/12/2026). Comprobado en el inicio, la ficha y la categoría encendiendo solo la regla nueva (el navegador integrado no emula la preferencia): con ella, el menú queda en `animation: none` y el subrayado en `transition: none 0s`; sin ella, `de-lado 0.3s` y `transform 0.24s`, como antes.
- **Commit**: 8ebbff1
- **Severidad**: MEDIA
- **Categoría**: Accesibilidad
- **Alcance estimado**: 1 archivo (`herramientas/sitio.py`); 5 líneas nuevas

## Problema

Con «reducir movimiento» activado en el sistema, el menú lateral entra deslizándose y el subrayado de la navegación se dibuja de izquierda a derecha.

1. **El menú en las fichas.** En la plantilla de fichas, `herramientas/plantillas/ficha-producto.html:494`, código actual:
   ```css
   #menu[open]{animation:de-lado 300ms var(--curva)}
   ```
   El bloque de movimiento reducido de la misma plantilla (`herramientas/plantillas/ficha-producto.html:513-516`) no lo detiene: solo apaga transiciones y las animaciones de `.cargando`.
   ```css
   @media (prefers-reduced-motion:reduce){
     *{transition-duration:0ms!important;scroll-behavior:auto!important}
     .cargando *{animation:none!important}
   }
   ```
   Afecta a `ficha-producto.html`, todas las `pieza-*.html` y `ficha-lampara.html`.

2. **El menú en el inicio.** `css_base()` (`herramientas/sitio.py:868-880`) copia al inicio las reglas `#menu` y `@keyframes de-lado` de `prototipos/base.css` (líneas 59-61), pero se salta **todos** los bloques `@media`. La regla de `prototipos/base.css:133-136` que sí detiene la animación en las demás páginas nunca llega al inicio.

3. **El subrayado de la navegación de escritorio**, en `herramientas/sitio.py:582`, dentro de `@media (min-width:960px)`. Código actual:
   ```css
     .nav-escritorio a::after,.nav-escritorio button::after{content:"";position:absolute;left:0;right:0;bottom:9px;height:1px;background:currentColor;transform:scaleX(0);transform-origin:left;transition:transform 240ms cubic-bezier(.2,.7,.2,1)}
   ```
   No tiene protección en ninguna página. El `*{transition-duration:0ms!important}` de `base.css` y de la plantilla no alcanza los pseudoelementos `::after`.

## Objetivo

Con «reducir movimiento»:

- El menú lateral aparece en su sitio, sin deslizarse. Es lo mismo que ya hace la hoja del carrito en la ficha (`herramientas/plantillas/ficha-producto.html:417`: `.hoja[open]{animation:none}`).
- El subrayado aparece completo, sin trazarse.
- Sin la preferencia, nada cambia: el menú entra en 300 ms y el subrayado se dibuja en 240 ms.

Como `SITIO_CSS` llega a todas las páginas (inicio, fichas y las que se generan con `base.css`), una sola regla al final de `SITIO_CSS` lo arregla en todas. CSS objetivo, agregado a `SITIO_CSS`:

```css
/* Con «reducir movimiento», el menú lateral abre sin deslizarse y el subrayado de la navegación aparece sin trazarse (en todas las páginas, el inicio incluido) */
@media (prefers-reduced-motion:reduce){
  #menu[open]{animation:none}
  .nav-escritorio a::after,.nav-escritorio button::after{transition:none}
}
```

La cascada funciona sin `!important`:

- `#menu[open]` tiene la misma especificidad que la regla que anima, y `SITIO_CSS` va **después**:
  - del `#menu` de la plantilla, porque el marcador `/* sitio:ini */` está después de la línea 494;
  - del `css_base()` del inicio, porque `inicio_secciones.py:1112` concatena `css_base(...) + SITIO_CSS`;
  - de `base.css`, porque `construir_paginas.py:566` concatena `base.css + SITIO_CSS`.
- El selector del subrayado es el mismo que en `herramientas/sitio.py:582`, y la nueva regla va más abajo en la misma cadena.

## Convenciones del repositorio

- Las reglas de movimiento reducido van en un `@media (prefers-reduced-motion:reduce){…}` con un comentario en español que dice qué cambia. Ejemplo para imitar: `herramientas/sitio.py:83` (`@media (prefers-reduced-motion:reduce){button.flecha,.flecha-tip{transition:none}}`).
- `prototipos/` es salida generada: se edita `herramientas/sitio.py` y se reconstruye. La copia de `SITIO_CSS` dentro de la plantilla (entre `/* sitio:ini */` y `/* sitio:fin */`) se actualiza sola.

## Pasos

1. **`herramientas/sitio.py`**: busca la línea 604, la que empieza con `@media (max-width:359px){.util .u-txt{`. Es la última regla de la cadena `SITIO_CSS`; después vienen una línea vacía y el cierre `'''`. Inserta el «CSS objetivo» de arriba (comentario y bloque `@media`) justo después de esa línea y antes del cierre `'''`.
2. Reconstruye: `py -3 herramientas/construir_todo.py prototipos`.

## Límites

- **No toques**:
  - `prototipos/base.css`, el bloque de movimiento reducido de la plantilla ni `css_base()`. El bloque global de `base.css` y de la plantilla es el plan 005.
  - Cómo se cierra el menú. Hoy se cierra de golpe; es otro hallazgo.
  - El efecto del subrayado sin la preferencia.
- No uses `!important`: no hace falta (ver Objetivo).
- **No edites** `prototipos/` ni las copias sincronizadas de la plantilla.
- Si la línea 604 o la 582 no coinciden con lo citado, **detente y avisa**.

## Verificación

- **Mecánica**:
  - Construcción sin errores.
  - `grep -c "#menu\[open\]{animation:none}" prototipos/inicio.html prototipos/ficha-producto.html prototipos/categoria.html` da 1 o más en cada archivo.
- **Al ojo**: abre DevTools → Rendering → «Emulate CSS media feature prefers-reduced-motion: reduce».
  - **Menú**: a 375 px, abre el menú (botón de la cabecera) en http://localhost:4173/inicio.html, `ficha-producto.html` y `categoria.html`. Aparece en su lugar, sin deslizarse. Con el menú abierto, en la consola, `getComputedStyle(document.getElementById('menu')).animationName` da `"none"`.
  - **Subrayado**: a 1440 px, pasa el cursor por los enlaces de la navegación. El subrayado aparece completo, sin crecer. `getComputedStyle(document.querySelector('.nav-escritorio a'), '::after').transitionDuration` da `"0s"`.
  - **Sin emulación**: quita la emulación y repite. El menú entra deslizándose (300 ms) y el subrayado se dibuja (240 ms), como antes.
- **Listo cuando**: con «reducir movimiento», ni el menú ni el subrayado se mueven en el inicio, las fichas y las páginas de categoría, y sin la preferencia todo se ve igual que antes.
