# Auditoría visual con skills · prototipos de Historias que Habitan

Auditor independiente. Pasada corta y enfocada, cerrada el 08/12/2026 a las 08:10: el inicio a 375 y 1440 px y la ficha (`ficha-producto.html`) a 375 px. Se miraron las flechas circulares translúcidas, los arcos de «Elija por tipo de pieza», las reseñas y la galería de colecciones. Solo se escribió este informe y sus capturas: no se editó ningún archivo del proyecto.

## Cómo se hizo y qué limita el resultado

- **Navegador:** Chrome sin ventana, propio de esta auditoría, por el protocolo de DevTools (`--headless=new`). No se usó el panel de navegador de la app. Las medidas se tomaron en el DOM (posiciones, estilos calculados, movimiento de `scrollLeft`). Los contrastes se midieron sobre los píxeles de las capturas y se repitieron con la herramienta de contraste de antislop.
- **Sin internet en esta máquina.** No respondieron fonts.googleapis.com, images.pexels.com ni cdn.jsdelivr.net. Eso tiene tres efectos:
  - Las capturas muestran letra **de reemplazo** (Georgia y la sans del sistema), no Cormorant Garamond ni Jost.
  - Las fotos de banco **no cargaron**. Para juzgar las flechas, cada foto se cambió por una **imagen de prueba clara** (degradado de #FFFFFF a #ECE7E1 con una silueta de pieza). La prueba con foto oscura falló por un error de mi guion y **no queda medida**.
  - Motion (presión de botones) tampoco cargó.
- **El proyecto cambió durante la auditoría.** Entre las 08:03 y las 08:07 cambiaron `sitio.py`, `inicio_secciones.py`, `galeria_colecciones.py` y `plantillas/ficha-producto.html`. Las capturas 01, 03, 04, 06, 07 y 08 son de las 07:58-07:59. Las capturas 02 y 05 se repitieron a las 08:09 con los archivos nuevos. Cada hallazgo de abajo se volvió a comprobar en el código vigente. Los dos que ya se corrigieron van aparte.
- **Skills cargadas:**
  - impeccable (se corrió `context`; luego `detect` sobre la URL a 1440×900 y a 375×812).
  - taste-skill (design-taste-frontend).
  - antislop-ui, con su herramienta de contraste.
  - frontend-design.
  - ui-ux-pro-max (su buscador, dominio `ux`).
  - ui-styling.
  - interaction-design.

## Puntaje (impeccable · audit)

| Dimensión | Nota | Lo principal |
|---|---|---|
| Accesibilidad | 2/4 | Las flechas a .44 quedan por debajo de 3:1 sobre foto clara y sobre papel liso |
| Rendimiento | sin medir | Lighthouse no se corrió. Los informes viejos de `lighthouse-*` son de las 01:55, anteriores a los cambios |
| Tokens y tema | 3/4 | Hay tres radios en tarjetas (2, 4 y 8 px). Se usa champaña como color de texto |
| Adaptación a anchos | 3/4 | No hay desborde horizontal a 375, 768 ni 1440. Una flecha tapa un punto de pieza en las colecciones |
| Integridad del sistema | 3/4 | Hay animaciones por scroll fuera del héroe y antetítulos que DESIGN.md prohíbe |

## Hallazgos abiertos (10), por severidad

### 1 · ALTA · Las flechas translúcidas no llegan a 3:1 sobre foto clara ni sobre papel liso
- **Qué pasa:** con fondo `rgba(49,38,32,.44)` el círculo queda gris medio. El chevrón hueso casi no se despega de él, y el círculo casi no se despega de la foto.
- **Dónde:** `herramientas/sitio.py:65` (`button.flecha`, fondo .44); reseñas desde 960 px en `herramientas/inicio_secciones.py:840-841` (el .72 solo rige por debajo de 960 px).
- **Evidencia (píxeles de las capturas):**

  | Lugar | Chevrón / círculo | Círculo / fondo |
  |---|---|---|
  | Ficha a 375, sobre foto clara (captura 05) | **2,76:1** | **2,51:1** |
  | Reseñas a 1440, sobre papel (captura 07), flecha izquierda | **2,66:1** | **2,59:1** |
  | Reseñas a 1440, sobre papel (captura 07), flecha derecha | **2,60:1** | **2,54:1** |
  | Galería de colecciones, sobre ilustración beige (captura 04) | 4,00:1 | 3,55:1 (pasa) |

  La herramienta de contraste de antislop confirma 2,76:1 para #FBFAF9 sobre #9E9791.
- **Regla que respalda:**
  - WCAG 1.4.11, contraste de elementos que no son texto (3:1).
  - ui-ux-pro-max, Accesibilidad (CRÍTICO).
  - interaction-design (todo estado visible a 3:1).
  - impeccable audit (accesibilidad).
- **Corrección:** se conservan el círculo, el desenfoque, el halo y la posición.
  - Subir el fondo a `rgba(49,38,32,.56)`. Calculado sobre blanco puro: chevrón 3,5:1 y círculo 3,6:1. El umbral de 3:1 está en .52, así que .56 deja margen.
  - En las reseñas de escritorio, usar el mismo .72 que en celular. Basta con sacar el `background` de la línea 841 fuera del `@media (max-width:959.98px)`: el motivo (papel liso) es el mismo en todos los anchos.
- **¿Choca con una decisión?** Sí, con la 2 («un poco más transparentes»). La propuesta sigue siendo translúcida, pero menos que .44.

### 2 · MEDIA · En colecciones, la flecha «siguiente» tapa un punto de pieza de la tarjeta vecina
- **Qué pasa:** dos controles redondos de 44 px quedan uno encima del otro. Un toque abre lo que la persona no quería, y a la vista se confunden las dos clases de círculo.
- **Dónde:** `herramientas/galeria_colecciones.py:240` y `:330` (`data-centro=".escena-col"`) y `:181` (`.punto`, 44 px).
- **Evidencia:**
  - A 375 y a 768 px, la flecha se cruza con el botón «Ver Jarrón de vidrio ámbar, $129.900» (medido con los archivos vigentes a las 08:09).
  - Se ve en la captura 04.
- **Regla que respalda:**
  - ui-ux-pro-max (separación entre objetivos táctiles de 8 px o más; foco no tapado).
  - interaction-design (un mismo disparador no puede significar dos cosas).
- **Corrección:** centrar la flecha en una franja sin puntos, por ejemplo con `--fl-centro` fijo en el 20-25 % alto de la escena (como ya se hizo con «¿Qué lo trae hoy?»). Otra opción: que el JS descarte la altura de cualquier `.punto` que quede bajo la flecha.
- **¿Choca con una decisión?** No: la flecha sigue sobre la foto.

### 3 · MEDIA · Animaciones por scroll fuera del héroe 3D
- **Qué pasa:** hay dos animaciones atadas al desplazamiento fuera del héroe:
  - Los arcos entran con fundido, subida de 48 px y giro (`entrar-arco`, `animation-timeline:view()`). Afecta a «Elija por tipo de pieza» y a «¿Qué lo trae hoy?» desde 960 px.
  - La foto de «Calidad que se ve de cerca» se mueve en paralaje.

  Mientras no entran en rango, los arcos están en opacidad 0. La primera captura de página completa a 1440 px mostró ese bloque **vacío**.
- **Dónde:** `herramientas/inicio_secciones.py:272-276` y `:744-748`.
- **Regla que respalda:**
  - DESIGN.md §9 («Nada se mueve por hacer scroll ni aparece con fundido… Ninguna otra sección se anima con el scroll»).
  - taste-skill §6 («Never: a reveal, fade-in or parallax»).
  - antislop-ui (Template Animations Stacked).
  - frontend-design (las entradas por sección son lo genérico).
- **Corrección:** borrar los dos bloques `@supports (animation-timeline:view())`. El hover de los arcos (sube 10 px y se acerca) se queda.
- **¿Choca con una decisión?** No. La excepción aprobada es solo el héroe 3D.

### 4 · MEDIA · Antetítulos sobre los títulos, en champaña y de 11-12 px
- **Qué pasa:** hay rótulos en mayúsculas con letra espaciada encima de los títulos:
  - «Temporada de Navidad» y «Tienda en línea»: 12 px, color #F4D9A0.
  - «INSPIRACIÓN» y «BÚSQUEDA» en los arcos de «¿Qué lo trae hoy?»: 11 px.
  - `.g-tipo`: 11 px.
- **Dónde:** `herramientas/inicio_secciones.py:293` (`.arco-k`), `:411` (`.g-tipo`), `:869` y `:889` (`.ante` en champaña).
- **Evidencia:**
  - El detector de impeccable da `kicker-above-heading` 2 veces, a 1440 y a 375.
  - Medido en el DOM: 12 px, uppercase, letter-spacing 1,68 px, rgb(244,217,160).
  - Se ve en la captura 02.
- **Regla que respalda:**
  - DESIGN.md §10 («sin etiquetas sobre los títulos»).
  - DESIGN.md §2 (la champaña es **solo** para botones de compra, nunca para textos).
  - DESIGN.md §3 (mínimo 13 px).
  - frontend-design (labels en mayúsculas sobre el contenido).
  - antislop-ui (Eyebrow).
- **Corrección:** quitar los antetítulos. Si una palabra importa, va dentro del título o de la bajada. Donde haga falta un tono claro sobre oscuro, usar avena u hueso, no champaña.
- **¿Choca con una decisión?** No.

### 5 · MEDIA · La descripción de los arcos de tipo de pieza mide 12-13 px
- **Qué pasa:** «Figuras y piezas para la repisa» y las demás líneas de los arcos miden 12 px en escritorio y 13 px en celular. El contraste está bien (#5E4C42 sobre #E8DCC6 = 5,98:1). Lo que falla es el tamaño para un público de 45 años o más.
- **Dónde:** `herramientas/inicio_secciones.py:369` (`.arcos-cat .arco-d{font-size:.75rem}`); también `.testi-resp` a 14 px (`:831`).
- **Regla que respalda:**
  - DESIGN.md §3 y §10 (texto de 15 px o más salvo etiquetas; café humo nunca por debajo de 14 px).
  - PRODUCT.md, Accesibilidad.
  - ui-ux-pro-max (cuerpo de 16 px como base).
- **Corrección:** 15 px. Si no cabe en el arco de escritorio, dejar una sola línea corta o quitar la descripción, porque el enlace «Ver porcelanas» ya dice qué hay.
- **¿Choca con una decisión?** No.

### 6 · MEDIA (por confirmar con la letra real) · La curva del arco corta los títulos
- **Qué pasa:** «Porcelanas y figuras» se lee «orcelanas y». «Decoraciones del hogar» se lee «ecoracione». Los títulos van en la parte más angosta del arco.
- **Dónde:** `herramientas/inicio_secciones.py:362` y `:365-366` (`.arcos-cat .arco` con padding-top y `.arco-t` de 18 px).
- **Evidencia:** capturas 01 (375) y 06 (1440), con letra de reemplazo. Cormorant es más angosta y puede que quepa. Aun así, con `display=swap` la letra de reemplazo es la primera que ve la clienta, y es la que queda si la fuente no carga (navegador interno de Instagram con mala señal).
- **Regla que respalda:**
  - taste-skill («nothing cut»).
  - impeccable (texto que cambia de tamaño).
- **Corrección:** bajar el título 16-24 px (más `padding-top` en `.arcos-cat .arco`) y ponerle `padding-inline` de 12 % del ancho del arco. Otra opción: limitar `.arco-t` a `max-width:80%` y equilibrar las líneas.
- **¿Choca con una decisión?** No.

### 7 · MEDIA · Las reseñas siguen solas 4 s después de soltar el dedo
- **Qué pasa:** en celular, la fila se detiene al tocarla y arranca otra vez a los 4 s. Una clienta que tocó para leer una reseña larga ve cómo se le va la tarjeta mientras lee.
- **Dónde:** `herramientas/sitio.py:195-196` (`setTimeout(..., 4000)`).
- **Evidencia:** lo demás se midió sin `?captura`.
  - Avanza 28 px/s (42 px en 1,5 s).
  - Se detiene con el cursor (0 px) y con el foco (0 px), y sigue al quitar el foco.
  - Con «reducir movimiento» no se mueve (0 px).
  - Hay 6 tarjetas y 6 copias inertes.
  - Ver la captura 03.
- **Regla que respalda:**
  - WCAG 2.2.2 (pausar lo que se mueve más de 5 s).
  - ui-ux-pro-max (Auto-Play: «provide pause»).
  - taste-skill (lo que se mueve más de 5 s lleva pausa).
  - interaction-design (un modo que se activa solo y se desactiva sin aviso).
- **Corrección, sin botón:** que un toque la deje quieta hasta que la fila salga de pantalla (el motivo `fuera` ya existe) en lugar de 4 s. Es el «disco de 32 px» que DESIGN.md §9 deja anotado, pero sin disco.
- **¿Choca con una decisión?** Sí, con la 1 («sin botón de pausa»). La propuesta la respeta.

### 8 · BAJA · Las piezas se ven pequeñas dentro de los arcos de tipo de pieza
- **Qué pasa:** el dibujo de la pieza ocupa cerca de un tercio del alto del arco y deja mucho avena vacío encima. A 1440 px, la figura mide unos 90 px dentro de un arco de 300 px.
- **Dónde:** `herramientas/inicio_secciones.py:368` (`.arcos-cat .arco-img{height:58%}`); el dibujo no llena esa caja.
- **Evidencia:**
  - Capturas 01 y 06.
  - El detector de impeccable da 14 avisos `shape-assembled-illustration` (dibujos hechos con figuras simples).
- **Regla que respalda:** taste-skill («the product big»).
- **Corrección:** cuando lleguen los recortes PNG, que la pieza ocupe 60-70 % del alto del arco, apoyada en la base. Mientras tanto, escalar el dibujo dentro de `.arco-img`.
- **Se verificó que se cumple la decisión 3:** los 7 arcos tienen 1 SVG, 0 `<img>` y 0 fotos de ambiente.

### 9 · BAJA · Tres radios distintos en tarjetas
- **Qué pasa:** las tarjetas usan 2, 4 y 8 px de radio.
- **Dónde:** `galeria_colecciones.py:163` (`.escena-col` 8 px); `inicio_secciones.py:405` (`.guias a` 8 px), `:735` (`.mat-t` 8 px), `:536` y `:548` (4 px).
- **Evidencia:** valor calculado de 8 px en la tarjeta de colección (captura 04).
- **Regla que respalda:**
  - DESIGN.md §4 (2 px en tarjetas).
  - antislop-ui (radio como sistema).
  - ui-styling (tokens consistentes).
- **Corrección:** 2 px en todas, o declarar un segundo radio en DESIGN.md si el negocio lo quiere para las escenas.
- **¿Choca con una decisión?** No.

### 10 · BAJA · «Respuesta de la tienda:» se ve como una caja vacía
- **Qué pasa:** con `?captura` se oculta el `[RESPUESTA REAL PENDIENTE]` y queda solo el rótulo dentro de una caja blanca.
- **Dónde:** `herramientas/inicio_secciones.py:793`.
- **Evidencia:** captura 07, tercera reseña.
- **Regla que respalda:**
  - interaction-design (estados vacíos que no dicen nada).
  - antislop-ui (Placeholder states).
- **Corrección:** mostrar la caja solo cuando haya respuesta real. En Shopify, solo si el metacampo tiene texto.
- **¿Choca con una decisión?** No.

## Corregido durante la auditoría (comprobado en el código vigente a las 08:09)

- **La flecha de «¿Qué lo trae hoy?» tapaba el título del arco vecino a 375 y 768 px.**
  - Antes: se cruzaba 1.240 px² con «Ya sé qué pieza quiero».
  - Arreglo: `inicio_secciones.py:311-312`, `--fl-centro:106px`.
  - Ahora: la flecha termina 24 px antes del rótulo del arco vecino (captura 02, repetida).
- **En la ficha, las flechitas de las filas de garantías (`svg.icono.flecha`) heredaban el estilo de las flechas de galería.**
  - Antes: tenían círculo translúcido y `position:absolute`, y se apilaban sobre la primera foto (x 16, y 384). Las filas quedaban sin flecha (captura 08, de las 07:58).
  - Arreglo: `button.flecha` en `sitio.py:65` y `ficha-producto.html:756`.
  - Ahora: `position:static`, dentro de su fila, sin fondo (captura 05, repetida, sin el disco suelto).

## Lo que funciona y conviene conservar

- **Flechas:**
  - 44 px, con `aria-label` y `aria-controls`.
  - En los extremos se esconden con `aria-disabled` y el foco pasa a la otra.
  - Al pasar el cursor o enfocar aparece una etiqueta con su nombre.
  - Al enfocar, contorno tinta de 2 px.
- **Reseñas:** cumplen todo lo que pide la decisión 1. Avanzan a 28 px/s, se detienen con cursor, foco y «reducir movimiento», y las copias son inertes. En celular, las flechas a .72 debajo de la fila se leen bien (calculado: unos 5,9:1 sobre hueso; captura 03).
- **Sin desborde horizontal** a 375, 768 ni 1440 px.
- **Arcos de tipo de pieza:** la pieza va sola, sin fondo (decisión 3 cumplida).

## Tensiones con decisiones del negocio

1. **Reseñas sin botón de pausa (decisión 1):** chocan con WCAG 2.2.2, con ui-ux-pro-max y con taste-skill. El riesgo concreto es el de los 4 s del hallazgo 7. La corrección propuesta mantiene «sin botón».
2. **Flechas translúcidas sobre la foto (decisión 2):** a .44 bajan de 3:1 sobre fotos claras y sobre papel (hallazgo 1). Además:
   - DESIGN.md §10 dice «sin vidrio esmerilado», y las flechas llevan `backdrop-filter: blur(14px)`. Hoy queda como excepción no escrita; conviene anotarla en §10.
   - taste-skill pide «no carousels». Aquí no se aplica porque la decisión es del negocio.
3. **Piezas sin fondo en los arcos (decisión 3):** se cumple. Mientras sean dibujos, el detector de impeccable y antislop los leen como clip-art (hallazgo 8). Se resuelve con los recortes PNG.
4. **Héroe 3D (decisión 4):** no se revisó en esta pasada. El detector marca `oversized-h1`: el título de 72 px y 41 caracteres ocupa el 33 % del alto a 1440 px. Es parte del inicio aprobado, así que solo se anota.

## Skills que no aplican o no se pudieron usar del todo

- **ui-styling:** está pensada para shadcn/ui, Tailwind y React. Este proyecto es HTML y CSS generado con Python, con destino Liquid. Solo se usaron sus principios de tokens consistentes.
- **taste-skill:** sus guiones (`consistency.mjs`, `check.mjs`, `perf.mjs`) suponen páginas armadas con su kit y reglas como «una sección por pantalla» y «sin carruseles», que chocan con el inicio aprobado. No se corrieron. Se usaron sus criterios de «Never» y de movimiento.
- **impeccable:** `detect` corrió sin internet, sin las letras ni las fotos. El aviso `monotonous-spacing` («~4px used 69%») no se verificó y puede ser un falso positivo de los huecos de 4 px entre controles.
- **ui-ux-pro-max:** la búsqueda «carousel autoplay pause» no dio resultados. Al reintentar con «autoplaying motion pause stop hide» devolvió la regla Auto-Play, que es la que se cita.

## No comprobado

- Las flechas sobre **fotos oscuras**: la prueba falló y no hay medida.
- La letra real (Cormorant y Jost) en ninguna captura.
- Las fotos reales.
- Lighthouse y rendimiento.
- El héroe 3D.
- `lampara-2.html`, `categoria.html` y `galeria-colecciones.html` en detalle. Solo se hizo un inventario: no hay desborde y las flechas aparecen donde la galería se desliza.
- La pasada por el resto de `prototipos/*.html`.

## Capturas (`docs/auditoria/2026-12-07/capturas/`)

| Archivo | Qué muestra |
|---|---|
| `01-inicio-375-arcos-tipo-de-pieza.png` | Dibujos sin fondo; título cortado por la curva |
| `02-inicio-375-que-lo-trae-hoy.png` | Estado ya corregido: la flecha queda por encima del texto; antetítulo «INSPIRACIÓN» |
| `03-inicio-375-resenas.png` | Flechas debajo de la fila, a .72 |
| `04-inicio-375-colecciones-flecha-foto-clara.png` | La flecha cae sobre un punto de la tarjeta vecina; radio de 8 px |
| `05-ficha-375-flecha-sobre-foto-clara.png` | Flecha a 2,76:1 sobre foto clara (repetida a las 08:09) |
| `06-inicio-1440-arcos-tipo-de-pieza.png` | Arcos en escritorio, títulos cortados, descripción de 12 px |
| `07-inicio-1440-resenas.png` | Flechas a .44 sobre papel (2,6:1); caja de respuesta vacía |
| `08-ficha-375-fotos-y-garantias.png` | De las 07:58, antes de la corrección: filas de garantías sin flecha |
