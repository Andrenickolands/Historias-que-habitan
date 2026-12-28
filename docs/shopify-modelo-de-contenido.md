# Shopify: modelo de contenido y administración · Historias que Habitan

Versión 1 · 23/11/2026 · De: diseño de producto · Para: desarrollo del tema, y para quien administre la tienda.

**Para qué sirve:** dice dónde vive cada cosa del prototipo en Shopify y cómo se cambia sin tocar código. El tema se construye a medida desde los prototipos de `prototipos/`; no se parte de una plantilla de la tienda de temas.

**Regla de base:** ningún texto, foto, precio ni estado queda escrito en el código. Todo sale del admin de Shopify: productos, colecciones, blog, páginas, metacampos, metaobjetos, menús, ajustes del tema o textos del tema.

Lo que dice [POR CONFIRMAR] se decide al montar la tienda o con el negocio. Las capacidades de Shopify citadas se revisaron en shopify.dev el 23/11/2026.

## 1. Dónde vive cada cosa

| Contenido | Dónde se edita en Shopify | Nota |
|---|---|---|
| Piezas: nombre, descripción, precio, fotos, variantes, modelo 3D | **Productos** | El modelo 3D en formato GLB lo trae Shopify |
| Oferta | **Productos** → «Precio de comparación» | La pieza sale en oferta y entra sola a Precios especiales |
| Quedan pocas y Agotada | **Productos** → inventario | Salen solos del inventario; no se marcan a mano |
| Hecho, Diseño, Historia, medidas, origen, sello «Exclusivo», piezas que combinan | **Productos** → metacampos (sección 2) | Campos propios en el formulario de cada pieza |
| Categorías, Toda la tienda, Lo nuevo, Precios especiales, colecciones de ambiente | **Productos → Colecciones** (sección 3) | Automáticas con reglas, o manuales |
| Testimonios, preguntas frecuentes, materiales, caminos, temporada, escenas de la galería | **Contenido → Metaobjetos** (sección 4) | Fichas con campos fijos, que se llenan como un formulario |
| Inicio: orden de las secciones, títulos, fotos, botones | **Tienda online → Personalizar** (sección 5) | Las secciones se arrastran, se ocultan y se editan |
| Historias | **Tienda online → Blog** (sección 6) | Cada historia es una entrada, con plantilla elegida |
| Nosotros, Envíos, Cambios, Por mayor, Preguntas frecuentes | **Tienda online → Páginas** (sección 7) | Cada una con su plantilla |
| Términos, privacidad, reembolsos y envíos | **Configuración → Políticas** | Shopify crea esas páginas y las enlaza en el pago |
| Menú de la cabecera y columnas del pie | **Tienda online → Navegación** | Un menú por lugar (sección 5) |
| WhatsApp, monto del envío gratis, datos legales, umbral de «quedan pocas», reglas del modal | **Personalizar → Ajustes del tema** (sección 8) | Valores de toda la tienda |
| Textos fijos: botones, errores, estados, mensajes del carrito | **Temas → Editar el contenido predeterminado del tema** (sección 9) | Sale del copy deck |

## 2. Productos

**Campos propios de Shopify que se usan:**
- Título y descripción.
- Precio y «precio de comparación»: la oferta.
- Inventario, con seguimiento activado en cada variante.
- Variantes: color y tamaño.
- Multimedia: cuatro fotos por pieza, recorte para la estantería y modelo 3D (GLB). El orden en que se arrastran en el administrador es el orden de la galería, y cada foto sale también como miniatura debajo de la principal, con el contador «1 / N»: no hay nada más que configurar. El texto alternativo de cada foto (en el administrador, «Agregar texto alternativo») es lo que oye el lector de pantalla en su miniatura («Foto 2 de 5: …»), así que conviene describir la toma («El jarrón en una mesa de comedor»).
- Tipo de producto: la categoría.
- Proveedor: la marca, si la hay.
- Etiquetas: `nuevo`, entre otras.
- SEO.

**Metacampos de producto** (espacio `custom`). Se crean primero, antes de cargar las piezas, en **Configuración → Datos personalizados → Productos**:

| Clave | Tipo | Dónde se ve | Ejemplo o regla |
|---|---|---|---|
| `custom.hecho` | Texto de varias líneas | Ficha: «Hecho, diseño e historia» | Material, medidas y origen comprobables; nada sin fuente |
| `custom.diseno` | Texto de varias líneas | Ficha | Lectura de la forma y el estilo |
| `custom.historia` | Texto de varias líneas | Ficha | Un lugar posible para la pieza en la casa |
| `custom.alto`, `custom.ancho`, `custom.diametro` | Dimensión (cm) | Ficha técnica y tarjetas | Medidas reales de la pieza |
| `custom.material` | Referencia a metaobjeto «Material» (lista) | Ficha, filtros, sección Materiales | Cerámica, porcelana, vidrio, tela |
| `custom.origen` | Texto de una línea | **Solo** en la ficha técnica | Regla de marca: el origen no va en tarjetas ni títulos |
| `custom.razones` | Lista de referencias a metaobjeto «Razón para comprar» | Ficha: las tres razones junto a los botones | Tres por pieza, en el orden en que se eligen; el tema muestra solo las tres primeras. Si queda vacío, el bloque no se muestra |
| `custom.exclusivo` | Verdadero o falso | Sello «Exclusivo» sobre la foto | Solo como sello visual |
| `custom.combina_con` | Lista de productos | Ficha: «Combínela con» | Elegidos a mano |
| `custom.parecidas` | Lista de productos | Ficha agotada: «Parecidas y disponibles» | Si se deja vacío, el tema toma tres de la misma colección y precio cercano |
| `custom.recorte` | Archivo (imagen PNG sin fondo) | Estantería, arcos, Lo nuevo | El dibujo del prototipo es su lugar |
| `custom.cuidados` | Texto de varias líneas | Ficha | Cómo limpiarla |
| `custom.foto_apagada`, `custom.foto_calida`, `custom.foto_neutra`, `custom.foto_fria` | Archivo (imagen) | Solo lámparas: controles de luz | Una foto por estado de luz |
| `custom.bombillo`, `custom.potencia`, `custom.voltaje` | Texto de una línea | Solo lámparas: ficha técnica | [POR CONFIRMAR con el proveedor] |

Para los filtros por color y material, se usan los metacampos estándar de la categoría de producto de Shopify cuando existan, y si no, estos. [POR CONFIRMAR al montar]

**Estados de la pieza:** nadie los escribe. El tema los calcula con los mismos datos en todo el sitio, como hoy hace `herramientas/catalogo.py`:
- **Oferta:** el precio de comparación es mayor que el precio. Una pieza agotada no se muestra en oferta.
- **Quedan pocas:** las unidades disponibles son iguales o menos que el umbral de los ajustes del tema (3 [POR CONFIRMAR]).
- **Agotada:** la pieza no tiene unidades disponibles.

## 3. Colecciones

| Colección | Tipo | Regla en Shopify |
|---|---|---|
| Porcelanas y figuras, Jarrones y recipientes, Flores artificiales, Mesa, Centros de mesa, Esculturas pequeñas, Decoraciones del hogar, Lámparas, Candelabros y portavelas, Navidad y pesebres, Bolsos y sombrillas | Automática | «Tipo de producto» igual a la categoría (Mesa reúne Vajillas, Cristalería y Accesorios de mesa). Las tres últimas llegaron con el inventario de Drive el 20/12/2026 |
| Toda la tienda | La de Shopify | `/collections/all` ya existe |
| Lo nuevo | Automática | Etiqueta igual a `nuevo`, ordenada «de la más nueva a la más antigua». Shopify no tiene regla por fecha de creación; se quita la etiqueta cuando la pieza deja de ser nueva [POR CONFIRMAR: después de cuántos días; se puede automatizar con Shopify Flow] |
| Precios especiales (identificador `descuentos`) | Automática, «cumplir todas» | Precio de comparación mayor que 0 **y** inventario mayor que 0: así una agotada no sale en Precios especiales |
| La mesa que recibe, Primer hogar, Regalos que se guardan, Piezas protagonistas | Manual | Las piezas se eligen a mano |
| Selección del inicio (estantería) | Manual | Las piezas que el negocio quiere mostrar en el inicio |

**Metacampos de colección** (para los arcos y las colecciones de ambiente):
- `custom.linea`: texto corto bajo el nombre.
- `custom.recorte`: la pieza que se ve en el arco, siempre sin fondo (PNG transparente); nunca una foto de ambiente.
- `custom.color`: el color de fondo.
- `custom.escena`: referencia a una «Escena» de la galería.

**Página «Colecciones»** (`/collections`, plantilla `list-collections`; cambio del 14/12/2026, antes era una lista de nombres): una sección «Colecciones» con un bloque por colección; el orden de los bloques es el de la página. Cada bloque elige la colección y el texto del botón («Ver La mesa que recibe»). De la colección salen solos: la foto (**Productos → Colecciones → Imagen de la colección**, con su punto focal para el recorte 4:3), el nombre, la descripción corta (`custom.linea`, la misma de los arcos) y las cuatro primeras piezas con su foto y su estado (agotada, quedan pocas o precio especial). La foto debe venir encuadrada: las piezas grandes en el cuadro, no perdidas en un cuarto vacío (en el prototipo, las fotos de ejemplo se acercan con `--zoom` y `--foco`; en Shopify eso no existe).

## 4. Metaobjetos: contenido que se repite

Regla: lo que aparece **una sola vez** (un título del inicio, por ejemplo) va en los ajustes de la sección. Lo que es una **lista** o se usa en **varios lugares** va en un metaobjeto. Se crean en **Configuración → Datos personalizados → Metaobjetos** y se llenan en **Contenido → Metaobjetos**.

| Metaobjeto | Campos | Lo usan |
|---|---|---|
| **Pregunta frecuente** | Pregunta · Respuesta (texto enriquecido) · Tema (envíos, pagos, cambios, piezas, mayoristas) · «Mostrar en el inicio» (sí o no) · Orden | Página de preguntas, «Antes de comprar» del inicio, categorías, Precios especiales |
| **Testimonio** (si no se usa una app de reseñas) | Estrellas (1 a 5) · Título · Texto · Nombre e inicial · Ciudad · Pieza (producto) · Respuesta de la tienda · Fecha · Permiso de publicar (sí o no) | Testimonios del inicio (solo 3 estrellas o más) y fichas (todas) |
| **Material** | Nombre · Foto de detalle · Texto corto · Colección a la que lleva | «Calidad que se ve de cerca», ficha, filtros |
| **Camino** | Antetítulo · Título · Línea · Foto de fondo · Enlace · Texto del botón | «¿Qué lo trae hoy?» |
| **Temporada** | Nombre · Título · Texto · Foto · Fecha de inicio · Fecha de fin · Colección · Rangos de presupuesto (enlaces) | Sección de temporada: se muestra solo entre sus fechas |
| **Escena** | Foto del ambiente · Colección · Puntos (lista de «Punto») | Galería de colecciones |
| **Punto** | Producto · Posición horizontal (%) · Posición vertical (%) | Los puntos sobre cada foto de la galería |
| **Razón para comprar** | Texto (una línea, hasta 60 caracteres) · Ícono (lista fija: rama, repisa, casa, regalo, sol, gota, mesa, luz) | Fichas: las tres razones de cada pieza. Una razón se escribe una vez y se elige en todas las piezas que la comparten; se escribe en lenguaje de uso (dónde luce, con qué va, para quién es), sin palabras prohibidas ni datos sin confirmar |
| **Garantía** | Ícono · Título · Texto | «Antes de comprar», carrito, pago |
| **Paso de una guía** | Título · Texto · Foto | Plantilla de entrada «Guía» |

## 5. Inicio y partes globales: secciones del tema

Cada sección del prototipo es una sección del tema con ajustes. El movimiento (el hero por capas, los arcos, la galería) va en el código; el contenido, en los ajustes. Shopify admite hasta 25 secciones por página; el inicio tiene 15 (la 2b, «Escena con scroll», se añadió el 13/12/2026).

| # | Sección del prototipo | Qué se edita en Personalizar | De dónde salen los datos |
|---|---|---|---|
| 1 | Portada (13/12/2026; reemplazó al hero por capas, que pasó a la 2b) | Imagen de escritorio (16:9, 1920 × 1080) e imagen de celular (4:5, 720 × 900) con texto alternativo, que deben ser el primer cuadro de su video; video de escritorio (MP4 16:9) y video de celular (MP4 4:5 o 9:16), de 8 a 15 s, sin sonido y en bucle (si no hay video se ve la foto; el del prototipo dura 12 s); H1 («Decoración y regalos para el hogar»), subtítulo, texto y enlace del botón. Sin botón de pausa por decisión del negocio | Ajustes de la sección y archivos de Shopify (los videos se suben a Contenido > Archivos) |
| 2 | Categorías por tipo (arcos) | Un bloque por categoría y el texto del enlace («Ver todos los artículos») | Colección elegida y sus metacampos |
| 2b | Escena con scroll «Domingos en familia» (14/12/2026: la visita, tres señoras tomando tinto en la sala, y la mano que apoya un pocillo con tinto en primer plano) | La foto de la visita (escritorio 3:2 y su recorte de celular 1:1), que es la toma ancha y la foto quieta, con su texto alternativo; las tres capas del plano cercano, del mismo tamaño y encuadre entre sí: la mesa con las señoras desenfocadas al fondo y sin la mano, la sombra del pocillo (PNG transparente) y la mano con el pocillo (PNG transparente), cada una con su recorte de celular; H2 («Descubra esas cosas que acompañan los domingos en familia»); tres frases sin enlace («La vajilla bonita se alista para consentir a los que más quieres.», «El tinto se prepara con calma y se sirve con cariño.», «E Historias junto con usted crean el ambiente para su hogar.»), cada una un bloque de texto; tres puntos de encuadre (hacia dónde entra la cámara en la foto de la visita, dónde está el pocillo en el plano cercano y desde dónde entra la mano). El recorte de la mano y de la sombra se hace antes de subirlas | Ajustes y bloques de la sección. Si falta una capa, se muestra solo la foto de la visita, quieta. El movimiento y sus tiempos (una tabla en el código de la sección) no se editan en el admin |
| 2b (anterior) | (Reemplazado el 14/12/2026 por la fila de arriba, el mismo día.) Escena con scroll «Domingos en familia» (14/12/2026: la sala vacía, la mano que apoya el pocillo con tinto y la sala con la visita, tres señoras tomando tinto) | La foto de la visita (escritorio 3:2 y su recorte de celular 1:1), que es también la foto quieta, con su texto alternativo; la foto de la sala vacía, del mismo encuadre; las tres capas del plano cercano, del mismo tamaño y encuadre entre sí: la mesa sin la mano, la sombra del pocillo (PNG transparente) y la mano con el pocillo (PNG transparente), cada una con su recorte de celular; H2 («Descubra esas cosas que acompañan los domingos en familia»); dos frases sin enlace («La sala se arregla antes de que suene el timbre.» y «Los pocillos buenos salen cuando llega la visita.»), cada una un bloque de texto; cuatro puntos de encuadre por foto (hacia dónde entra la cámara en la sala, de dónde sale en la foto de la visita, dónde está el pocillo en el plano cercano y desde dónde entra la mano). El recorte de la mano y de la sombra se hace antes de subirlas | Ajustes y bloques de la sección. Si falta una capa, se muestra solo la foto de la visita, quieta. El movimiento y sus tiempos (una tabla en el código de la sección) no se editan en el admin |
| 2b (anterior) | (Reemplazado el 14/12/2026 por la fila de arriba.) Escena con scroll «Domingos en familia» (14/12/2026; cuarta versión: la sala con el florero al fondo y, al bajar, el plano cercano de una mano que apoya un pocillo con tinto) | La foto de la sala (escritorio 3:2 y su recorte de celular 1:1) con su texto alternativo; las tres capas del plano cercano, del mismo tamaño y encuadre entre sí: la mesa sin la mano, la sombra del pocillo (PNG transparente) y la mano con el pocillo (PNG transparente), cada una con su recorte de celular; H2 («Descubra esas cosas que acompañan los domingos en familia»); dos frases sin enlace («La sala se arregla antes de que suene el timbre.» y «Los pocillos buenos salen cuando llega la visita.»), cada una un bloque de texto; tres puntos de encuadre por foto (hacia dónde se acerca la cámara en la sala, dónde está el pocillo en el plano cercano y desde dónde entra la mano), para cuando lleguen fotos propias. El recorte de la mano y de la sombra se hace antes de subirlas (no lo hace Shopify) | Ajustes y bloques de la sección. Si falta una capa del plano cercano, se muestra solo la sala, quieta. El movimiento (acercamiento, fundido, la mano que baja) va en el código |
| 2b (anterior) | (Reemplazado el 14/12/2026 por la fila de arriba.) Escena con scroll «Domingos en familia» (14/12/2026; reemplaza al bodegón por capas; segunda versión el mismo día con piezas reales del inventario y dos frases en vez de enlaces). (Reemplazado el 14/12/2026: antes, imagen del bodegón y sus capas, imagen del ramo PJH-301-2, la firma como título y tres líneas Porcelana, Cristal, Flores artificiales) | Imagen completa y 4 capas del mismo tamaño y encuadre (1536 × 1024) con su recorte de celular (900 × 900), con texto alternativo; H2 («Descubra esas cosas que acompañan los domingos en familia»); dos frases de texto sin enlace («Los pocillos buenos salen cuando llega la visita.» y «Y cuando la visita se va, las flores se quedan.»), cada una un bloque de texto. (Reemplazado el 14/12/2026: dos líneas, cada una con título, apoyo y enlace a una colección («Juegos de té y copas» / «para recibir a sus invitados» → mesa; «Jarrones y flores artificiales» / «para darle vida a cada rincón» → flores artificiales); línea de mayoristas («Vendemos al detal y por mayor» y «Cotizar para un negocio» → cuestionario `?para=negocio`).) Las copias desenfocadas se generan antes de subirlas (no las hace Shopify) | Ajustes y bloques de la sección (si falta una capa, se muestra solo la foto completa). El movimiento (cambio de foco) va en el código |
| 3 | ¿Qué lo trae hoy? | Bloques «Camino» | Metaobjeto «Camino» |
| 4 | Lo nuevo (15/12/2026) | Colección (Lo nuevo), cuántas piezas en escritorio (todas las de la colección, en la columna con scroll propio; se puede poner un tope) y en celular (4), foto grande, texto «Lo quiero todo» | Colección Lo nuevo |
| 4 (anterior) | (Reemplazado el 15/12/2026.) Lo nuevo | Colección (Lo nuevo), cuántas piezas (4), foto grande, texto «Lo quiero todo» | Colección Lo nuevo |
| 5 | Testimonios | Título, mínimo de estrellas (3) | App de reseñas o metaobjeto «Testimonio» |
| 6 | Temporada | Qué temporada mostrar | Metaobjeto «Temporada»; se oculta fuera de sus fechas |
| 7 | Galería de colecciones | Bloques «Escena» | Metaobjeto «Escena» y sus «Punto» |
| 8 | Nosotros | Foto, texto y botón de la marca | Ajustes de la sección |
| 9 | Estantería | Colección (Selección del inicio), cuántas piezas, texto del enlace | Colección; «Agregar al carrito» con la API del carrito de Shopify |
| 10 | Calidad que se ve de cerca | Bloques de material | Metaobjeto «Material» |
| 11 | Historias | Blog y cuántas entradas | Últimas entradas del blog Historias |
| 12 | Antes de comprar | Garantías, cuántas preguntas, enlace a todas. Es el único bloque de garantías del inicio | Metaobjetos «Garantía» y «Pregunta frecuente» (las marcadas «Mostrar en el inicio», en su orden; la primera, «¿Será como en la foto?») |
| 13 | ¿Compra para un negocio? | Texto y botón | Ajustes de la sección |
| 14 | Cierre | Foto, textos y botón; desde el 14/12/2026, ajuste de texto «firma» (la frase del manual) sobre el título | Ajustes de la sección |

**Partes globales** (grupos de secciones de Shopify, editables en todas las páginas):
- **Cabecera:**
  - Menú «Principal» de Navegación: Tienda, Lo nuevo, Precios especiales, Colecciones, Historias, Por mayor. Lo nuevo y Precios especiales llevan su estilo destacado por ajuste.
  - Menú «Atajos de celular» de Navegación.
  - Íconos de cuenta, favoritos y carrito.
- **Menú lateral:** menú «Tienda», más las dos tarjetas destacadas (Lo nuevo y Precios especiales) como ajustes.
- **Categorías y colecciones (19/12/2026):** las *categorías* son tipos de producto: colecciones automáticas con la condición «Tipo de producto es igual a …» (una pieza entra sola al ponerle el tipo). Las *colecciones* son conjuntos de piezas que combinan: colecciones manuales. El menú **«Categorías»** (Contenido → Menús, handle `categorias`) ordena las categorías: alimenta el menú lateral y los botones de la página Tienda (`/collections/all`, con Lo nuevo y Precios especiales al final); una categoría con subcategorías dentro del menú (Mesa → Vajillas, Cristalería, Accesorios de mesa) muestra sus subcategorías como botones y en las migas. Agregar una categoría: crear la colección automática por tipo y añadirla a ese menú.
- **Pie:**
  - Franja del boletín, con títulos y textos por ajuste.
  - Cuatro menús de Navegación: Tienda, Ayuda, Su cuenta y La marca.
  - Redes sociales (14/12/2026): «Síganos en redes» con Instagram, TikTok, Facebook y Pinterest, bajo el lema. Los enlaces salen de **Configuración del tema → Redes sociales** (los campos que Shopify ya trae); el ícono de una red sin enlace no se muestra. Los íconos van en el tema, de una tinta. [POR CONFIRMAR: la dirección de la cuenta de la tienda en cada red]
  - Datos legales desde los ajustes del tema.
- **Modal de bienvenida (variante D):** sección o bloque de aplicación con sus textos, los segundos de espera, los días sin volver a mostrarse y un interruptor para apagarlo.

Las secciones con una galería que se desliza de lado (categorías, «¿Qué lo trae hoy?», testimonios, galería de colecciones y «Piezas que combinan» de la ficha) traen sus flechas desde el snippet `flechas.liquid` del tema. No hay nada que configurar: aparecen solas donde la galería no cabe. Los testimonios pasan solos, despacio y sin fin (decidido el 07/12/2026); la velocidad queda fija en el tema (28 px por segundo) para que nadie la suba por error, y se detienen solos con el cursor, el foco, al tocar, fuera de la vista y con «reducir movimiento». Los arcos de categorías por tipo usan el metacampo de colección `custom.recorte` (PNG con fondo transparente); si falta, se ve el dibujo de la pieza, nunca la foto de ambiente de la colección.

## 6. Historias: el blog de Shopify

- **Un blog llamado «Historias».** Cada historia es una entrada con título, extracto, foto, contenido, autor, fecha, etiquetas y SEO. Etiquetas sugeridas: Costumbres, Ideas para la casa, Piezas, Temporada.
- **Plantillas prediseñadas:** son plantillas de entrada del tema. Quien escribe la elige en «Plantilla del tema» al crear la entrada:

| Plantilla | Archivo | Qué trae, en orden |
|---|---|---|
| General | `article.json` | Foto, título, texto, piezas relacionadas |
| Historia de una pieza | `article.pieza.json` | Foto vertical, Hecho · Diseño · Historia de la pieza, texto, la pieza con «Agregar al carrito», piezas que combinan |
| Guía o ideas para decorar | `article.guia.json` | Foto, introducción, pasos con foto, cuadrícula de piezas, preguntas |
| Costumbre o temporada | `article.temporada.json` | Foto a todo el ancho, cita destacada, texto, colección de la temporada |

- **Metacampos de entrada** (Configuración → Datos personalizados → Entradas de blog): `custom.portada_vertical` (imagen), `custom.cita` (texto), `custom.piezas` (lista de productos), `custom.coleccion` (colección), `custom.pasos` (lista de «Paso de una guía»). La plantilla los acomoda sola; si un campo está vacío, su bloque no aparece.
- **Límite honesto:** el cuerpo de una entrada es un editor de texto enriquecido (títulos, negritas, listas, fotos, enlaces), no un constructor de arrastrar y soltar. El diseño lo pone la plantilla.
  - No se recomienda una app de construcción de páginas (por ejemplo, PageFly o Shogun): agrega peso a la página, cobra cada mes y rompe la coherencia del diseño.
- **Listado del blog** (`blog.json`): entrada destacada arriba, filtro por etiqueta y cuadrícula. La sección Historias del inicio toma las últimas entradas sola.
  - Desde el 15/12/2026 cada entrada del listado muestra su foto (la imagen de la entrada), y debajo el tipo (etiqueta), la autora, la fecha y el tiempo de lectura. La destacada lleva foto grande y «Leer la guía»; un ajuste de la sección elige cuál es (si no, la más reciente). La foto de la entrada también abre la guía, como portada.
- **Reglas editoriales:**
  - Hecho, Diseño e Historia, con los hechos con fuente.
  - Trato de tú (desde el 28/12/2026; antes, usted).
  - Las palabras prohibidas del manual de marca.
  - Nada inventado: si una cifra o un dato no está confirmado, se marca.

## 7. Páginas

| Página del prototipo | En Shopify |
|---|---|
| Nosotros | Página con plantilla `page.nosotros.json` y secciones del tema, todas editables desde el editor (15/12/2026): portada (título, frase de la marca, texto y foto), «La H» (texto y foto en arco), «Cómo elegimos» (lista, texto y foto), «Cómo contamos cada pieza» (tres bloques: nombre y texto) y «Dónde estamos» (datos con ícono y botón de WhatsApp). (Reemplazado el 15/12/2026: «Página con plantilla `page.nosotros.json`».) |
| Envíos, Cambios y garantía | Páginas; además, las políticas de envío y de reembolso en **Configuración → Políticas** |
| Cambios y garantía (15/12/2026) | Plantilla `page.cambios.json`: los textos legales van en el contenido de la página; los atajos de «¿Qué necesita?» (ícono, título, texto y destino), el bloque «Si una pieza llega rota» (foto, texto y botón) y los pasos de «Cómo pedir un cambio» son bloques de sección editables. El retracto (15/12/2026) es un bloque con su texto y cuatro filas (título y texto: plazo, cómo pedirlo, la pieza, su dinero); el mismo texto va en **Configuración → Políticas → Política de reembolso**. La fecha de «Actualizado el» es un campo de texto de la sección |
| Términos, Tratamiento de datos | **Configuración → Políticas** (términos del servicio y política de privacidad) [POR CONFIRMAR: textos revisados por un abogado] |
| Términos, Tratamiento de datos (15/12/2026) | El texto de `prototipos/terminos.html` va en «Términos del servicio» y el de `prototipos/politica-de-datos.html` en «Política de privacidad» (Configuración → Políticas). Los datos del responsable salen de Ajustes del tema (datos legales). El borrador lo aprueba un abogado antes de pegarlo |
| Versión y vigencia de las políticas (15/12/2026) | Al final del texto de cada política en **Configuración → Políticas** (y de la de cookies en su página): «Versión HQH-TC-1.0 · Vigente desde el 15 de diciembre de 2026», HQH-PD-1.1 (vigente desde el 18 de diciembre de 2026; antes HQH-PD-1.0) para datos y HQH-PC-1.0 para cookies. Una versión nueva sube el número y cambia la fecha |
| Política de cookies | Página propia, más el aviso de cookies de Shopify (Privacidad del cliente) |
| Términos, Tratamiento de datos, Cookies y Cambios (15/12/2026, tarde) | Los textos son las Políticas HqH v0.5 del negocio (`docs/legal/politicas/`): Términos en «Términos del servicio», Tratamiento de datos en «Política de privacidad», la Guía de posventa en «Política de reembolso» y en el contenido de la página Cambios (Configuración → Políticas). Cookies, en el contenido de su página. Los corchetes son datos que el negocio completa antes de pegar. Los atajos de «¿Qué necesita?» y el bloque de pieza rota siguen siendo bloques de sección. Reemplaza las filas de borrador de arriba |
| Casillas de compra (15/12/2026, Políticas v0.8) | En el prototipo, la casilla de datos va al final de «Datos y entrega» y la de términos y plazo justo antes de «Pagar» (página «Finalice su compra», el negocio, 15/12/2026). En Basic ese es el pago nativo (**Configuración → Pago**): usar lo que traiga el editor [POR CONFIRMAR: qué trae Basic y si basta para el módulo 04; las casillas propias en el pago son de Plus]. Casilla de marketing del pago sin preseleccionar o apagada; políticas del pie en **Configuración → Políticas**; botones de pago acelerado apagados en el tema. El carrito y su cajón no llevan casillas |
| Aviso común y casillas de autorización (15/12/2026) | Textos de Ajustes del tema (datos legales): un aviso común y una casilla por canal de novedades. El responsable que se nombra es «Historias que Habitan» (sale del nombre de la tienda, **Configuración → Información de la tienda**); NIT y dirección van en los mismos ajustes [POR CONFIRMAR: el negocio los entrega]. En estos textos y en el pago se dice «socios transportistas»; Envia.com solo aparece en las páginas legales. En el pago de Basic no se pueden agregar casillas: términos y datos se aceptan en el carrito; las novedades por correo usan la casilla de marketing de Shopify y las de WhatsApp, la de SMS si aplica [POR CONFIRMAR: qué casillas nativas trae el pago en Basic] |
| Envío (plan Basic, 15/12/2026) | **Configuración → Envío y entrega**: tarifas manuales por zona y por peso o precio, más la tarifa gratis desde $150.000. Basic no admite tarifas calculadas por transportistas: Envia.com solo genera la guía |
| Política de cookies (15/12/2026) | Página con su texto en el contenido. El aviso de cookies se activa en **Configuración → Privacidad del cliente** para la región Colombia (Shopify lo trae activo solo para Reino Unido y Europa y pide una política de privacidad publicada). El botón «Cambiar mi elección» de la página reabre ese aviso. La lista de cookies se revisa cuando estén el tema y las apps finales |
| Preguntas frecuentes | Página con plantilla `page.preguntas.json` que lista el metaobjeto «Pregunta frecuente» por tema |
| Por mayor | Página con plantilla `page.por-mayor.json` y formulario de contacto con campos de empresa. Secciones editables (15/12/2026): portada (título, texto, botón y foto), «Para quién cotizamos» (bloques: ícono y nombre del tipo de negocio), «Cómo funciona» (pasos), «Condiciones» (franja de texto), preguntas frecuentes (del metaobjeto «Pregunta frecuente», tema mayoristas) y cierre con dos botones |
| Envíos (15/12/2026) | Plantilla `page.envios.json`: portada (título, texto y foto), tres tarjetas (ícono, título y texto: costos y tiempos, envío gratis con el valor del ajuste del tema, seguimiento), «Cómo embalamos» (texto y tres bloques con dibujo) y el bloque «Si una pieza llega rota» con los dibujos de la pieza y la caja |
| Reportar una pieza rota | Plantilla `page.pieza-rota.json` con formulario: pedido, contacto, descripción, preferencia y tres casillas de foto (la pieza, la caja y otra opcional), cada una con título, ayuda y dibujo editables (15/12/2026). El formulario de contacto nativo de Shopify no sube archivos: hace falta una app de formularios con adjuntos [POR CONFIRMAR: cuál]; sin ella, el formulario envía el texto y pide las fotos por WhatsApp. (Reemplazado el 15/12/2026: «Página con formulario de contacto (foto, pedido, descripción) [POR CONFIRMAR: si se usa una app para adjuntar fotos]».) |
| Seguir mi pedido | Estado del pedido de Shopify, o la app del operador logístico [POR CONFIRMAR] |
| Cuestionario de orientación | Página con plantilla propia; preguntas y resultados en metaobjetos [POR DEFINIR] |
| Mis favoritos | Página con plantilla propia, conectada a la app de favoritos (sección 10) |
| Mi cuenta | Cuentas de cliente de Shopify, con «Mis favoritos» y «Avisos de llegada» |

## 8. Ajustes del tema (toda la tienda)

- Colores y fuentes: los tokens de `docs/tokens.json`.
- Número de WhatsApp de la marca.
- Monto del envío gratis (solo el texto; el envío real se configura en **Configuración → Envíos** y ambos deben coincidir).
- Tiempo de entrega que se muestra («De 2 a 5 días hábiles»).
- Umbral de «quedan pocas» (3).
- Datos del vendedor para el pie: ya los dio el negocio (15/12/2026; `herramientas/sitio.py`). En Shopify: **Configuración → General** (datos de la empresa), **Configuración → Políticas** y Ajustes del tema para el pie y el aviso común.
- Redes sociales del pie: enlace de Instagram, TikTok, Facebook y Pinterest (Configuración del tema → Redes sociales).
- Barra de anuncio: texto y enlace.
- Modal de bienvenida: encendido o apagado, segundos (20), días sin volver a mostrarse (14) y textos.

## 9. Textos fijos del tema

Botones («Agregar al carrito», «Sí, quiero suscribirme», «Por el momento no»), estados («Precio especial», «Quedan pocas», «Agotada»), errores de formulario, mensajes del carrito y de favoritos: van en `locales/es.default.json`. Se cambian en **Temas → Editar el contenido predeterminado del tema**, sin tocar código.

La fuente es `docs/copy-deck-home.md`; si se cambia un texto en Shopify, se actualiza también el copy deck.

## 10. Lo que Shopify no trae y necesita una app

| Función del prototipo | Opción | Nota |
|---|---|---|
| Reseñas con estrellas y respuesta de la tienda | App de reseñas (por ejemplo, Judge.me) [POR CONFIRMAR] | Debe permitir mostrar en el inicio solo las de 3 estrellas o más |
| Aviso de llegada de las agotadas | App de «back in stock» o Klaviyo [POR CONFIRMAR] | Un aviso por correo; sin suscribir a otros correos |
| Favoritos guardados en la cuenta | App de favoritos, o código propio con metacampos del cliente [POR CONFIRMAR] | El prototipo los guarda en el navegador |
| Filtros por material, color, tamaño y precio | Search & Discovery (gratis, de Shopify) | Usa los metacampos de la sección 2 |
| Boletín y modal D | Formulario de clientes del tema o Shopify Forms (gratis) | Nombre, correo y celular; la empresa como etiqueta del cliente [POR CONFIRMAR: campo extra en Shopify Forms] |
| Correos del boletín | **Shopify Messaging** (el negocio, 18/12/2026; antes sin decidir: Shopify Messaging o Klaviyo). Shopify Messaging exige activar Shopify Network Intelligence en **Configuración → Privacidad del cliente**, y eso obliga a cambiar la política de datos (ver brechas, sección 9, 18/12/2026) | Shopify Messaging está en Basic, con 10.000 correos gratis al mes y después 1 USD por cada 1.000 (help.shopify.com, 15/12/2026) |
| Dominio y correo de la tienda | Hostinger (el negocio, 15/12/2026) | El dominio se conecta a Shopify desde el DNS de Hostinger sin tocar los registros del correo (MX). El buzón es para atender, no para envíos masivos. Hoy existe solo `contactanos@historiasquehabitan.com`, el mismo de todas las páginas (el negocio, 15/12/2026). **Recomendación [POR CONFIRMAR por el negocio]:** un solo buzón; Shopify envía las confirmaciones y las novedades con esa dirección como remitente. Para eso se autentica el dominio: en el DNS de Hostinger van los CNAME que da Shopify y un solo registro DMARC (TXT en `_dmarc`, `v=DMARC1; p=none;`); sin eso Shopify envía desde una dirección `@shopifyemail.com`. Conectar la tienda pide A, AAAA y el CNAME de `www`. Si luego hace falta separar mensajes, un alias del mismo buzón (5 en el plan Business Starter). Fuentes: help.shopify.com «Set up your email» y «Connect domain», hostinger.com/support/4625828, consultadas el 15/12/2026 |
| Píxel de Google | App Google & YouTube (el negocio, 15/12/2026) [POR CONFIRMAR: si se conectan Analytics y Ads o solo uno] | Solo carga si la persona autoriza medición o publicidad. Conversiones mejoradas apagadas |
| Píxel de Meta | Canal Facebook e Instagram (el negocio, 15/12/2026) | Intercambio de datos en **Standard**; «Enhanced» y «Maximum» envían nombre, correo y teléfono, y la política de cookies no lo permite. Solo carga si autoriza publicidad |
| Pasarela de pago | [POR CONFIRMAR] | Ver «Decisiones del negocio» en el handoff |
| Operador logístico | [POR CONFIRMAR] | Tarifa por ciudad y seguimiento del pedido |

## 11. Lo que limita el pago (checkout)

El pago de Shopify se personaliza poco sin **Shopify Plus**: las extensiones del checkout y su marca son solo de Plus. En el plan estándar:
- **Casillas legales separadas** (términos y datos): no se pueden agregar al pago. Opción: pedirlas en el carrito, antes de pasar a pagar, o usar los enlaces legales que el pago ya muestra.
- **Pago con sesión que abre en el segundo paso:** Shopify ya llena los datos guardados del cliente, pero el orden de los pasos lo decide Shopify.
- **Un solo tipo de envío** y **pago como invitado:** se pueden configurar en cualquier plan.

[POR CONFIRMAR: plan de Shopify]

## 12. Rutina: quién cambia qué

| Tarea | Dónde | Pasos |
|---|---|---|
| Subir una pieza nueva | Productos → Agregar producto | Fotos y recorte, precio, inventario, tipo, metacampos (Hecho, Diseño, Historia, medidas, material, origen), etiqueta `nuevo`, publicar |
| Ponerla en oferta | La pieza → Precio de comparación | Al terminar la oferta, borrar el precio de comparación |
| Quitarla de Lo nuevo | La pieza → Etiquetas | Borrar `nuevo` [POR CONFIRMAR: o automático] |
| Cambiar la foto o el texto de una sección del inicio | Tienda online → Personalizar | Elegir la sección y editar |
| Activar la temporada | Contenido → Metaobjetos → Temporada | Fechas, foto, textos y colección |
| Publicar una historia | Tienda online → Blog → Agregar entrada | Elegir la plantilla, escribir, llenar foto y piezas |
| Agregar una pregunta frecuente | Contenido → Metaobjetos → Pregunta frecuente | Pregunta, respuesta, tema y si va en el inicio |
| Cambiar el menú | Tienda online → Navegación | Editar el menú Principal, Atajos o los del pie |
| Cambiar el texto de un botón | Temas → Editar el contenido predeterminado del tema | Buscar el texto y cambiarlo |

## 13. Orden de construcción

1. **Modelo de contenido:** crear las definiciones de metacampos (sección 2 y 6) y de metaobjetos (sección 4) antes de cargar productos.
2. **Tema:**
   - tokens;
   - cabecera, menú, pie y modal (hoy en `herramientas/sitio.py`);
   - tarjeta de producto con estados;
   - ficha, colección, carrito, páginas;
   - el inicio con sus 14 secciones;
   - blog y las cuatro plantillas de entrada.
3. **Carga:** productos con sus metacampos (importación por CSV o en bloque), colecciones, metaobjetos, páginas, menús y políticas.
4. **Apps** de la sección 10.
5. **Guía corta para el equipo** con la rutina de la sección 12, y una capacitación.
6. **Pruebas:** los recorridos de la sección 5 del handoff y las hipótesis de su sección 13.

## 14. Pendientes por confirmar

- Plan de Shopify (estándar o Plus): define qué se puede hacer en el pago.
- Apps finales y su costo mensual.
- Cuántos días una pieza cuenta como nueva.
- Quién escribe las historias y cada cuánto se publican.
- Si se importan reseñas que ya existan.
- Textos legales revisados por un abogado en Colombia.
