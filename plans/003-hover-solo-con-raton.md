# 003 — Que lo que se mueve al pasar el cursor solo se mueva con un ratón de verdad

- **Estado**: DONE (11/12/2026). Comprobado en el navegador con el ratón real, el teclado y la emulación de celular (`hover:none`, `pointer:coarse`): con ratón, el arco sube 10 px y crece a 1,03, la foto de la tarjeta crece a 1,045 y «Agregar al carrito» sube 1 px; con Tab, el arco queda quieto y aparece el contorno de foco; en celular, con `:hover` activo, el arco queda en `transform: none`.
- **Commit**: 8ebbff1
- **Severidad**: MEDIA
- **Categoría**: Accesibilidad · Propósito
- **Alcance estimado**: 4 archivos (`herramientas/sitio.py`, `herramientas/inicio_secciones.py`, `herramientas/plantillas/ficha-producto.html`, `prototipos/pago.html`); 8 reglas
- **Depende de**: 001 (los dos tocan las reglas de `.boton.comprar`; ejecuta 001 primero)

## Problema

En un celular, el toque activa `:hover` y lo deja pegado hasta tocar otra cosa. Después de tocar, la tarjeta o el arco quedan agrandados o levantados. Estas reglas mueven o agrandan cosas con `:hover` sin preguntar si hay cursor. Varias también lo hacen con `:focus-visible`, así que al recorrer la página con Tab las fotos crecen y los arcos saltan además del contorno de foco.

1. **Arcos del inicio.** `herramientas/inicio_secciones.py:269`, código actual:
   ```css
   .arcos a:hover .arco,.arcos a:focus-visible .arco{transform:translateY(-10px) scale(1.03);box-shadow:0 14px 28px rgba(49,38,32,.14)}
   ```
2. **Fotos de los arcos con foto.** `herramientas/inicio_secciones.py:301`, código actual:
   ```css
   .arcos-foto a:hover .arco-img svg,.arcos-foto a:focus-visible .arco-img svg{transform:scale(1.06)}
   ```
3. **Guías.** `herramientas/inicio_secciones.py:418`, código actual:
   ```css
   .guias a:hover .g-img svg,.guias a:focus-visible .g-img svg{transform:scale(1.04)}
   ```
4. **Novedades.** `herramientas/inicio_secciones.py:558`, código actual:
   ```css
   .nueva a:hover .arte,.nueva a:focus-visible .arte{transform:scale(1.05)}
   ```
5. **Botón de comprar.** `herramientas/sitio.py:568`; sube 1 px. Código actual:
   ```css
   .boton.comprar:hover{background:#EDCB85;border-color:#9C6F22;translate:0 -1px;box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 12px 22px -10px rgba(49,38,32,.38)}
   ```
   Tampoco tiene protección para movimiento reducido en el inicio, que no carga el bloque global de `base.css`.
   El mismo `translate:0 -1px` está en dos reglas propias con más especificidad, encontradas al ejecutar el plan 001:
   - `herramientas/plantillas/ficha-producto.html:198`, CSS propio de la plantilla fuera de los marcadores `sitio`:
     ```css
     .boton.principal.comprar:hover{background:var(--compra-hover);border-color:#9C6F22;translate:0 -1px;box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 12px 22px -10px rgba(49,38,32,.38)}
     ```
   - `prototipos/pago.html:168`, página hecha a mano:
     ```css
     .boton.comprar:hover{background:#EDCB85;border-color:#9C6F22;translate:0 -1px;box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 12px 22px -10px rgba(49,38,32,.38)}
     ```
6. **Fotos de las tarjetas.** `herramientas/sitio.py:641-645`; está protegido para movimiento reducido, pero no para el tacto ni para el teclado. Código actual:
   ```css
   @media (prefers-reduced-motion:no-preference){
     .foto-img{transition:scale 600ms cubic-bezier(.2,.7,.2,1)}
     :is(.tarjeta,.nueva) a:is(:hover,:focus-visible) .foto-img,.guias a:is(:hover,:focus-visible) .foto-img,
     .arcos-foto a:is(:hover,:focus-visible) .foto-img{scale:1.045}
   }
   ```

## Objetivo

- Todo lo que **se mueve o cambia de tamaño** al pasar el cursor queda dentro de `@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)`, solo con `:hover`. Es el patrón de AUDIT §6: «`@media (hover: hover) and (pointer: fine)`, touch fires false hovers on tap».
- Con el **teclado** queda el contorno de foco que ya existe, sin movimiento:
  - Arcos: `.arcos a:focus-visible .arco-cta{outline:…}` en `inicio_secciones.py:271`.
  - Arcos con foto: `.arcos-foto a:focus-visible .arco{outline:…}` en la línea 304.
  - Guías: el `outline` de la línea 419.
  - Novedades: el `outline` de la línea 559.
  - Tarjetas: el foco global.
- Los **cambios de color** al pasar el cursor o al enfocar no cambian. Por ejemplo, el botón del arco con foto que se vuelve claro (`inicio_secciones.py:302`), la capa oscura de las guías y el color del botón de comprar.
- Valores y duraciones iguales a los de hoy (unificarlos es otro hallazgo): arco 250 ms y `translateY(-10px) scale(1.03)`; foto del arco 600 ms y 1,06; guía 300 ms y 1,04; novedad 400 ms y 1,05; foto de tarjeta 600 ms y 1,045; comprar −1 px.

CSS objetivo, regla por regla:

```css
/* 1 · inicio_secciones.py, en lugar de la línea 269 */
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){
  .arcos a:hover .arco{transform:translateY(-10px) scale(1.03);box-shadow:0 14px 28px rgba(49,38,32,.14)}
}

/* 2 · inicio_secciones.py, en lugar de la línea 301 */
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){.arcos-foto a:hover .arco-img svg{transform:scale(1.06)}}

/* 3 · inicio_secciones.py, en lugar de la línea 418 */
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){.guias a:hover .g-img svg{transform:scale(1.04)}}

/* 4 · inicio_secciones.py, en lugar de la línea 558 */
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){.nueva a:hover .arte{transform:scale(1.05)}}
```

```css
/* 5 · sitio.py, línea 568 sin el «translate:0 -1px;» */
.boton.comprar:hover{background:#EDCB85;border-color:#9C6F22;box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 12px 22px -10px rgba(49,38,32,.38)}
/* y, en una línea nueva justo después (antes de .boton.comprar:active, para que al presionar vuelva a 0) */
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){.boton.comprar:hover{translate:0 -1px}}
```

```css
/* 6 · sitio.py, en lugar de las líneas 641-645 */
@media (prefers-reduced-motion:no-preference){
  .foto-img{transition:scale 600ms cubic-bezier(.2,.7,.2,1)}
}
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){
  :is(.tarjeta,.nueva) a:hover .foto-img,.guias a:hover .foto-img,.arcos-foto a:hover .foto-img{scale:1.045}
}
```

Las reglas de movimiento reducido que ya existen, por ejemplo `inicio_secciones.py:278` y `:314` con `transform:none`, quedan como están: ya no hacen falta, pero no estorban.

## Convenciones del repositorio

- El sitio ya protege lo que depende del cursor con `@media (hover:hover)`, por ejemplo `herramientas/sitio.py` en el CSS de las flechas: `@media (hover:hover){button.flecha:hover{…}}`. También usa `@media (hover:hover) and (pointer:fine){.pista.arrastrable{cursor:grab}}`; este plan usa esa misma forma y le suma `(prefers-reduced-motion:no-preference)`.
- `prototipos/` es salida generada: se editan `herramientas/inicio_secciones.py` y `herramientas/sitio.py` y se reconstruye.

## Pasos

1. **`herramientas/inicio_secciones.py:269`**: reemplaza la línea citada en el Problema 1 por el bloque «1» del CSS objetivo.
2. **`herramientas/inicio_secciones.py:301`**: reemplaza la línea citada en el Problema 2 por el bloque «2». Deja la línea 302 (colores del botón del arco) igual.
3. **`herramientas/inicio_secciones.py:418`**: reemplaza la línea citada en el Problema 3 por el bloque «3».
4. **`herramientas/inicio_secciones.py:558`**: reemplaza la línea citada en el Problema 4 por el bloque «4».

   Los números de línea de los pasos 2 a 4 se corren cuando el paso 1 agrega líneas. Ubica cada regla por su texto, no por su número.
5. **`herramientas/sitio.py:568`**:
   - En `.boton.comprar:hover{…}`, borra solo `translate:0 -1px;`.
   - En una línea nueva **entre la 568 y la 569** (`.boton.comprar:active{…}`), agrega la regla protegida del bloque «5».
   - No toques la línea 567: el plan 001 le agregó `scale` a su `transition`.
6. **Las otras dos reglas del botón de comprar** (Problema 5): haz lo mismo que en el paso 5.
   - `herramientas/plantillas/ficha-producto.html:198`: borra `translate:0 -1px;` de `.boton.principal.comprar:hover{…}`. En una línea nueva entre la 198 y la 199 (`.boton.principal.comprar:active{…}`), agrega `@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){.boton.principal.comprar:hover{translate:0 -1px}}`.
   - `prototipos/pago.html:168`: borra `translate:0 -1px;` de `.boton.comprar:hover{…}`. En una línea nueva entre la 168 y la 169 (`.boton.comprar:active{translate:0 0}`), agrega la misma regla protegida del bloque «5».
7. **`herramientas/sitio.py:641-645`**: reemplaza el bloque citado en el Problema 6 por el bloque «6».
8. Reconstruye: `py -3 herramientas/construir_todo.py prototipos`.

## Límites

- **No cambies** duraciones, curvas ni cuánto crece cada cosa: solo cuándo se activa.
- **No toques** las reglas de color en `:hover` o `:focus-visible` ni los `outline` de foco.
- **No toques** las animaciones con scroll del inicio (`entrar-arco` y otras). El inicio tiene escenas con scroll decididas el 11/12/2026, y otra sesión puede estar trabajando en ellas.
- Si alguna regla del inicio no se encuentra tal como se cita, **detente y avisa** en lugar de adivinar: es probable que el inicio haya cambiado.
- **No edites** `prototipos/` ni las copias sincronizadas de la plantilla. La única excepción es `prototipos/pago.html`, que se edita a mano (CLAUDE.md).

## Verificación

- **Mecánica**:
  - Construcción sin errores.
  - `grep -c "focus-visible .arco{transform:translateY\|:focus-visible) .foto-img" prototipos/inicio.html prototipos/categoria.html` da 0 en ambos. (La regla de movimiento reducido `…:focus-visible .arco{transform:none}` sigue ahí a propósito; este patrón no la cuenta.)
- **Al ojo con ratón**, a 1440 px:
  - En http://localhost:4173/inicio.html, pasa el cursor por un arco: sube 10 px y crece un poco en 250 ms.
  - En un arco con foto: la foto se acerca.
  - En una guía y en una novedad: el dibujo crece.
  - En `categoria.html`, en una tarjeta: la foto se acerca en 600 ms.
  - En `ficha-producto.html`, en «Agregar al carrito»: sube 1 px, y al presionarlo vuelve a 0.
- **Al ojo con teclado**: recorre los mismos elementos con Tab. Se ve el contorno de foco y nada crece ni se mueve.
- **Tacto**: activa el modo dispositivo de DevTools (por ejemplo iPhone 12; eso hace que `hover` sea `none` y `pointer` sea `coarse`) y recarga.
  - `matchMedia('(hover:hover) and (pointer:fine)').matches` da `false`.
  - Con «Force element state → :hover» sobre un enlace de arco, `getComputedStyle(document.querySelector('.arcos .arco')).transform` da `"none"`.
- **Movimiento reducido** (Rendering → `prefers-reduced-motion: reduce`, con ratón): nada se mueve al pasar el cursor; los colores sí cambian.
- **Listo cuando**: con ratón todo se ve como antes; con el dedo nada queda agrandado tras un toque; con el teclado solo aparece el contorno de foco.
