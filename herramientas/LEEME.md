# Generadores de los prototipos

El sistema visual (colores y sus roles, letra, espacios, botones, menú, tarjetas, ficha y movimiento) está en `DESIGN.md`, en la raíz del proyecto.

Estos scripts generan las páginas de `prototipos/` que comparten cabecera, menú, pie, aviso de cookies y estilos.
Se editan a mano: `herramientas/plantillas/ficha-producto.html` (plantilla de las fichas), `pago.html`, `quiz-orientacion.html` y `cargas.html`.

| Archivo | Qué genera |
|---|---|
| `construir_paginas.py` | Inicio, Jarrones y recipientes, Lámparas; incrusta `base.css` y `base.js`; enlaza las páginas entre sí |
| `paginas_extra.py` | Colecciones, Historias, Nosotros, Por mayor, seguimiento, pieza rota, ayuda, búsqueda, carrito y legales |
| `paginas_legales.py` | Términos y condiciones, Tratamiento de datos, Política de cookies y Cambios, garantía y retracto, escritos desde las Políticas HqH del negocio en `docs/legal/politicas/*.md` (v0.8 del 15/12/2026; antes la v0.5). Para cambiar un texto legal se edita el .md y se reconstruye. `AJUSTES` lista los únicos cambios sobre el texto del negocio, con su motivo. Lo incluye `paginas_extra.py` con `exec()`. (Antes, borradores propios con constantes `RAZON`, `NIT`…; reemplazado el 15/12/2026) |
| `paginas_cat.py` | Porcelanas, Flores, Mesa y sus tres subcategorías, Centros de mesa, Esculturas, Decoraciones, Primer hogar y Regalos |
| `arte.py` | Las ilustraciones de ejemplo de las piezas |
| `paginas_mas.py` | Piezas protagonistas, tres guías, Mi cuenta y la página de error |
| `fichas.py` | Una ficha por cada pieza (`pieza-*.html`) y por cada lámpara (`ficha-lampara.html`, `lampara-*.html`), a partir de `plantillas/ficha-producto.html` |
| `construir_ficha_lampara.py` | La plantilla de lámpara; la llama `fichas.py` |
| `servidor.py` | Servidor local de `prototipos/` (puerto 4173): como `http.server`, pero pide al navegador revisar siempre si hay versión nueva, para no ver una copia vieja tras reconstruir |
| `fotos.py` | Las fotos de cada pieza y escena: la foto del negocio si existe, si no una de banco (Pexels) marcada como referencia |
| `alta_fidelidad.py` | Pone las fotos en las páginas ya construidas, el logo y la capa de alta fidelidad en `pago.html` y `quiz-orientacion.html`. En cada ficha rehace las miniaturas de la galería y el contador «1 / N» a partir de la lista `#fotos` (`miniaturas()`), después de poner las fotos |
| `construir_todo.py` | Corre todo en orden: páginas y fichas, galería de colecciones, inicio y fotos |
| `construir_tema.py` | El tema de Shopify en `tema/` (salida, no se edita): convierte los prototipos ya construidos y copia las piezas escritas a mano de `herramientas/tema/` |
| `capturas.mjs` | Capturas de página completa de las cinco pantallas, en escritorio y celular (para el lienzo de Claude Design) |

Para regenerar todo, desde la carpeta del proyecto:

```bash
python herramientas/construir_todo.py prototipos
```

La plantilla de todas las fichas es `herramientas/plantillas/ficha-producto.html`. `prototipos/ficha-producto.html` es la página publicada (con fotos): no se edita, porque se reescribe en cada construcción.
Cada tarjeta con precio crea su ficha automáticamente; el nombre del archivo sale del nombre de la pieza.

## Alta fidelidad: fotos, logo y vista para el cliente

- **Fotos.** `fotos.py` asigna una foto a cada pieza (por su clave, por ejemplo `jarron-con-relieve`) y a cada escena (`cat-mesa`, `temporada`, `cierre`…). Para usar una foto propia, guárdela como `prototipos/fotos/piezas/<clave>.jpg` o `prototipos/fotos/escenas/<clave>.jpg` y reconstruya: reemplaza a la de banco en todas las páginas, también en el carrito y el pago. Los prompts para generarlas en Codex están en `docs/prompts-fotos.md`.
- **Recortes sin fondo.** Los arcos de «Elija por tipo de pieza» llevan la pieza recortada, nunca una foto con fondo. Con `prototipos/fotos/recortes/cat-<categoría>.png` (con transparencia) el arco la muestra; sin él, se queda el dibujo. Las claves: `cat-porcelanas`, `cat-jarrones`, `cat-flores`, `cat-mesa`, `cat-centros`, `cat-esculturas`, `cat-decoracion`.
  Las estanterías (vista de repisas de la tienda y de las categorías, y «Piezas de la selección» del inicio) también llevan la pieza sin fondo: `prototipos/fotos/recortes/<clave-de-la-pieza>.png`, o su dibujo mientras no exista. La vista de cuadrícula usa la foto.
- **Logo.** Sale del sistema de diseño de Claude Design, en `prototipos/marca/`. La cabecera usa el logotipo sin la H (`logotipo-tinta.svg`) para que se lea a 28-34 px de alto; el pie usa el logo completo. [POR CONFIRMAR con Paula y el diseñador] el uso del logotipo solo en la cabecera.
- **Vista para el cliente.** Por defecto se ocultan las notas de estructura, los [POR CONFIRMAR] y los corchetes de los nombres de ejemplo. Agregar `?notas` a la dirección las muestra (y `?notas=0` las vuelve a ocultar). El pie ya no lleva la nota del prototipo.
- **Capturas.** Con el servidor local encendido: `node herramientas/capturas.mjs http://localhost:4173 <carpeta>`. `?captura` quita los avisos flotantes y `carrito.html?ejemplo` muestra un carrito de ejemplo. De la ficha también sale `ficha-celular-pantalla.jpg`: la primera pantalla del teléfono, con la barra fija de compra (en las capturas de página completa esa barra no se muestra).
- **Lienzo de Claude Design:** https://claude.ai/artifact/L4E1nJy7bjWBgJyjnVLFS7 (privado hasta que se comparta desde su menú Compartir).

## Copy deck del inicio

`copy_deck_home.py` arma `docs/copy-deck-home.md` con los textos de la tabla y `copy_deck_home_plantilla.md`, y revisa límites de palabras, palabras prohibidas, CTA genéricos y trato de usted (la tienda tutea desde el 28/12/2026):

    python herramientas/copy_deck_home.py docs/copy-deck-home.md herramientas/copy_deck_home_plantilla.md

## Galería de colecciones

`galeria_colecciones.py` arma `prototipos/galeria-colecciones.html`: una escena por colección con un punto sobre cada pieza. Las piezas, posiciones y escalas están en `COLECCIONES`; los dibujos salen de `arte.py`. Con los mismos datos pone el índice de `prototipos/colecciones.html` (foto de cada colección, sus piezas y el botón) entre los marcadores `indice-colecciones` que deja `paginas_extra.py` (desde el 14/12/2026): por eso esa página se ve completa solo después de este paso.

    python herramientas/galeria_colecciones.py prototipos

## Secciones 1, 4 y 6 del wireframe del inicio

`inicio_secciones.py` escribe en `prototipos/inicio.html` el hero que se arma por capas, los arcos de «¿Qué lo trae hoy?» y las tarjetas de categorías con flechas. Cada bloque va entre marcadores `hero`, `arcos`, `vitrina` y `vitrina-js`. Después de correr `galeria_colecciones.py`:

    python herramientas/inicio_secciones.py prototipos

## Catálogo de estados (oferta, quedan pocas, agotada)

`catalogo.py` es la única fuente del precio anterior y de las unidades de cada pieza. Lo leen `construir_paginas.py` (tarjetas, fichas, búsqueda, Precios especiales), `inicio_secciones.py` (estantería del inicio) y `galeria_colecciones.py`. Para cambiar un estado se edita `ESTADO` y se vuelve a construir todo:

    python herramientas/construir_paginas.py prototipos
    python herramientas/galeria_colecciones.py prototipos
    python herramientas/inicio_secciones.py prototipos

## Cabecera, menú y pie (sitio.py)

`sitio.py` es la única fuente de la cabecera (con Lo nuevo, Precios especiales, cuenta, favoritos y carrito), los atajos de celular, el menú lateral, el pie con el boletín y las flechas de toda galería que se desliza de lado (`flechas()`), con sus estilos (`SITIO_CSS`) y su comportamiento (`SITIO_JS`: cuenta, contador del carrito, favoritos, avisos de llegada y boletín). Llega a tres lugares:

- las páginas de `construir_paginas.py`, por `cabecera()` y `PIE`;
- la plantilla `prototipos/ficha-producto.html`, con `sincronizar()` antes de copiarla a todas las fichas y lámparas;
- el inicio aprobado, que lo inyecta `inicio_secciones.py`.

**Cómo se arma una galería con flechas.** La lista lleva la clase `pista` y va dentro de un contenedor `.carrusel`; justo después va `flechas('id-de-la-lista', 'categorías', hasta=960)` (`hasta` esconde las flechas desde ese ancho). Atributos opcionales en la lista: `data-centro=".clase-de-la-foto"` (centra las flechas a la altura de esa foto y no de toda la tarjeta), `data-bucle` (fila sin fin; las copias son inertes) y `data-pasa-solo` (avanza sola a 28 px/s; solo con `data-bucle`, hoy solo en las reseñas). Las flechas son círculos translúcidos sobre la galería; el color, el desenfoque y el halo del chevrón están en `FLECHAS_CSS`.

El carrito también sale de `sitio.py`: `ENVIO_GRATIS` es el único lugar del monto del envío gratis, y `hqhCarrito` (el guion que va delante de la cabecera; en `pago.html` lo pone `alta_fidelidad.py`) lee, guarda y suma piezas en `hqh-carrito` y escribe el aviso de cuánto falta. Para cambiar el monto: se cambia ahí y se vuelve a correr `construir_todo.py` (y `copy_deck_home.py` para el copy deck).

Las casillas de compra (Políticas HqH v0.8, 15/12/2026) van solo en `pago.html`, al final del paso «Pago» (decisión del negocio). El carrito y la hoja del carrito no llevan casillas.

La página «Mis favoritos» la arma `favoritos_pagina.py`. En el navegador, el prototipo guarda `hqh-favoritos`, `hqh-avisos`, `hqh-sesion` y `hqh-bienvenida`. Después de cambiar `sitio.py` se vuelve a construir todo:

    python herramientas/construir_paginas.py prototipos
    python herramientas/galeria_colecciones.py prototipos
    python herramientas/inicio_secciones.py prototipos

## Tema de Shopify (construir_tema.py)

```bash
py -3 herramientas/construir_todo.py prototipos   # primero los prototipos
py -3 herramientas/construir_tema.py               # después el tema, en tema/
```

`tema/` es un tema Online Store 2.0 completo (layout, secciones, snippets, plantillas JSON, ajustes, textos en `locales/es.default.json` y recursos planos en `assets/`). No se edita a mano ni se sube en esta rama (está en `.gitignore`): se publica en la raíz de las ramas `develop` (pruebas) y `main` (producción), que son las que Shopify conecta desde GitHub.

Qué se convierte solo y qué se escribe a mano:

- **Automático** (desde `prototipos/`): el CSS de cada tipo de página (`hqh-base.css`, `hqh-paginas.css`, `hqh-categoria.css`, `hqh-inicio.css`, `hqh-ficha.css`, `hqh-quiz.css`); las secciones del inicio (`inicio-01` a `inicio-15`), el modal de bienvenida y las páginas de información (`pagina-*`). Cada texto visible pasa a ser un ajuste de texto con el texto del prototipo como valor inicial, y cada imagen un selector de imagen que, vacío, muestra la foto del prototipo. Las listas de piezas del inicio se vuelven colecciones elegibles. Las notas, `[POR CONFIRMAR]` visibles y lo marcado `.proto` / `.solo-proto` se quitan. Los enlaces entre páginas se traducen a direcciones de Shopify en `ruta()`.
- **A mano** (`herramientas/tema/`): cabecera, pie, tarjeta de pieza, ficha (`main-product`), colección, carrito, búsqueda, cuenta de cliente, favoritos, blog, página de texto, 404, clave de la tienda, tarjeta de regalo, ajustes generales y textos. Llevan marcadores que se llenan desde `sitio.py`: `__ENVIO_GRATIS__`, `__NOMBRE_LEGAL__`, `__NIT__`, `__DIRECCION__`, `__FLECHAS_JS__`.

Lo que hay que crear en el admin para que los enlaces lleguen: las colecciones (`jarrones-y-recipientes`, `porcelanas-y-figuras`, `vajillas`, `cristaleria`, `accesorios-de-mesa`, `esculturas-pequenas`, `decoraciones-del-hogar`, `lamparas`, `candelabros-y-portavelas`, `navidad-y-pesebres`, `bolsos-y-sombrillas`, `precios-especiales`, `la-mesa-que-recibe`, `primer-hogar`, `protagonistas`, `regalos`, `lo-nuevo`, `seleccion-del-inicio`), las páginas con su plantilla (`nosotros`, `envios`, `cambios-y-garantia`, `pieza-rota`, `preguntas`, `por-mayor`, `seguimiento`, `quiz-orientacion`, `politica-de-cookies`, `favoritos`), el blog `historias`, los menús y los metacampos de `docs/shopify-modelo-de-contenido.md`.

Fotos y videos (18/12/2026):

- **Los videos no van en el tema.** La portada (`inicio-01`) tiene dos ajustes de video, «Video para computador» y «Video para celular». Los videos se suben en Contenido > Archivos y se eligen en el editor; los del prototipo están en `prototipos/videos/` (`portada.mp4` y `portada-m.mp4`). Si en el editor no se elige ninguno, la portada usa los dos del prototipo ya subidos a Archivos de la tienda (`VIDEO_PREDETERMINADO` en `construir_tema.py`, con sus direcciones de Shopify; 19/12/2026). Así Shopify los sirve en varias calidades, y no depende de que acepte `.mp4` dentro de `assets/`, cosa que no está confirmada.
- **Nombres en el editor.** Shopify corta el nombre de una sección a 25 caracteres. `NOMBRES_EDITOR` en `construir_tema.py` les da un nombre corto que se reconozca («Portada con video», «Banda de temporada», «Ventana de bienvenida»…).
- **Guiones de las páginas.** `paginas()` copia a cada sección los guiones propios de la página (el del cuestionario, por ejemplo) y deja fuera solo la copia de `base.js` (`BASE_JS`), que ya está en `hqh-sitio.js`. `rutas_en_guion()` cambia los enlaces (`mesa.html`) y las fotos (`fotos/escenas/…`) escritos dentro del guion por sus direcciones de Shopify. Los estilos propios del cuestionario salen de su primer bloque `<style>` con `css_quiz()`, encerrados en `.quiz-pagina`.
- **Fotos de las secciones convertidas.** `foto()` de `construir_tema.py` da a cada foto un ajuste de imagen. Con foto elegida en el editor, la etiqueta lleva `srcset` (`snippets/foto-srcset.liquid`: anchos de 360 a 1800 que la foto tenga) y el `sizes` del prototipo (si no trae, `auto, 100vw` en las diferidas): el navegador pide al CDN de Shopify el tamaño que se ve, no 1800 px en el celular. `width` y `height` salen de la foto elegida o, sin ella, del archivo del prototipo (`medidas()` lee webp, png, jpg y svg); las fotos de banco de respaldo no tienen medidas conocidas y el theme check las sigue marcando hasta que se elige la foto propia.
- **Letras desde la tienda.** `sitio.py · LETRAS` es la única fuente: los tres `@font-face` de Cormorant Garamond (500–600 e itálica 500) y Jost (400–500), sin precarga (20/12/2026: le quitaba ancho de banda a la foto de la portada; la quinta columna de `LETRAS_ARCHIVOS` la vuelve a poner), con los archivos en `prototipos/letras/` (subconjunto latino de Google Fonts, licencia SIL Open Font License 1.1). `alta_fidelidad.py` lo pone en la cabeza de todas las páginas, también las hechas a mano; el tema copia los archivos a `assets/letra-*.woff2` y escribe `snippets/letras.liquid` (con `preload_tag` si alguna lleva precarga), que los dos layouts muestran antes de `content_for_header`. El bloque va entre `<!-- letras:ini -->` y `<!-- letras:fin -->`, y `bloques()` lo salta al sacar los CSS (si no, correría las posiciones `[0]`, `[1]`).
- **Escrituras bloqueadas por Windows.** `reintento.py` hace que `io.open` reintente unos 10 s cuando el antivirus o el indexador tienen tomado un archivo recién escrito (OSError 22). Lo importan los tres generadores.
- **Guiones al final del tema, con `defer`**, en este orden: `hqh-carrito.js`, `hqh-sitio.js` y, según la plantilla, `hqh-inicio.js` o `hqh-ficha.js` (la ficha usa `hqhCarrito`: por eso va en `layout/theme.liquid` y no en `main-product`).
- **Las capas del bodegón** (`inicio-03`) usan las fotos `escena-sala-*.webp` de `assets/`: `capas_tema()` escribe en `data-capas` la dirección de cada capa para computador y celular, y el guion del inicio las usa cuando vienen. Todavía no se cambian desde el editor (la guía de contenido pide que sí).
- **La construcción se detiene** si queda en el tema una ruta del prototipo (`fotos/…`, `videos/…`, `marca/…`), porque en Shopify daría 404. Así se encontró el error del video el 18/12/2026.

Administrar la tienda desde aquí (19/12/2026): la CLI de Shopify (`npx -y @shopify/cli@latest`, 5.2.8 o más nueva) se autentica una vez con `store auth --store hq1p0m-hi.myshopify.com --scopes <permisos>` (abre el navegador; el negocio inicia sesión y aprueba) y luego corre consultas y cambios con `store execute --store hq1p0m-hi.myshopify.com --query-file <archivo> [--variable-file <json>] --json`, más `--allow-mutations` para cambiar algo. Permisos aprobados: productos, contenido, páginas, navegación, archivos, publicaciones y políticas legales; el tema no, porque llega desde GitHub. **Se corre desde Bash, no desde Python:** el Python de este equipo es de la Microsoft Store y Windows le guarda AppData aparte, así que la CLI lanzada desde Python no encuentra la sesión. Las colecciones creadas por la API quedan sin publicar hasta `publishablePublish` en el canal Tienda online.

**Al publicar, no pisar el editor.** Cuando el negocio guarda en el editor del tema, Shopify escribe esos cambios en la rama `main` de GitHub (sobre todo `templates/*.json` y `config/settings_data.json`, por ejemplo los videos de la portada). Antes de publicar: `git log origin/main` y, si hay commits de Shopify después de la última publicación, llevar esos ajustes a los generadores o conservar esos archivos de `main` en lugar de los de `tema/`.

Sin la CLI de Shopify no se corre `shopify theme check`; la revisión que se hace es estática (JSON válido, etiquetas Liquid cerradas, nombres de sección de 25 caracteres o menos, textos y recursos que existen).

