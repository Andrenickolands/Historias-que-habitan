# Auditoría multidisciplinaria · Inicio y ficha de producto

Fecha: 07/12/2026 · Protocolo V3.0 · Alcance: `prototipos/inicio.html` (inicio aprobado; en la fecha de la auditoría se llamaba `inicio-estructura.html`) y `prototipos/pieza-jarron-con-relieve.html` (ficha; la plantilla se repite en 37 fichas).
Evidencia: `docs/auditoria/2026-12-07/` (capturas «antes» y reportes de Lighthouse). Ningún archivo se cambió durante la auditoría.

## 1. Resumen ejecutivo

- **Lo sólido:** la ficha sigue bien el orden AIDCA; el carrito, la barra fija y la confirmación al agregar funcionan (probados en vivo); la voz en «usted» y las palabras prohibidas se cumplen; no hay patrones oscuros; el sistema Hecho · Diseño · Historia y los arcos del logo le dan carácter propio.
- **Lo que bloquea la publicación (P0):** la vista para el cliente muestra datos que no son ciertos: reseñas de ejemplo con una calificación de 5,0 sobre 40 reseñas, y la frase «Las fotos son de la pieza real» sobre fotos de banco.
- **Lo más importante a corregir (P1):**
  - faltan las medidas y otros datos que deciden la compra;
  - el primer vistazo en el celular no muestra ninguna pieza;
  - los botones de presupuesto no filtran;
  - el camino del mayorista está escondido;
  - hay movimiento automático que DESIGN.md prohíbe;
  - el tema de Shopify todavía no tiene la base de SEO técnico.
- **Puntaje:** 55,5 de 90 puntos evaluables (62 %). Rendimiento: NO EVALUABLE. La meta propuesta es 95.

## 2. Skills y herramientas utilizadas

| Perspectiva | Ejecutó | Skills cargadas (reales) | Estado |
|---|---|---|---|
| UX | agente `ux-agent-skills:usability-auditor` | su procedimiento propio | EXECUTED · probó el carrito en vivo |
| Conversión y marca | agente `general-purpose` | `marketing-skills:cro`, `marketing-skills:marketing-psychology`, `brand-audit:brand-audit` | EXECUTED |
| Accesibilidad | agente `ecc:a11y-architect` | — (revisión de código y cálculo de contrastes) | EXECUTED · sin lector de pantalla |
| SEO, AEO, GEO | agente `general-purpose` | `claude-seo:seo-ecommerce`, `claude-seo-ai:seo-geo-answerblocks`, `claude-seo:seo-schema` | EXECUTED · sin prueba de resultados enriquecidos |
| Dirección de arte y UI | agente `general-purpose` | `impeccable:impeccable` (crítica y `detect`: 26 avisos, 14 notas), `antislop:antislop-ui` | EXECUTED · contexto único (DEGRADED) |
| Rendimiento, medidas en vivo, Shopify | sesión principal | navegador integrado; Lighthouse vía MCP `chrome-devtools` | EXECUTED |
| Validación cruzada | sesión principal | navegador integrado y `grep` | VALIDATED: H-01, H-02, H-03, H-04 y la contradicción C1 |

**Lighthouse (celular, laboratorio, servidor local).** Accesibilidad 100 en las dos páginas. Buenas prácticas 73: cookies de Pexels y falta el favicon. SEO 63 (ficha) y 54 (inicio): sobre todo por el `noindex`, que es correcto en un prototipo; al inicio además le falta la meta description. Un 100 automático **no** quiere decir que la página sea accesible: ver §3.

## 3. Hallazgos consolidados

Se juntaron 75 hallazgos de los cinco informes y quedaron 30 sin duplicados. Entre paréntesis van los ID de origen. Estados: VER = verificado, OBS = observado, INF = inferido, HIP = hipótesis.

### P0 · Bloquean la publicación

| ID | Página | Problema | Evidencia | Estado | Corrección | Aceptación |
|---|---|---|---|---|---|---|
| H-01 | Ficha | La ficha dice «Lo que ve es lo que le llega. Las fotos son de la pieza real» y las fotos son de banco. La foto 1 muestra tres jarrones lisos, las fotos de ambiente no muestran el jarrón y la 5 sale vacía. No hay marca de «referencia», que PRODUCT.md exige (CRO-02, CRO-05, ARTE-01, UX-02) | `innerText` de la vista para el cliente, comprobado; `images.pexels.com/photos/14608172` | VER | La frase solo aparece si la pieza tiene fotos propias (metacampo). Mientras tanto, etiqueta visible «Foto de referencia» y quitar las fotos de ambiente que no muestran la pieza | Cada foto muestra la pieza o lleva «Foto de referencia»; la frase solo con fotos propias |
| H-02 | Ficha e inicio | La ficha muestra reseñas de ejemplo: «★ 5,0 (40 reseñas)» con tres «RESEÑA REAL PENDIENTE» y «[Nombre]». Una de ellas es de 4 estrellas, así que el 5,0 es imposible. El inicio muestra testimonios inventados con nombre y ciudad, y dos «Respuesta de la tienda:» vacías (CRO-01, CRO-06, UX-06, UI-08, SEO-05) | `innerText`, comprobado | VER | Sin reseñas reales: ocultar estrellas, conteo y bloque, y mostrar «Aún sin reseñas». En Shopify, la sección se muestra solo con datos de la app de reseñas | Sin `?notas` no aparecen «PENDIENTE», corchetes ni etiquetas vacías; el promedio sale de reseñas reales |

### P1 · Alto

| ID | Página | Problema | Evidencia | Estado | Corrección | Aceptación |
|---|---|---|---|---|---|---|
| H-03 | Inicio | Una instrucción interna está a la vista: «Fuera de temporada se cambia por la siguiente fecha o se oculta.» (CRO-04, UI-08) | `innerText`, comprobado | VER | Marcar el párrafo como nota (`?notas`) | No aparece sin `?notas` |
| H-04 | Inicio | «Hasta $100.000», «De $100.000 a $250.000» y «Más de $250.000» llevan todos a `coleccion-regalos.html` sin filtro; miden 40 px de alto (UX-04) | 3 `href` iguales, comprobado | VER | Cada uno lleva a la colección filtrada por precio (filtro de Shopify en la URL), con el filtro visible y que se pueda quitar; 44 px | Al elegir un rango solo se ven piezas dentro de él |
| H-05 | Ficha | Faltan las medidas y la ficha técnica: «Mediano · medidas por confirmar»; Medidas, Peso, Acabado, Cuidados, En la caja y Garantía, por confirmar. La calidad responde solo «Material: Porcelana» (CRO-03, CRO-10, UX-01, SEO-06, GEO-01) | Vista en vivo (UX) y HTML | VER | Regla de publicación: no hay pieza sin alto, ancho y peso. Mostrar los cm en el selector de tamaño | Ninguna ficha publicada dice «Por confirmar» en esos datos; el selector muestra los cm |
| H-06 | Ficha | El inicio promete «Hecho · Diseño · Historia», pero la ficha solo muestra Historia; los otros dos están pendientes y ocultos (MARCA-01) | HTML `#historia` | VER | Los tres metacampos son obligatorios para publicar. Si falta uno, una línea honesta: «Estamos documentando esta pieza» | La ficha muestra los tres niveles o avisa cuál falta |
| H-07 | Inicio | Hay movimiento automático: las reseñas desfilan solas (`desfile 80s linear infinite`) y el hero se anima al hacer scroll. DESIGN.md §1 y §9 dicen «nada que se mueva solo» y «nada se mueve por hacer scroll» (UI-01, UX-08, A11Y-09) | CSS; con reducir movimiento sí se detiene (ver C1) | VER | Reseñas quietas, con flechas y deslizamiento. Para el hero, ver la decisión D1 | Al cargar no se mueve nada sin acción de la clienta |
| H-08 | Inicio celular | En los primeros 844 px no hay ninguna pieza ni precio. Hay una franja vacía de ~45 px y el cuarto atajo se corta («Ver to…»). Va contra el principio 1 de PRODUCT.md (UI-02, UX-07, UX-15) | Vista en vivo a 390×844 | VER | Que se vea una franja de foto con una pieza y su precio en la primera pantalla; los cuatro atajos completos (grilla 2×2 o textos más cortos) | A 390×844 se ve una pieza con precio y los 4 atajos completos |
| H-09 | Inicio y ficha | El mayorista está escondido: la cotización aparece a 11.477 de 13.571 px y la ficha no tiene «Por mayor» (UX-05) | Posición en el DOM | VER | Enlace «Por mayor» en la ficha, que abra la cotización con la pieza ya puesta; subir el bloque B2B o ponerlo en el menú | Desde la ficha se pide la cotización en 2 toques o menos |
| H-10 | Tema Shopify | Falta la base de SEO técnico: el JSON-LD Product sin `image`, `url`, `sku` ni `shippingDetails`; sin canonical ni Open Graph; el inicio sin meta description, Organization ni WebSite (SEO-01, SEO-02, SEO-03) | HTML, comprobado; Lighthouse: falta la meta del inicio | VER | Especificarlo en el tema (`theme.liquid`, plantilla de producto) con los datos del admin | La prueba de resultados enriquecidos sale sin errores en 3 piezas reales; la vista previa en WhatsApp muestra foto y precio |
| H-11 | Catálogo | Hay dos jarrones casi iguales: «Jarrón con relieve» y «Jarrón de porcelana con relieve», los dos a $219.900 y en categorías distintas. Las migas dicen «Decoraciones del hogar» para un jarrón (UX-03, CRO-11, SEO-07) | `tienda.html`, JSON-LD | OBS | Unificarlos o diferenciarlos por nombre; una colección principal por pieza | Cada jarrón cuelga de Jarrones y recipientes y no hay dos fichas con el mismo nombre de fondo |
| H-12 | Fichas | El contenido está duplicado: el texto principal es 92 % igual entre fichas y las tres razones son genéricas («Un detalle fácil de regalar») (SEO-04, MARCA-02, ARTE-03) | Comparación con difflib entre 2 fichas | VER | Descripción y razones propias por pieza, a partir de sus hechos | Similitud entre fichas por debajo de 70 %; las razones no se repiten literalmente |
| H-13 | Cabecera | Entre 960 y 1.199 px, «Ingresar» queda sin nombre accesible (A11Y-01) | `.util .u-txt{display:none}` sin `aria-label` | OBS | Ocultar con la clase visualmente oculta o agregar `aria-label` | A 1.000 px el lector anuncia «Ingresar, enlace» |
| H-14 | Inicio | Se mezclan tres lenguajes de imagen: ilustración, fotos de banco y manchas abstractas. El hero vende «$179.900» con un dibujo (ARTE-02) | Captura de escritorio | OBS | Un solo tipo de imagen; ninguna pieza con precio se muestra con un dibujo | Ningún precio va junto a un dibujo |

### P2 · Medio

| ID | Página | Problema (origen) | Estado | Corrección |
|---|---|---|---|---|
| H-15 | Ambas | Texto de lectura menor a 15 px: 89 elementos en el inicio y 16 en la ficha (descripciones de los arcos a 12-13 px, estados «Quedan pocas» a 12 px, migas a 14 px, consentimiento a 13 px) (A11Y-06) | VER (medido en vivo) | Subir a 15 px; 13 px solo en etiquetas |
| H-16 | Ambas | Objetivos táctiles menores a 44 px: 24 en el inicio (enlaces de testimonios de 24 px, chips de 40, enlaces del pie de 22) y 9 en la ficha (atajos de 42, migas de 37) (A11Y-07) | VER (medido) | `min-height:44px`; ver C4 |
| H-17 | Inicio | Cuatro estilos de botón (incluye un relleno tinta que no está en DESIGN §5); radios de 4, 6, 8, 9, 12 y 16 px además de los permitidos; la temporada usa `#5E262D` (borgoña) como fondo de sección (UI-03, UI-04, UI-05) | VER (`grep`) | Ajustar a DESIGN §4-5 o documentar el tercer botón |
| H-18 | Inicio | El inicio es largo (14 secciones, unas 16 pantallas en el celular). Las garantías se repiten en 3 bloques, los regalos en 3 y «Ver todos los artículos» varias veces. «¿Qué lo trae hoy?» queda en la sección 6. Los títulos cambian de alineación sin regla (CRO-08, UX-10, UI-06) | OBS | Subir «¿Qué lo trae hoy?», un solo bloque de garantías y una regla de alineación (ver D3) |
| H-19 | Inicio | El botón «Lo quiero todo» parece que agrega todo al carrito, pero lleva a un listado (CRO-09, UX-09) | VER | «Ver todo lo nuevo» |
| H-20 | Inicio | El error del boletín no tiene color: `--error` solo se define dentro de `.bv` (A11Y-04) | OBS | Mover las variables a `:root` en `sitio.py` |
| H-21 | Inicio | El foco puede quedar tapado por la cabecera, las cookies o WhatsApp (no hay `scroll-padding`); el enlace de la pieza está dentro de `role="img"`; las preguntas de «Antes de comprar» no tienen marcador de abrir y cerrar (A11Y-03, A11Y-05, A11Y-08, UI-09) | OBS/INF | `scroll-padding` como en la ficha; sacar el enlace del `role="img"`; agregar el chevron |
| H-22 | Inicio | El modal se abre solo y mueve el foco; pide 3 campos obligatorios (A11Y-10, CRO-12) | OBS | Ver D4 |
| H-23 | Ficha escritorio | Desde la Descripción, la mitad derecha queda vacía unos 3.000 px; el pie tiene otro ancho que en el inicio (UI-07) | OBS | Volver a la grilla completa después de la galería; un solo contenedor para el pie |
| H-24 | Ficha | La fecha de entrega no dice para qué ciudad (UX-12) | INF | «A Bogotá: …» con «Cambiar ciudad», o un rango general honesto |
| H-25 | Ambas | Los enlaces de WhatsApp van a `href="#"` porque falta el número (UX-11, A11Y-15) | VER · BLOCKED por dato del negocio | `wa.me` con el nombre de la pieza cuando haya número |

### P3 · Bajo

H-26 selectores de color y tamaño con una sola opción (UX-13) · H-27 el origen se repite en Preguntas frecuentes (UX-14; ver C5) · H-28 falta el favicon (Lighthouse: 404) · H-29 la calificación tiene un nombre accesible distinto de su texto visible (Lighthouse) · H-30 `h2` dentro de `summary`, botones «Agregar al carrito» repetidos sin nombre único, estrellas vacías con contraste de 1,4:1, Pinterest en la zona de atención, abuso de antetítulos en mayúsculas (A11Y-12, A11Y-13, A11Y-14, CRO-11, UI-05).

### Herramientas

- **T-01 · `capturas.mjs`.** La captura del inicio en celular sale repetida desde la mitad: el hero aparece dos veces, aunque en el DOM hay un solo `h1`. Antes de la comparación visual de «después» hay que corregir el script y repetir la línea base. Lo vieron, por separado, los auditores de UX y de diseño.

## 4. Contradicciones y cómo se resolvieron (§150)

| # | Contradicción | Resolución |
|---|---|---|
| C1 | Accesibilidad: el carrusel se detiene con «reducir movimiento». Diseño: no se detiene | **Se comprobó:** hay una regla `prefers-reduced-motion: reduce` con `animation:none`. Tenía razón accesibilidad. Aun así, se mueve solo para todas las demás personas, y eso incumple DESIGN §1 (H-07) |
| C2 | SEO: «Google retiró FAQPage el 7 de mayo de 2026» | No verificado por mí: HIP. No cambia nada hoy, porque no se usa FAQPage |
| C5 | GEO pide que la respuesta de origen repita el dato. DESIGN §8 dice «cada dato en un solo lugar» | Manda DESIGN.md (decisión aprobada, por encima de una skill). La pregunta enlaza a la ficha técnica en vez de repetirlo |

## 5. Decisiones que le tocan al negocio

- **D1 · Hero 3D animado con el scroll.** El inicio aprobado (`docs/estructura-inicio.md`: «movimiento fuerte, se arma por capas y gira») choca con DESIGN §9 («nada se mueve por hacer scroll»). Hay que elegir una de las dos reglas.
- **D2 · Íconos sin palabra en el celular.** DESIGN §6 dice «Menú, logo y tres íconos»; PRODUCT.md pide «botones con palabras». Recomendación: palabra de 13 px debajo de cada ícono, como ya tiene «Menú».
- **D3 · Orden del inicio.** Subir «¿Qué lo trae hoy?» y juntar las garantías. Es un ajuste al inicio aprobado.
- **D4 · Modal de bienvenida (variante D aprobada).** Propuesta: que no se abra al intentar salir de la página, y pedir solo correo y celular.
- **C4 · Atajos de 42 px (DESIGN §6) frente al mínimo de 44 px (PRODUCT.md).** Recomendación: 44 px y actualizar DESIGN.md.
- **H-11 · Los dos jarrones con relieve.** ¿Son la misma pieza?

### Decisiones tomadas (07/12/2026)

- **D1:** se mantiene el hero que se arma al bajar la página, como excepción única escrita en DESIGN.md §9. Las reseñas iban quietas. **Revertido por el negocio el mismo 07/12/2026:** las reseñas vuelven a pasar solas, sin botón de pausa, ahora despacio (28 px/s) y deteniéndose con el cursor, el foco, al tocar, fuera de la vista y con «reducir movimiento». H-07 queda abierto en ese punto como riesgo aceptado (WCAG 2.2.2 pide un control de pausa); la salida discreta es un disco de 32 px en la esquina de la fila.
- **Flechas sobre la galería (ajuste del negocio, 07/12/2026):** pasan de cuadradas debajo de la galería a círculos translúcidos (.44) con desenfoque, a media altura de la foto; en los extremos se esconden; barra oculta y arrastre con el ratón. Auditoría con skills registrada en `docs/auditoria/2026-12-07/`.
- **Flechas en toda galería horizontal (pedido del negocio, 07/12/2026):** componente común en `sitio.py` puesto en categorías, «¿Qué lo trae hoy?», reseñas, galería de colecciones y «Piezas que combinan». Verificado en el navegador interno a 320, 375, 768 y 1440 px: avanzan, se atenúan en los extremos, se esconden donde la galería cabe, etiqueta al pasar el cursor y con el foco del teclado, sin desborde lateral, sin ids repetidos y sin errores en la consola. De paso se corrigió que «Piezas que combinan» arrancara corrida 16 px (le faltaba `scroll-padding`).
- **D4:** el modal se suaviza: no se abre al intentar salir, y solo el correo y el celular son obligatorios (DESIGN.md §9).
- **H-11:** se nombra primero el tipo de objeto y después el material. Todo jarrón va en Jarrones y recipientes (DESIGN.md §10). Falta confirmar si los dos jarrones con relieve son la misma pieza.
- **D2, D3 y C4:** el negocio vio la propuesta y la aprobó («Sí, aplicarlos»). **Aplicados el 07/12/2026** en los generadores (`sitio.py`, `inicio_secciones.py`) y en el inicio aprobado (hoy `prototipos/inicio.html`); la propuesta temporal se borró.
  - Celular y tableta: Ingresar, Favoritos y Carrito con su palabra de 13 px bajo el ícono (48 × 52 px, 4 px entre ellos). Para que las palabras no se toquen, el logo pierde su margen hasta 419 px y baja a 23 px de alto hasta 374 px; bajo 360 px quedan solo los íconos.
  - Atajos en 2 × 2, de 44 px, todos a la vista sin deslizar.
  - «¿Qué lo trae hoy?» pasa a la 3, junto a las categorías: en celular sube de 4.479 a 1.962 px. Página de 13.465 a 12.998 px.
  - Un solo bloque de garantías: sale «Lo que se pregunta antes de comprar» de la 8 («¿Será como en la foto?» pasa a las preguntas de la 12) y el cierre pierde sus tres frases. Nosotros queda solo, a todo el ancho (foto y texto lado a lado en escritorio, como era antes de compartir franja).
  - Verificado (VERIFIED) en el navegador interno: 320, 360, 375, 1000 y 1440 px en el inicio, y 375 px en `pieza-jarron-con-relieve.html`. Sin desborde lateral, sin botones encimados, sin ids repetidos y sin errores en la consola. Sin lector de pantalla (NOT_TESTED).
  - Documentos al día: DESIGN.md §6, `docs/estructura-inicio.md` (versión 6), copy deck y su plantilla, `docs/shopify-modelo-de-contenido.md` §5 y `docs/handoff-desarrollo.md`.
  - Efecto a vigilar: los atajos en 2 × 2 suman unos 54 px arriba del hero en celular (H-08: ninguna pieza en la primera pantalla). Si pesa, se acortan los textos de los atajos para volver a una fila.

## 6. Puntaje (§148)

| Criterio | Puntos | Base | Cobertura |
|---|---|---|---|
| Identidad de marca | 6 / 10 | Auditor de marca | 2 páginas, celular y escritorio |
| Dirección artística | 6 / 10 | Auditor de arte | Inicio en celular hasta la mitad (T-01) |
| Diseño UI | 6,5 / 10 | Auditor de UI más `grep` | Sin estados de pasar el cursor ni de foco en vivo |
| Experiencia UX | 9 / 15 | Auditor de UX | Sin pago, cuestionario ni navegador interno de Instagram |
| Conversión y marketing | 6,5 / 10 | Auditor de conversión | Sin analítica; los impactos son esperados, no medidos |
| Descubrimiento orgánico | 4 / 10 | Auditor de SEO | 3 de 38 páginas; sin `robots`, `sitemap` ni `llms.txt` (no existen) |
| Accesibilidad | 6,5 / 10 | Auditor de accesibilidad, Lighthouse y medición en vivo | Sin lector de pantalla, zoom al 400 % ni personas mayores |
| Rendimiento | **NO EVALUABLE** | Solo laboratorio local: CLS 0; LCP de la ficha 3,06 s con la foto de Pexels y la pestaña en segundo plano; inicio de 301 KB de HTML y 2.934 nodos | Sin datos de campo ni red móvil lenta; la tienda real será Shopify |
| Administrabilidad Shopify | 7 / 10 | Revisión de `docs/shopify-modelo-de-contenido.md` (INF) | Falta en el modelo: SKU, código de barras, peso, texto alternativo, colección principal, regla de reseñas y campos de SEO por pieza |
| Calidad funcional | 3,5 / 5 | Carrito probado; consola sin errores salvo el favicon | H-04 roto; T-01 |
| **Total** | **55,5 / 90 evaluables (62 %)** | | 1 criterio sin evaluar (10 puntos) |

Un puntaje más alto no anularía los P0: H-01 y H-02 bloquean la publicación sin importar el número.

## 7. Backlog priorizado

**Ronda 1. Se puede hacer ya en los prototipos, sin esperar al negocio:**

- H-01: frase condicionada y etiqueta «Foto de referencia».
- H-02: ocultar calificación y reseñas de ejemplo en la vista para el cliente.
- H-03: nota de temporada.
- H-19: «Ver todo lo nuevo».
- H-20: variables de error.
- H-13: nombre accesible de «Ingresar».
- H-21: `scroll-padding`, enlace del hero y chevron.
- H-07: reseñas quietas.
- H-04: filtro de precio en la colección de regalos.
- H-09: «Por mayor» en la ficha.
- H-08: primera pantalla del celular.
- H-15 y H-16: tamaños.
- H-17: botones, radios y color.
- T-01: script de capturas.

**Ronda 2. Necesita una decisión:** D1 a D4, C4 y H-11.

**Ronda 3. Necesita contenido del negocio:** H-05, H-06, H-12, H-14 (fotos reales), H-25 (WhatsApp), reseñas reales.

**Ronda 4. Especificación del tema de Shopify:** H-10 y los campos que faltan en el modelo de contenido.

Después de cada ronda: capturas de «después», comparación con `docs/auditoria/2026-12-07/antes/`, y validación por un auditor independiente.

## 8. Auditoría del 08/12/2026: flechas translúcidas, reseñas que pasan solas y arcos sin fondo

Auditor independiente de UX e interacción (`ux-agent-skills:usability-auditor`): informe en `docs/auditoria/2026-12-07/auditoria-ux-interaccion.md`, capturas en `.ux/audits/assets/`. Revisión visual con skills: `docs/auditoria/2026-12-07/auditoria-visual-skills.md` y `capturas/`. Cada hallazgo se comprobó en el código y en el navegador integrado antes de tocarlo.

| Id | Hallazgo | Estado |
|---|---|---|
| H-UX-01 | «Piezas que combinan» de la ficha del jarrón de asas (`ficha-producto.html`) y de las 6 lámparas mostraba «[FOTO DEL PRODUCTO]», «[Precio]» y enlaces `#` | **Corregido** en `fichas.py`: un solo bloque (`relacionadas()`) llena las tres piezas y las dos del carrito en todas las fichas, el jarrón y las lámparas; además, las tres sugeridas ya no repiten el mismo objeto entre sí. También quedó oculto para la clienta el aviso «[IMAGEN FIJA DE LA PIEZA]» del visor 3D. Verificado: 0 marcadores en las 44 fichas |
| H-UX-02 | El botón de cada colección decía «Ver la pieza» y abría la colección | **Corregido** en `galeria_colecciones.py`: la variable del botón de la colección se reutilizaba dentro del ciclo de los puntos. Hoy dice «Ver La mesa que recibe», «Ver Primer hogar», «Ver regalos», «Ver las protagonistas» |
| H-UX-03 | Galería de colecciones: 36 paradas con Tab en celular; a «Protagonistas» le faltaba un punto | **Punto corregido**: la última pieza de tres escenas quedaba fuera del recorte de celular; se movió dentro (4 de 4 puntos a 320 y 375 px). **Paradas con Tab: pendiente**, es diseño (cada pieza tiene punto y fila en la lista) |
| H-UX-04 | La etiqueta de «Ver reseñas anteriores» se salía 36 px de la pantalla bajo 960 px | **Corregido** (lo causó el cambio de flechas): las dos etiquetas crecen hacia la izquierda. Medido a 320 y 375 px: dentro de la pantalla y sin desplazamiento lateral |
| H-UX-05 | «Tienda» abre el cajón «Menú» y no avisa | **Corregido**: `aria-haspopup="dialog"` y `aria-controls="menu"` en «Tienda» y «Menú» (el menú es un `dialog` modal, así que no lleva `aria-expanded`) |
| H-UX-06 | Las lámparas no tienen un lugar fijo (el inicio dice siete categorías «hasta las lámparas», el menú las pone como octava) | **Cerrado** por el negocio el 08/12/2026: las categorías son variantes; no se cambia |
| H-UX-07 | 15 controles de menos de 44 px en el inicio (eran 24), más migas y cantidad en la ficha | Pendiente (ronda de C4) |
| H-UX-08 | Al enfocar una flecha, su etiqueta tapa el texto del arco vecino | Aceptado: dura solo mientras la flecha tiene el foco; la etiqueta la pide la skill `icon-buttons` |
| Visual | En la ficha aparecían discos oscuros sueltos sobre la foto y fuera de las filas de garantías | **Corregido** (lo causó el cambio de flechas): las filas de garantías usan íconos `<svg class="icono flecha">` y tomaban el estilo del botón circular. El estilo ahora es solo para `button.flecha` |
| Visual | En «¿Qué lo trae hoy?» (celular), la flecha caía sobre el título del arco vecino | **Corregido**: en celular la flecha va en la parte alta del arco, sobre la foto (25 px por encima del texto) |
| Visual | Títulos de los arcos cortados por la curva | Solo con la fuente de reemplazo (Georgia), cuando Cormorant no carga; con la fuente real caben. Riesgo bajo, sin cambio |
| Herramientas | Con `?captura`, desde la segunda página el modal de bienvenida se abría oculto y dejaba la página inerte | **Corregido**: con `?captura` el modal no se abre |
| V-01 (alta) | Flechas al .44: 2,76:1 chevrón contra círculo sobre foto clara en la ficha; 2,6:1 en las reseñas de escritorio sobre papel | **Reseñas corregido**: .72 en todos los anchos (5,79:1). **Resto: riesgo aceptado** (decidido por el negocio el 08/12/2026: las flechas sobre foto se quedan en .44, más transparentes, como pidió). Queda por debajo de 3:1 sobre fotos muy claras (2,49:1 sobre blanco puro); lo compensan el halo oscuro del chevrón, el fondo que se oscurece a .68 al pasar el cursor y que deslizar y arrastrar siguen funcionando. Si se quiere cumplir WCAG 1.4.11 al pie de la letra: .52 (3,10:1) o .56 (≈3,5:1), un solo valor en `sitio.py` |
| V-02 | En colecciones, la flecha «siguiente» tapaba un punto de la tarjeta vecina a 375 y 768 px | **Corregido**: `data-centro-en=".3"` sube las flechas al tercio alto de la escena. Medido: 0 puntos tapados a 375 y 768 px |
| V-03 | Los arcos entran con fundido al bajar y la foto de «Calidad que se ve de cerca» se mueve en paralaje; DESIGN.md §9 solo exceptúa el hero 3D | **Decisión del negocio**: quitarlos o sumarlos como excepción. Venían del inicio aprobado; no se tocan sin su visto bueno |
| V-04 | Antetítulos en mayúsculas de 11-12 px en champaña («Temporada de Navidad», «Inspiración»); DESIGN.md §2 reserva la champaña para comprar y §10 evita etiquetas sobre títulos | **Decisión del negocio** (son del inicio aprobado) |
| V-05 | La descripción de los arcos de tipo de pieza mide 12 px en escritorio y 13 px en celular; DESIGN.md pide 15 px | Pendiente: a 15 px el texto baja sobre la pieza en arcos de 150 px; hay que elegir entre arco más alto, texto más corto o quitar la línea |
| V-06 | La curva del arco corta los títulos | Solo con la fuente de reemplazo; con Cormorant caben (medido). Sin cambio |
| V-07 | En celular las reseñas volvían a avanzar 4 s después de soltar el dedo | **Corregido**: al tocarlas quedan quietas hasta que salen de la pantalla; siguen pasando solas y sin botón. Medido en Chrome sin ventana: 28 px/s antes, 0 durante 5 s tras tocar, vuelve a 28 px/s al regresar |
| V-08 (baja) | Las piezas se ven pequeñas dentro de los arcos | Pendiente; se resuelve mejor con los recortes reales (PNG sin fondo) |
| V-09 (baja) | Tres radios en tarjetas (2, 4 y 8 px) | Pendiente; DESIGN.md pide 2 px |
| V-10 (baja) | La caja «Respuesta de la tienda» quedaba vacía | **Corregido** y era más que con `?captura`: la clienta veía el rótulo solo. Sin respuesta real, la caja no se muestra (con `?notas` sí) |

**Choques con decisiones del negocio (registrados, no son errores):** reseñas sin botón de pausa (WCAG 2.2.2; si se agrega, que mida 44 px); flechas al 44 % (2,49:1 sobre blanco puro; 52 % da 3,10:1; se mantiene el 44 % por decisión del 08/12/2026); hero 3D (a 1440 px la primera categoría empieza a 2.329 px).
