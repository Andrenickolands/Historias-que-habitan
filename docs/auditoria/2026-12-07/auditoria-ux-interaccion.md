# Auditoría de usabilidad, interacción y arquitectura de información

Historias que Habitan · Prototipos · Auditoría independiente · Revisión en vivo el 07/12/2026 y entrega el 08/12/2026
Auditor: `ux-agent-skills:usability-auditor` (evaluación heurística experta)
Skills cargadas con la herramienta Skill y aplicadas: `design-skills:interaction-design` (disparador, reglas, respuesta y estados de cada control; costo de navegación), `zizi-skills:information-architecture` (lectura solo de títulos, el siguiente paso de cada sección, vocabulario, páginas huérfanas) y `ui-ux-pro-max:ui-ux-pro-max` (buscador `--domain ux`; las reglas citadas abajo salen de sus resultados).
Copia en el formato de la suite: `.ux/audits/usability-20261208-123131.md`. Capturas: `.ux/audits/assets/`.
No se cambió ningún archivo del proyecto. Solo se escribieron este informe, su copia y las capturas.

## 1. Resumen

- **Lo que funciona (verificado en vivo):**
  - Las flechas de las galerías hacen lo que dice DESIGN.md §5. Avanzan las tarjetas que se ven completas (313 px = 2 arcos a 375 px). En cada extremo se esconden con `visibility:hidden` y `aria-disabled="true"`, y el foco pasa a la otra flecha. Con el teclado muestran un contorno tinta de 2 px y su etiqueta. A 1440 px se ocultan donde la galería cabe entera.
  - Las reseñas avanzan a 28 px/s, tal como está especificado. Se detienen con el cursor, con el foco y cuando salen de la pantalla, y vuelven a avanzar después.
  - El menú lateral se cierra con Escape y devuelve el foco al botón que lo abrió.
  - El inicio tiene 0 enlaces internos rotos (57 destinos comprobados). Las 14 secciones tienen un siguiente paso.
  - Los cuatro atajos del celular ya caben completos.
- **Lo más importante:** a la ficha del «Jarrón de cerámica blanca con asas» se llega desde 6 páginas, pero esa ficha es la plantilla de ejemplo. Su cierre de compra («Piezas que combinan») lleva a `#`, con «[FOTO DEL PRODUCTO]» y «[Precio]» a la vista. Lo mismo pasa, según el código, en `lampara-2.html`.
- **Medios:**
  - una etiqueta de flecha desborda la pantalla y genera desplazamiento lateral por debajo de 960 px;
  - «Ver la pieza» abre una colección;
  - la galería de colecciones obliga a pasar 36 paradas con Tab;
  - «Tienda» abre el «Menú» sin avisar su estado;
  - las lámparas no tienen un lugar fijo en la jerarquía;
  - siguen 15 objetivos de menos de 44 px en el inicio.

| Severidad | Cantidad |
|---|---|
| 4 · Catástrofe | 0 |
| 3 · Alta | 1 |
| 2 · Media | 6 |
| 1 · Baja | 1 |
| **Total** | **8** |

Estados de la evidencia: **VERIFICADO** = observado en el navegador (medición o captura). **SOLO CÓDIGO** = leído en el archivo y no comprobado en pantalla (potencial, sin verificar).

## 2. Hallazgos, de mayor a menor severidad

### H-UX-01 · [Alta · 3] Plantillas de ejemplo usadas como fichas reales: el cierre de compra lleva a `#`

- **Problema:** `ficha-producto.html` es el destino real del «Jarrón de cerámica blanca con asas»: no existe una página `pieza-…` para esa pieza. La enlazan `inicio.html` (4 veces: reseñas, estantería y galería), `tienda.html`, `categoria.html`, `coleccion-regalos.html`, `favoritos.html` y `galeria-colecciones.html`. En la ficha, la sección de Acción («Piezas que combinan») tiene tres tarjetas con `href="#"` que muestran «[FOTO DEL PRODUCTO]», «[Flores artificiales]» y «[Precio]». «Guardar en Pinterest» también va a `#`, y las tres reseñas dicen «RESEÑA REAL PENDIENTE» (ese punto ya está en H-02). `lampara-2.html`, enlazada desde `lamparas.html`, repite el mismo bloque y su H1 en el código es «[Colgante de vidrio en globo]».
- **Regla:** NPCIS, Navegación (callejón sin salida en el paso de cierre). La respaldan Nielsen n.º 4 (Consistencia: las demás fichas sí tienen piezas reales que combinan), `information-architecture` («Funnels are explicit: si no puede decir a dónde manda la página, es un callejón») y ui-ux-pro-max «Dead ends frustrate users» (Medium).
- **Por qué 3:** está en el último tramo de la ficha, donde DESIGN.md §8 pone la acción. Una clienta que llega desde el inicio, una reseña o favoritos encuentra tarjetas que no abren nada y textos de relleno.
- **Evidencia:**
  - VERIFICADO a 375 px: texto visible de `main` con «[FOTO DEL PRODUCTO]» ×3 e «[IMAGEN FIJA DE LA PIEZA]»; 6 enlaces `#` visibles. Captura: `.ux/audits/assets/usability-ficha-375-initial.png`.
  - Código: `ficha-producto.html:1133-1135` y `:910`; `lampara-2.html:966` (H1), `:1178-1180` y `:961` (SOLO CÓDIGO).
  - Los enlaces llevan `data-proto`; no comprobé si al tocarlos aparece un aviso de prototipo.
- **Corrección:**
  1. Generar `pieza-jarron-de-ceramica-blanca-con-asas.html` desde `herramientas/catalogo.py`, como las otras 36 piezas.
  2. Apuntar a esa página los 6 orígenes.
  3. Hacer lo mismo con `lampara-2.html` (piezas que combinan y nombre real).
  4. Dejar `ficha-producto.html` solo como plantilla: sin enlaces entrantes y con `noindex`.
- **Aceptación:** `grep -l 'href="ficha-producto.html' prototipos/*.html` no devuelve nada; ninguna ficha enlazada desde el sitio contiene `href="#" data-proto` en «Piezas que combinan».

### H-UX-02 · [Media · 2] «Ver la pieza» abre una colección entera

- **Problema:** en «Mire cada colección puesta en casa», el botón de cada panel dice «Ver la pieza» y abre `coleccion.html`, `coleccion-primer-hogar.html`, `coleccion-regalos.html` o `coleccion-protagonistas.html`. El panel muestra cuatro piezas, así que «la pieza» no dice cuál, y el destino es un listado.
- **Regla:** Nielsen n.º 2 (Coincidencia con el mundo real: el rótulo debe nombrar el destino). La respalda NPCIS, Contenido. `docs/estructura-inicio.md:38` define para esta sección «Ver la pieza / Ver la colección», es decir, dos acciones distintas.
- **Evidencia:** VERIFICADO en el árbol de accesibilidad a 375 px: `link "Ver la pieza" url=…/coleccion.html` y otros tres iguales. Código: `inicio.html:1162-1165`.
- **Corrección:** cambiar el texto a «Ver la colección» o «Ver las 4 piezas de esta colección». «Ver la pieza» queda para los puntos y la lista, que ya abren cada ficha.

### H-UX-03 · [Media · 2] La galería de colecciones obliga a pasar 36 paradas con el teclado

- **Problema:** con Tab, la galería de colecciones suma 36 paradas. Cada panel tiene 4 enlaces de la lista, «Ver la pieza» y 4 puntos sobre la foto que repiten las mismas 4 piezas. A 375 px, 26 de esas paradas están en paneles que no se ven. «Ver colecciones siguientes» es la última parada, así que no sirve para saltar la galería. Además, el panel «Protagonistas» lista 4 piezas pero tiene 3 puntos («Ramo alto con florero» no tiene punto).
- **Regla:** Nielsen n.º 7 (Flexibilidad y eficiencia) y `interaction-design`, costo físico de navegación («cada tecla que no acerca a la meta es costo»). La respalda Shneiderman n.º 2 (atajos para usuarios frecuentes).
- **Evidencia:** VERIFICADO. Secuencia de foco calculada en vivo a 375 px; no hay `tabindex` positivo, así que el orden es el del DOM. Grupo «Mire cada colección…» = 36 elementos enfocables, 26 marcados fuera de la pista visible. En comparación, «Elija por tipo de pieza» tiene 9.
- **Corrección:**
  1. Sacar los puntos del orden de tabulación (`tabindex="-1"`). Repiten la lista, que es accesible y tiene nombre y precio.
  2. Marcar `inert` los paneles que no son el activo, o al menos sus listas.
  3. Agregar el punto que falta en «Protagonistas».
- **Aceptación:** 12 paradas o menos para cruzar la galería con Tab.

### H-UX-04 · [Media · 2] La etiqueta de «Ver reseñas anteriores» se sale de la pantalla y genera desplazamiento lateral

- **Problema:** por debajo de 960 px las dos flechas de las reseñas van juntas a la derecha, debajo de la fila (decisión del negocio). La etiqueta de la flecha «anterior» se ancla a su borde izquierdo (`left:0`) y termina 36 px fuera de la pantalla. Efectos medidos a 375 px:
  - **con ratón (tableta con ratón, ventana angosta):** el ancho de la página pasa a 396 px contra 360 visibles, y aparece una barra horizontal en toda la página;
  - **con emulación táctil:** `html` tiene `overflow-x:hidden`, pero `innerWidth` sube a 411 frente a 375 (el viewport de diseño se ensancha);
  - **cuando la etiqueta aparece** (foco o cursor), se ve cortada.
- **Regla:** ui-ux-pro-max «Horizontal Scroll: avoid horizontal scrolling» (High). La respalda Nielsen n.º 8 (diseño estético: la página no debe moverse de lado).
- **Evidencia:**
  - VERIFICADO: el único elemento fuera del ancho es `.flecha-tip` «Ver reseñas anteriores», de 260 a 411 px.
  - Captura con la barra horizontal visible: `.ux/audits/assets/usability-inicio-375-flecha-foco.png`.
  - Código: `inicio.html:819-821`.
  - No comprobado en Safari iOS ni en el navegador interno de Instagram o TikTok.
- **Corrección:** dentro de `.sec-testi` y por debajo de 960 px, anclar las dos etiquetas a la derecha (`.flecha-tip{left:auto;right:0}`) o ponerlas debajo del par. Conviene también una regla general que limite cualquier `.flecha-tip` al ancho de la pantalla.
- **Aceptación:** `scrollWidth == clientWidth` de 320 a 959 px, con la etiqueta visible.

### H-UX-05 · [Media · 2] «Tienda» en escritorio abre el «Menú», sin avisar su estado

- **Problema:** en la cabecera de escritorio, «Tienda» es la única palabra que no es un enlace: es un `<button>` que abre el mismo cajón lateral del celular. El cajón se titula «Menú» y contiene todo el sitio. La clienta espera ir a la tienda o ver sus categorías. El botón no tiene `aria-haspopup` ni `aria-expanded`, así que un lector de pantalla no anuncia que abre un panel. Además, «Tienda» convive con «Todos los artículos» (nombre de la página, `tienda.html`) y con «Ver todos los artículos» (rótulo de los botones): tres nombres para un mismo lugar.
- **Regla:** Nielsen n.º 4 (Consistencia: cuatro hermanos son enlaces y uno es un botón con otro comportamiento). La respaldan Nielsen n.º 1 (estado del sistema: abierto o cerrado no se expone) e `information-architecture` («vocabulary check»).
- **Evidencia:**
  - VERIFICADO a 1440 px: el clic abre `dialog#menu` (modal, 380 px de ancho, título «Menú», 8 categorías). Escape lo cierra y devuelve el foco a «Tienda» (eso funciona bien).
  - Atributos del botón: solo `type` y `data-abrir-menu`. Código: `inicio.html:882`.
- **Corrección (la mínima):**
  1. Agregar `aria-haspopup="dialog"` y `aria-expanded`, y una flecha ▾ que indique que abre una lista.
  2. Al abrir desde «Tienda», llevar el foco al grupo «Tienda» del cajón.
  3. Otra opción: que «Tienda» abra un panel solo con las categorías y «Ver todos los artículos».

### H-UX-06 · [Media · 2] Las lámparas no tienen un lugar fijo en la jerarquía

- **Problema:** el inicio dice «Siete categorías, de la porcelana a las lámparas», pero ninguno de los siete arcos es «Lámparas». La séptima tarjeta, «Decoraciones del hogar · Lámparas y objetos para cada rincón», lleva a `decoracion.html`, que tiene 3 piezas y ninguna lámpara, más un bloque «Lámparas · Ver lámparas». En el menú lateral y en el pie, «Lámparas» es una octava categoría al mismo nivel que «Decoraciones del hogar». Quien busca una lámpara desde el inicio da un salto más y ve dos árboles distintos. Además, en «Decoraciones del hogar» aparece «Jarrón con relieve», contra DESIGN.md §10 (todo jarrón va en Jarrones y recipientes; relacionado con H-11).
- **Regla:** `information-architecture` («Navigation mirrors the mental model» y «Keywords carry through»). La respalda NPCIS, Navegación (jerarquía coherente).
- **Evidencia:**
  - VERIFICADO: menú lateral en vivo con «Decoraciones del hogar → decoracion.html» y «Lámparas → lamparas.html» como filas hermanas.
  - `decoracion.html` en vivo: títulos «Lámparas», «Recipiente con tapa verde», «Jarrón con relieve», «Esfera decorativa».
  - Captura de los arcos: `.ux/audits/assets/usability-inicio-375-categorias.png`.
- **Corrección:** decidir una de dos.
  - (a) Lámparas es la octava categoría también en el inicio: un arco más, y el texto pasa a «Ocho categorías…».
  - (b) Lámparas es una subcategoría de Decoraciones del hogar: en el menú va anidada bajo ella, y las migas de cada lámpara dicen «Inicio / Decoraciones del hogar / Lámparas».

  En los dos casos, la descripción de la tarjeta debe decir lo que de verdad hay detrás.

### H-UX-07 · [Media · 2] Siguen objetivos de menos de 44 px (H-16 abierto, medición nueva)

- **Problema:** PRODUCT.md exige un mínimo de 44 px.
  - **Inicio a 375 px:** quedan 15 (eran 24): 6 enlaces de pieza en las reseñas (24 px de alto), 3 chips de precio de la temporada (40 px), la etiqueta «Escultura curva blanca · $179.900» del hero (222 × 40) y 3 enlaces dentro del texto de «Antes de comprar» (22 px).
  - **Ficha a 375 px:** migas «Inicio» (32 × 37) y «Jarrones y recipientes» (37 px de alto), y el campo de cantidad (40 px de ancho).
- **Regla:** PRODUCT.md, Accesibilidad (mínimo 44 px). La respaldan ui-ux-pro-max «Touch Target Size» (High: 44 pt en iOS) y Nielsen n.º 5 (prevención de errores: toques fallidos). WCAG 2.2 AA (24 px) sí se cumple, así que es una regla del producto, no un incumplimiento legal.
- **Evidencia:** VERIFICADO con medición de `getBoundingClientRect` en vivo a 375 px, en las dos páginas.
- **Corrección:**
  - enlaces de pieza en las reseñas y migas: `display:inline-block; min-height:44px; padding-block:10px`;
  - chips: `min-height:44px`;
  - etiqueta del hero: 44 px de alto;
  - campo de cantidad: 44 px de ancho.

  Los enlaces dentro de un párrafo pueden quedarse (excepción en línea de WCAG), pero conviene más interlineado.

### H-UX-08 · [Baja · 1] Al enfocar una flecha, su etiqueta tapa el texto de la tarjeta

- **Problema:** con el teclado, la etiqueta «Ver categorías anteriores» aparece encima de la flecha y cubre el título y la descripción de la tarjeta de al lado («Esculturas pequeñas · Formas para la mesa»). Es una consecuencia de la decisión de poner las flechas sobre la foto, pero se resuelve sin cambiarla.
- **Regla:** ui-ux-pro-max «Focus Not Obscured» (lo enfocado no debe tapar ni quedar tapado). La respalda Nielsen n.º 8 (diseño minimalista).
- **Evidencia:** VERIFICADO. Captura `.ux/audits/assets/usability-inicio-375-flecha-foco.png`: etiqueta de 17 a 184 px de ancho, sobre el texto del arco.
- **Corrección:** mostrar la etiqueta debajo de la flecha, o a su lado, hacia el borde exterior. Con el foco basta el contorno, porque el nombre ya lo da `aria-label`, así que la etiqueta puede quedar solo para el cursor.

## 3. Lo que se revisó de cada punto pedido

| Punto | Resultado |
|---|---|
| Estados de las flechas | **Normal:** círculo de 44 × 44 visible (VERIFICADO). **Cursor:** sobre las reseñas detiene el avance (VERIFICADO); la etiqueta al pasar el cursor por la flecha no la capturé. **Foco:** contorno tinta de 2 px, separado 2 px, más un anillo hueso y la etiqueta (VERIFICADO; ver H-UX-08). **Extremos:** se esconde la del lado agotado y el foco pasa a la otra (VERIFICADO en categorías, a 375 px, con 3 clics reales). **Arrastre:** no probado en vivo. |
| Recorrido con teclado | «Saltar al contenido» es lo primero (VERIFICADO). No hay `tabindex` positivo. Hay 141 elementos enfocables en el inicio. El tramo pesado es la galería de colecciones (H-UX-03). El menú cierra con Escape y devuelve el foco. `scroll-padding-top` está en 88 px en la ficha. |
| Lo que se mueve solo | Reseñas: 28 px/s; se detienen con cursor, foco y fuera de pantalla (VERIFICADO); con toque (4 s) y «reducir movimiento» (SOLO CÓDIGO, `inicio.html:1629` y `:1720-1733`). Ver Tensiones. Hero: se arma con el desplazamiento; textos y botones se ven desde el primer pantallazo (capturas de 375 y 1440). |
| Objetivos de 44 px | H-UX-07. |
| Jerarquía y orden del inicio | La lectura solo de títulos se entiende, en este orden: hero → por tipo → ¿qué lo trae? → lo nuevo → reseñas → temporada → colecciones → nosotros → selección → calidad → historias → antes de comprar → por mayor → cierre. Coincide con `docs/estructura-inicio.md` v6. El largo sigue igual: 13.043 px a 375 px (H-18). |
| Rótulos y vocabulario | H-UX-02, H-UX-05 y H-UX-06. «Lo quiero todo» ahora tiene `aria-label` «Lo quiero todo: ver todo lo nuevo», pero el texto visible no cambió (H-19 sigue abierto en lo visible). |
| CTA de cada sección | Las 14 secciones tienen un siguiente paso. Los 3 chips de precio y «Encontrar un regalo» van a la misma URL sin filtro (H-04 sigue abierto, VERIFICADO). |
| Callejones y enlaces vacíos | Inicio: 0 rotos de 57 destinos. Los únicos `#` son de WhatsApp (H-25, falta el dato del negocio). Fichas de ejemplo: H-UX-01. En `carrito.html`, `buscar.html` y `categoria.html` solo están en `#` los enlaces de WhatsApp (SOLO CÓDIGO). |

**Pendientes de la auditoría del 07/12 que siguen abiertos (verificados hoy; no se cuentan como hallazgos nuevos):**

- **H-02:** «Respuesta de la tienda:» vacía en una reseña del inicio, y «RESEÑA REAL PENDIENTE» en la ficha.
- **H-03:** «Fuera de temporada se cambia por la siguiente fecha o se oculta.» sigue en el árbol de accesibilidad; no comprobé si se ve.
- **H-04:** los chips de precio siguen sin filtro.
- **H-08:** franja vacía de unos 48 px bajo los atajos y ninguna pieza con precio en el primer pantallazo a 375 px (`usability-inicio-375-initial.png`). Los cuatro atajos ya se ven completos: esa parte quedó resuelta.
- **H-16:** objetivos de menos de 44 px, ahora en H-UX-07.
- **H-19:** el texto visible sigue siendo «Lo quiero todo».
- **H-21:** el enlace de la escultura del hero no aparece en el árbol de accesibilidad: solo se expone la imagen.
- **H-25:** los enlaces de WhatsApp siguen en `#`.

## 4. Tensiones con decisiones del negocio

No son errores. Son puntos donde una skill o una norma choca con algo que el negocio ya decidió.

1. **Reseñas que pasan solas, sin botón de pausa (DESIGN.md §9).**
   - **Comprobado:** 28 px/s, con todas las paradas previstas.
   - **La tensión:** cada tarjeta mide 311 px y las reseñas tienen entre 160 y 227 caracteres. A 28 px/s una tarjeta se corre su ancho completo en unos 11 s, más o menos lo que tarda en leer una reseña una persona de 45 años o más. Si no la toca, el texto se le va mientras lee. Con un lector de pantalla en modo lectura no hay foco, así que la fila sigue moviéndose.
   - **Normas:** WCAG 2.2.2 (nivel A) pide un mecanismo para pausar. ui-ux-pro-max no tiene una regla de «carrusel» en su base (0 resultados); la más cercana, «Auto-Play», pide pausa, detener fuera de pantalla y respetar «reducir movimiento». Las dos últimas se cumplen; la pausa no.
   - **Ojo:** la salida que ya registró DESIGN.md (un disco de 32 px) choca con el mínimo de 44 px de PRODUCT.md. Si se agrega, que sea de 44 px.
2. **Flechas translúcidas sobre la foto, ocultas en los extremos, con arrastre y sin barra (DESIGN.md §5).** Funcionan como se especificó. La única fricción es la etiqueta al enfocar (H-UX-08), que se arregla sin cambiar la decisión. En las reseñas, el par bajo la fila (por debajo de 960 px) provoca el desborde de H-UX-04, que también se arregla sin cambiarla.
3. **«Elija por tipo de pieza» con piezas sin fondo, en dibujo hasta que lleguen los recortes.** Se ven bien a 375 px (`usability-inicio-375-categorias.png`) y no muestran precio, así que no chocan con H-14. No sé si el dibujo se reconoce como la pieza real (por ejemplo, el ave de «Porcelanas y figuras»): no hay prueba con usuarias. Conviene una prueba de 5 segundos cuando estén los recortes.
4. **Hero 3D que se arma con el desplazamiento (DESIGN.md §9).**
   - **Se cumple lo exigido:** el titular y los dos botones se ven desde el primer pantallazo a 375 y 1440 px (`usability-inicio-1440-initial.png` y `usability-inicio-1440-mid-flow.png`).
   - **El costo:** a 1440 px el hero ocupa 2.256 px, y la primera categoría empieza en 2.329 px (unas 2,6 pantallas). A 375 px empieza en 1.292 px. La etiqueta de la pieza estrella con precio solo aparece cuando la escultura está armada.
   - **Para `interaction-design`,** ese recorrido es costo de desplazamiento sin avance hacia la meta. No se recomienda quitarlo. Si las mediciones reales muestran abandono antes de las categorías, se puede acortar el tramo fijo en escritorio.

## 5. Cobertura y límites

- **Modo:** híbrido.
  - En vivo: inicio a 375 y 1440 px; ficha a 375 px (primer pantallazo y escaneo de estructura); `decoracion.html` a 375 px; menú a 1440 px.
  - Solo código: `lampara-2.html`, `carrito.html`, `buscar.html` y `categoria.html` (enlaces y títulos). Sus flujos (agregar al carrito, búsqueda sin resultados, filtros) **no se inspeccionaron en vivo**: el navegador sin ventana, que comparten otros agentes, se reinició 5 veces, y la coordinación pidió entregar.
- **Sin probar:**
  - recorrido completo con Tab (el orden se calculó del DOM y se verificó con teclas solo en el tramo de categorías);
  - arrastre con ratón;
  - toque real;
  - lector de pantalla;
  - Safari iOS y el navegador interno de Instagram y TikTok;
  - las reseñas a 1440 px (solo se confirmó que su par de flechas se muestra);
  - las galerías de fotos y «Piezas que combinan» de la ficha en uso.
- **Sin identificar:** en la captura de la ficha se ve un círculo tenue a la izquierda de la foto 1, aunque «Foto anterior» mide `visibility:hidden; opacity:0`. No averigüé qué es.
- **Nota para las herramientas de captura (no es un hallazgo de cara a la clienta):** con `?captura`, desde la segunda página de la visita el modal de bienvenida se abre igual con `showModal()`. La regla `html.captura … #bienvenida{display:none!important}` (`inicio.html:797`) solo lo esconde, así que la página queda inerte: ni clics ni teclado. Para hacer pruebas con `?captura` conviene no abrirlo, o cerrarlo con `close()`.

### Capturas

- `.ux/audits/assets/usability-inicio-375-initial.png`: primer pantallazo del celular.
- `.ux/audits/assets/usability-inicio-375-categorias.png`: arcos por tipo con la flecha «siguiente».
- `.ux/audits/assets/usability-inicio-375-flecha-foco.png`: extremo derecho, foco de teclado y barra horizontal de la página.
- `.ux/audits/assets/usability-inicio-1440-initial.png`: hero de escritorio al cargar.
- `.ux/audits/assets/usability-inicio-1440-mid-flow.png`: hero armado, con la etiqueta de la pieza.
- `.ux/audits/assets/usability-ficha-375-initial.png`: ficha de ejemplo, primer pantallazo.
