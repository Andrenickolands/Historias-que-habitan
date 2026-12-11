# Auditoría independiente: miniaturas y contador de la galería de la ficha

Fecha: 08/12/2026 · Auditor: usability-auditor (UX e interacción) · Modo: **en vivo** (Chrome sin ventana, `chrome-devtools`) + lectura de fuentes.

## Alcance y versión auditada

- Cambio auditado: miniaturas `ul#miniaturas` bajo la foto, contador `#cuenta-foto` («1 / N») con región `aria-live` (`#cuenta-leer`), WhatsApp flotante que se oculta mientras las miniaturas se ven (bajo 960 px).
- Páginas: `ficha-producto.html`, `pieza-ave-de-ceramica-cafe.html`, `ficha-lampara.html`, `lampara-3.html` en `http://localhost:4173`.
- Anchos: 320, 375, 768 (táctil, DPR 2), 812 × 375 apaisado, 1440 (ratón, DPR 1), más 320 con ratón para el arrastre.
- **La versión cambió dos veces durante la auditoría.** El informe vale para la compilación de las **08:56** (`herramientas/plantillas/ficha-producto.html` y `prototipos/*.html`, 08:56:46–47):
  - contador en la esquina de abajo a la derecha (`right/bottom: var(--s3)`, `padding: 2px 10px`, hueso al 86 %, sin sombra);
  - miniaturas, contador y flechas **solo bajo 960 px**; desde 960 px todas las fichas, lámparas incluidas, van en columna;
  - corazón `.fav-foto` dentro de `.carrusel-fotos`, después del contador.
  - Descarté todo lo que medí con el contador centrado y con la galería de escritorio de las lámparas (ya no existen).
- Skills cargadas: `design-skills:interaction-design` y `vectorlab-ux-skills:icon-buttons` (las dos cargaron). Contraste con `check_contrast` (MCP antislop). Criterios: WCAG 2.2 (1.4.3, 1.4.11, 2.4.3, 2.4.7, 2.4.11, 2.5.8, 4.1.2), APG «Carousel», Baymard (galería de producto) y `DESIGN.md`.

## Hallazgos (de mayor a menor severidad)

### 1. La miniatura marcada mide 1 px de tinta, no 2 px, y en fotos oscuras no se distingue de las demás · **Alta**

- **Qué pasa:** el borde de la miniatura que se está viendo es la única señal en la fila de «usted está aquí». Se ve como una línea de 1 px. En fotos oscuras (lámparas encendidas, interiores de noche) la miniatura marcada y la no marcada se ven iguales.
- **Evidencia (en vivo, medida):**
  - `ficha-producto.html` a 375 px (DPR 2), miniatura 3 marcada: en el borde izquierdo los píxeles del dispositivo 320–321 son perla `#CDC9C6` y los 322–323 son tinta `#312620`. Eso equivale a **1 px CSS de perla + 1 px CSS de tinta**. Lo mismo se ve arriba (y 1252–1255).
  - Causa (código): `.miniaturas button{overflow:hidden}` (plantilla, línea 73) recorta la mitad exterior de `::after{inset:-1px;border:2px solid}` (líneas 74–75). El recorte se hace en el borde interior del botón, así que se pierde 1 px del borde tinta.
  - `ficha-lampara.html` a 375 px: miniatura 3 marcada contra la miniatura 5 sin marcar (misma foto oscuras). Comparé los mismos píxeles del anillo en las dos: **mediana 1,31:1**, y el **75 %** de las muestras queda por debajo de 3:1 (WCAG 1.4.11 pide 3:1 para el indicador de un estado). Con la vista se confirma: las dos se ven iguales.
  - `ficha-producto.html`, miniatura 4 (mesa con velas, oscura): el 66 % de los píxeles de la foto junto al anillo tiene menos de 3:1 contra la tinta.
  - El borde de *hover* (`cafe-humo`) tiene el mismo recorte y también se ve de 1 px.
- **Corrección propuesta:** dibujar la marca **por dentro** y con un aro claro que la separe de cualquier foto:
  `.miniaturas button[aria-current=true]::after{inset:0;border:2px solid var(--tinta);box-shadow:inset 0 0 0 2px var(--hueso)}` (o `box-shadow: inset 0 0 0 2px var(--tinta), inset 0 0 0 4px var(--hueso)` sobre el botón). Hacer lo mismo con el *hover*. Así quedan 2 px reales de tinta + 2 px hueso, y se leen sobre fotos claras y oscuras. Actualizar `DESIGN.md` («borde tinta de 2 px» → «2 px tinta + 2 px hueso por dentro»).

### 2. El foco del teclado y la miniatura marcada usan el mismo color, distinto del foco del sistema · **Media**

- **Evidencia:** `.miniaturas button:focus-visible` calcula `outline: 2px solid rgb(49,38,32)`, offset 2 px (línea 77). En la misma galería, el foco de `#fotos` calcula `rgb(200,121,44)` (#C8792C), offset 3 px, que es el foco de `DESIGN.md` (§2, «Foco #C8792C, 2 px, separado 3 px»). Captura a 375 px con el foco en la miniatura 1 y la foto 3 a la vista: se ven dos miniaturas con marco oscuro. La enfocada (2 px por fuera) parece **más** marcada que la que de verdad está marcada (1 px, hallazgo 1). Quien navega con teclado puede creer que la foto que se ve es la enfocada.
- **Corrección:** quitar la regla de la línea 77 para que mande el foco global #C8792C con offset 3 px. El #C8792C da 3,23:1 sobre hueso, así que cumple 2.4.11 y 1.4.11. El anillo naranja queda por fuera y la marca de selección, tinta + hueso, por dentro (hallazgo 1): son dos señales distintas. Si se prefiere mantener la tinta, la selección tiene que verse de otra forma.

### 3. El WhatsApp se oculta mucho más tiempo del necesario; a 768 px nunca tapa nada · **Media**

- **Evidencia:**
  - 375 × 812: el botón (y 660–716, x 303–359) solo tapa una miniatura con `scrollY = 0`; con `scrollY = 30` ya no la toca. Aun así queda oculto (`visibility:hidden`) en 0, 30, 100, 200, 400, 600 y 690, y reaparece recién en 700. Es decir, unos **660 px de desplazamiento sin ayuda** sin que haga falta, y justo en la primera pantalla de la ficha.
  - 768 × 1024: el borde derecho de la última miniatura está en x = 408 y el botón empieza en x = 696 (**288 px de separación**). Igual queda oculto mientras las miniaturas se ven.
  - 320 × 568 al cargar: de la fila se ve **1 px** (y 567 de 568) y el botón ya está oculto.
  - Además vuelve a aparecer con un fundido de 200 ms (`--dur`) que dispara el desplazamiento. Eso choca con `DESIGN.md` §9 («Nada se mueve por hacer scroll ni aparece con fundido»).
- **Corrección:** ocultarlo solo cuando de verdad se cruza con la fila. Por ejemplo, con un `IntersectionObserver` cuyo `rootMargin` deje solo la franja del botón (`-(innerHeight - 96 - 56)px 0px -96px 0px`), y solo si `ultimaMiniatura.getBoundingClientRect().right > wa.getBoundingClientRect().left`. Otra opción, más simple: subir el botón sobre la fila, como ya se hace con `con-barra`, en vez de esconderlo. Con «reducir movimiento» o sin él, que no use fundido.

### 4. Cinco paradas de Tab más y nombres repetidos para el lector de pantalla · **Baja**

- **Evidencia:** orden de Tab medido a 768 px (versión 08:56): `#fotos` → «Foto siguiente» → corazón → 5 miniaturas → «Ampliar la foto» → «Guardar en Pinterest». Son **10 paradas** en la galería, 5 de ellas de miniaturas. El orden ya es lógico: el corazón quedó antes de las miniaturas (bien resuelto). Cada miniatura repite el texto alternativo de su foto («Foto 3 de 5: Detalle del acabado de Jarrón de cerámica blanca con asas»), que el lector ya leyó en la lista de fotos. En modo lectura se oyen las 5 descripciones dos veces antes de llegar al nombre de la pieza.
- **Corrección:** usar el patrón APG «Carousel with tabbed slide picker»: `role="tablist"` en la `ul`, `role="tab"` + `aria-selected` en cada miniatura (en vez de `aria-current`), *roving tabindex* (una sola parada de Tab) y flechas, Inicio y Fin para moverse entre miniaturas. Si se mantienen botones, acortar el nombre a «Foto 3 de 5», porque la descripción ya está en el `alt` de la foto.

### 5. En escritorio, la lista de fotos sigue siendo una parada de Tab que pide «use las flechas» y las flechas no hacen nada · **Baja**

- **Evidencia:** `ficha-lampara.html` a 1440 px: `#fotos` tiene `tabindex=0` y `aria-label="Fotos: use las flechas para pasar"`, con las fotos en columna (`flex-direction:column`, `overflow:visible`). Con el foco ahí, ArrowRight no hace nada: `scrollLeft` 0, `scrollY` sigue en 102 y el texto anunciado no cambia. Pasa en todas las fichas desde 960 px.
- **Corrección:** desde 960 px, quitar `tabindex` y el texto de instrucción (con `matchMedia('(min-width:960px)')` en el guion; en Shopify, el mismo cambio en el JS de la sección), o cambiar el nombre a «Fotos de la pieza».

### 6. Celular apaisado: el contador y las miniaturas quedan a más de 800 px bajo el borde de la pantalla · **Baja**

- **Evidencia:** 812 × 375 apaisado: la foto mide 780 × 975 (y 239–1214), el contador está en y 1178 y las miniaturas en y 1222. Al entrar solo se ven 136 px de la foto, y nada del contador ni de las miniaturas. Al girar, la galería sigue en la foto que se estaba viendo y el contador sigue de acuerdo (3 / 5 antes y después): eso está bien.
- **Corrección:** en `@media (max-width:959.98px) and (orientation:landscape)`, limitar la altura de la foto (`height: calc(100svh - 140px)`, con `object-fit: contain` y `aspect-ratio: auto`) para que se vean la foto entera, el contador y las miniaturas.

### 7. En el prototipo, la miniatura de «Detalle del acabado» es igual a la de otra foto · **Baja**

- **Evidencia:** en `ficha-producto.html`, las miniaturas 1 y 3 usan la misma imagen (`pexels-photo-11507900`). La foto grande 3 lleva `class="foto-img foto-detalle"` (recorte por CSS), pero `alta_fidelidad.py · miniaturas()` arma la miniatura solo con `mini-img` y pierde el recorte. En `ficha-lampara.html` pasa lo mismo con las miniaturas 3 y 5 (`pexels-photo-18725629`). Se ven dos miniaturas idénticas, y una no muestra lo que hay en su foto.
- **Corrección:** copiar el recorte de la foto a la miniatura (`class="mini-img foto-detalle"` con su `object-position`/`scale`). En Shopify desaparece si cada detalle es un archivo propio de la pieza.
- **Potencial, sin verificar en pantalla:** la miniatura 1 de las lámparas (dibujo SVG) está fuera de `.luces`, así que no seguiría al interruptor «Luz»: las reglas `.luces[data-luz=on] …` solo alcanzan a `#fotos`.

## Lo que pasó la revisión (sin hallazgo)

- Sin desborde lateral a 320, 375, 768 ni 1440 (el ancho del documento es igual al de la ventana).
- Sin `id` repetidos en las 4 páginas: los SVG clonados llevan el prefijo `miniN-` y todas sus referencias `url(#…)` existen.
- Objetivos táctiles: miniaturas de 64 × 64 px (bajo 640) y 72 × 72 px (desde 640), separadas 8 px. Pasan los 44 px de `DESIGN.md` y WCAG 2.5.8.
- El foco no se recorta en los bordes de la fila. A 768 px, el anillo de 2 px queda entero en x 12–14 CSS (medido en píxeles). A 320 px, al enfocar la miniatura 5 la fila se corre a 64 y el contorno termina en x 308 (menor que 320).
- Al tocar una miniatura, la foto, el contador, `aria-current` y la región *live* quedan de acuerdo, y el foco se queda en la miniatura. A 320 px la fila se corrió sola a 64 para mostrar la miniatura 5 y la página no se movió (`scrollY` igual).
- La región *live* anuncia una sola vez, cuando la foto se detiene. De 1 a 5 con una miniatura: un solo anuncio, «Foto 5 de 5», a los 701 ms. Tres toques rápidos en «Foto anterior»: un solo anuncio, «Foto 2 de 5».
- Teclado sobre la foto (375 px): ArrowRight y ArrowLeft pasan las fotos. Las flechas de los extremos se esconden con `aria-disabled` y pasan el foco a la otra.
- Arrastre con ratón a 320 px: la fila se corrió a 72 y el clic que sigue al arrastre no cambió la foto (sigue en 1 / 5).
- «Reducir movimiento» (camino JS emulado): el salto con una miniatura fue inmediato (un solo evento de desplazamiento) y Motion no se cargó.
- Contraste del contador: tinta sobre la pastilla hueso al 86 %, en el peor caso (foto negra detrás), da **10,23:1**. Pasa 1.4.3.
- Desde 960 px, en todas las fichas: `.miniaturas`, `.cuenta-foto` y `.flechas-fotos` tienen `display:none`, y el WhatsApp se ve.
- Consola: sin errores en las 4 páginas. Solo aparece el aviso de Chrome «Lazy-loaded images should have explicit dimensions (count: 1)»; las `img.mini-img` no tienen `width`/`height` en el HTML, pero el CSS les da 62 × 62 y no hay salto de diseño.

## Lo que no pude comprobar

- **Deslizar con el dedo real:** las herramientas no generan gestos táctiles. Lo probé con desplazamiento programado y con arrastre de ratón.
- **Lectores de pantalla reales** (NVDA, VoiceOver, TalkBack): el árbol de accesibilidad de la herramienta no muestra `aria-current` ni `aria-pressed`. Que se anuncie «actual» no está verificado.
- **La media query CSS de `prefers-reduced-motion`:** la herramienta no la emula. Probé el camino de JavaScript reemplazando `matchMedia`; la regla CSS (`*{transition-duration:0ms!important;scroll-behavior:auto!important}`) solo la leí en el código.
- **Flechas sobre una miniatura enfocada:** el navegador sin ventana se reinició por fuera antes de esta prueba.
- **Safari / iOS y dispositivos reales.**
- **Incidencias del entorno:** otra sesión usó el mismo navegador (apareció una pestaña ajena). Una vez, la galería de la lámpara avanzó sola hasta la foto 5 sin que yo la tocara; descarté esa observación. La captura de un solo elemento movió la galería a una posición intermedia (`scrollLeft` 208); es un efecto de la herramienta y tampoco cuenta como hallazgo.

## Capturas de trabajo (no se guardaron en el proyecto)

En `C:\Users\nicol\AppData\Local\Temp\claude\s\136246752364\scratchpad\`: `375-lampara-actual3-recorte.png` (miniaturas 3 y 5 iguales), `375-actual3.png`, `375-actual4.png`, `375-foco-mini1-actual3.png`, `768-galeria.png`, `768-foco-mini1.png`, `320-galeria.png`. Algunas son de la versión anterior, con el contador centrado; los hallazgos que se apoyan en ellas (anillo de 1 px, foco tinta) no cambiaron con la versión 08:56.

## Resolución (08/12/2026, revisada en el código y medida en Chrome sin ventana)

| # | Decisión | Qué se hizo | Comprobación |
| --- | --- | --- | --- |
| 1 | Aplicado | La marca va por dentro (`inset:0`) con borde tinta de 2 px y aro hueso de 2 px; el *hover* igual con café humo | A 375 px en la lámpara, la miniatura 3 (foto oscura) se distingue de la 5 |
| 2 | Aplicado | La miniatura usa el foco ámbar del sitio (#C8792C, 2 px) a 2 px, por fuera de la marca | Contorno medido: 2 px #C8792C, separación 2 px |
| 3 | Aplicado | El WhatsApp se oculta solo si su caja toca una miniatura visible (margen 8 px), sin fundido | 375 × 812: oculto de 0 a ~30 px de scroll y visible desde 100; 320 × 568: visible al cargar y oculto solo de ~100 a 200 px |
| 4 | Aplicado en parte | Cada miniatura se llama solo «Foto N de T». El patrón de pestañas (una sola parada de Tab) queda con H-UX-03, que espera decisión | Nombres generados: «Foto 1 de 5» … «Foto 5 de 5» |
| 5 | Aplicado | Desde 960 px la lista de fotos no es parada de Tab y se llama «Fotos de la pieza» | A 1440 px: sin `tabindex`; al volver bajo 960 px se restablece |
| 6 | Para decidir | Limitar la altura de la foto con el celular de lado cambia cómo se ve (franja con bordes o recorte) | — |
| 7 | Aplicado | Si la foto grande lleva el recorte `foto-detalle`, su miniatura también | En la ficha del jarrón, la miniatura 3 lleva `scale: 1.9`. En la lámpara, las fotos 3 y 5 son la misma foto de banco también en grande, así que no es un error de las miniaturas |
