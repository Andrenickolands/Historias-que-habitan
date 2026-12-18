# 005 — Que «reducir movimiento» quite el movimiento, pero no los cambios de color ni los fundidos

- **Estado**: DONE (11/12/2026). Se sumaron dos páginas hechas a mano que el plan no tenía y que apagaban todo igual: `prototipos/pago.html` y `prototipos/quiz-orientacion.html` (misma lista de propiedades; se conservan `.monograma{animation:none}` y `.paso{animation:none}`). Comprobado en el navegador simulando la preferencia (reglas `reduce` encendidas y `no-preference` apagadas): el favorito conserva su fundido de color de 160 ms sin `scale`, la foto de la tarjeta no crece, y la luz de la lámpara se funde en 200 ms sin `filter`.
- **Commit**: 8ebbff1
- **Severidad**: MEDIA
- **Categoría**: Accesibilidad
- **Alcance estimado**: 4 archivos (`prototipos/base.css`, `herramientas/plantillas/ficha-producto.html`, `herramientas/construir_ficha_lampara.py`, `herramientas/construir_paginas.py`); 4 reglas

## Problema

Cuando la persona pide «reducir movimiento», el sitio apaga **todas** las transiciones, incluidas las que no mueven nada: el cambio de color al pasar el cursor, el fundido de las flechas y la luz de la lámpara. La interfaz pasa a responder a golpes. La preferencia pide menos movimiento, no ninguna respuesta (AUDIT §6: «Reduced motion means fewer and gentler animations, not zero — keep transitions that aid comprehension, remove position changes»).

1. **`prototipos/base.css:133-136`**. Es fuente escrita a mano y se incrusta en todas las páginas que genera `construir_paginas.py` (línea 566: `base.css + SITIO_CSS`), es decir, todas menos el inicio y las fichas. Código actual:
   ```css
   @media (prefers-reduced-motion:reduce){
     @view-transition{navigation:none}
     *{transition-duration:0ms!important;animation:none!important;scroll-behavior:auto!important}
   }
   ```
2. **`herramientas/plantillas/ficha-producto.html:513-516`**. Aplica a `ficha-producto.html`, todas las `pieza-*.html` y `ficha-lampara.html`. Código actual:
   ```css
   @media (prefers-reduced-motion:reduce){
     *{transition-duration:0ms!important;scroll-behavior:auto!important}
     .cargando *{animation:none!important}
   }
   ```
   Además, `*` no alcanza `::before` ni `::after`, así que lo que se mueve en pseudoelementos sigue moviéndose.
3. **La luz de la lámpara se prende de golpe.** En la ficha de la lámpara, `herramientas/construir_ficha_lampara.py:99`:
   ```css
   @media (prefers-reduced-motion:reduce){.escena::before,.escena .halo,.escena .pantalla,.luz-foto small{transition:none!important}}
   ```
   En la página de lámparas, `herramientas/construir_paginas.py:459`:
   ```css
   @media (prefers-reduced-motion:reduce){.escena::before,.escena .halo,.escena .pantalla{transition:none!important}}
   ```
   La luz es un fundido de opacidad y color (350 ms al apagar, 700 ms al prender): no mueve nada.

## Objetivo

Con «reducir movimiento»:

- **Se quedan** las transiciones que no mueven nada, con su duración de siempre: opacidad, visibilidad, colores de fondo, letra, borde, contorno y subrayado, relleno y trazo de los SVG, y sombra.
- **Se apaga** todo lo que desplaza, gira o cambia de tamaño (`transform`, `translate`, `scale`, `bottom`, `width`, `flex-grow` y demás), porque ya no está en la lista de propiedades que se animan.
- Las animaciones con `@keyframes` siguen apagadas en las páginas de `base.css`. En este sitio todas desplazan algo: el menú, la hoja de filtros, el brillo de los esqueletos.
- **La luz de la lámpara** se prende y se apaga con un fundido corto de 200 ms. El brillo (`filter`) cambia de golpe, y la perilla del interruptor salta en lugar de deslizarse.

La lista de propiedades permitidas se fuerza con `transition-property … !important` sobre `*,*::before,*::after`. Cada elemento conserva sus propias duraciones; donde la lista de duraciones es más corta, el navegador la repite.

CSS objetivo para `prototipos/base.css`, en lugar de las líneas 133-136:

```css
@media (prefers-reduced-motion:reduce){
  @view-transition{navigation:none}
  /* Menos movimiento, no cero: se apaga lo que se desplaza o cambia de tamaño; los cambios de color y los fundidos se quedan */
  *,*::before,*::after{transition-property:opacity,visibility,color,background-color,border-color,outline-color,text-decoration-color,fill,stroke,box-shadow!important;animation:none!important;scroll-behavior:auto!important}
}
```

CSS objetivo para la plantilla, en lugar de `herramientas/plantillas/ficha-producto.html:513-516`:

```css
@media (prefers-reduced-motion:reduce){
  /* Menos movimiento, no cero: se apaga lo que se desplaza o cambia de tamaño; los cambios de color y los fundidos se quedan */
  *,*::before,*::after{transition-property:opacity,visibility,color,background-color,border-color,outline-color,text-decoration-color,fill,stroke,box-shadow!important;scroll-behavior:auto!important}
  .cargando *{animation:none!important}
}
```

CSS objetivo para `herramientas/construir_ficha_lampara.py:99`:

```css
@media (prefers-reduced-motion:reduce){.escena::before,.escena .halo,.escena .pantalla,.luz-foto small{transition-duration:200ms!important}}
```

CSS objetivo para `herramientas/construir_paginas.py:459`:

```css
@media (prefers-reduced-motion:reduce){.escena::before,.escena .halo,.escena .pantalla{transition-duration:200ms!important}}
```

La lámpara necesita su propia regla porque `.luces[data-luz=on] .halo{…transition-duration:700ms}` y `.luces li.prendida .halo{…transition-duration:700ms,500ms}` alargarían el fundido. Su `!important` de 200 ms gana por especificidad, y la lista global de propiedades deja fuera `filter`.

## Convenciones del repositorio

- `prototipos/base.css` es la única fuente escrita a mano dentro de `prototipos/`. `construir_paginas.py:566` la lee y la incrusta en cada página. Las demás páginas de `prototipos/` se generan y no se editan.
- La plantilla `herramientas/plantillas/ficha-producto.html` se edita a mano **fuera** de los marcadores `/* sitio:ini */ … /* sitio:fin */`. El bloque de las líneas 513-516 está fuera de ellos.
- Los comentarios dicen el porqué, en español. Ejemplo para imitar: el comentario de `herramientas/sitio.py:609`.

## Pasos

1. **`prototipos/base.css:133-136`**: reemplaza el bloque citado en el Problema 1 por su CSS objetivo.
2. **`herramientas/plantillas/ficha-producto.html:513-516`**: reemplaza el bloque citado en el Problema 2 por su CSS objetivo.
3. **`herramientas/construir_ficha_lampara.py:99`**: reemplaza la línea citada por su CSS objetivo. Solo cambia `transition:none!important` por `transition-duration:200ms!important`.
4. **`herramientas/construir_paginas.py:459`**: el mismo cambio en la línea citada.
5. Reconstruye: `py -3 herramientas/construir_todo.py prototipos`.

## Límites

- **No toques el inicio** (`herramientas/inicio_secciones.py`). No carga `base.css`, y cada sección tiene su propia regla de movimiento reducido. Además, otra sesión está armando sus escenas con scroll (decidido el 11/12/2026). Revisar el inicio con este mismo criterio queda pendiente para cuando esas escenas estén listas.
- **No toques**:
  - Las reglas puntuales que ya existen, como `button.flecha,.flecha-tip{transition:none}` en `herramientas/sitio.py:83`, `.hoja[open]{animation:none}` o `.tonos:not([hidden]){animation:none}`.
  - El menú lateral (plan 002).
- **No agregues** fundidos nuevos: solo se conservan los que ya existen.
- Si el código no coincide con lo citado, **detente y avisa**.

## Verificación

- **Mecánica**:
  - Construcción sin errores.
  - `grep -l "transition-duration:0ms!important" prototipos/*.html herramientas/plantillas/ficha-producto.html` no devuelve nada.
  - `grep -c "transition-duration:200ms!important" prototipos/ficha-lampara.html prototipos/lamparas.html` da 1 o más en cada uno.
- **Al ojo**, con DevTools → Rendering → «Emulate CSS media feature prefers-reduced-motion: reduce»:
  - **Favorito**: en http://localhost:4173/categoria.html, a 1440 px, pasa el cursor por el corazón de una tarjeta. El fondo cambia con un fundido corto, no de golpe. En la consola, `getComputedStyle(document.querySelector('.fav')).transitionProperty` empieza por `opacity, visibility, color, background-color` y `transitionDuration` no es `0s`.
  - **Foto de la tarjeta**: en la misma página, la foto no crece al pasar el cursor.
  - **Lámpara**: en `ficha-lampara.html`, prende y apaga la luz. Se funde en unos 200 ms y la perilla salta sin deslizarse. `getComputedStyle(document.querySelector('.escena .halo')).transitionDuration` da `0.2s`.
  - **WhatsApp**: en `ficha-producto.html` a 375 px, al bajar, el botón de WhatsApp cambia de altura sin deslizarse.
  - **Sin emulación**: quítala y repite. Todo se ve como antes, y la luz se prende en 700 ms.
- **Listo cuando**: con «reducir movimiento» nada se desplaza ni crece en las fichas ni en las páginas de catálogo, pero los colores y los fundidos siguen respondiendo.
