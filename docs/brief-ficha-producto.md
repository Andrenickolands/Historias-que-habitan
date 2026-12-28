# Ficha de producto: qué queremos y por qué · Historias que Habitan

Descripción completa de la página de cada pieza (`herramientas/plantillas/ficha-producto.html`, que genera las 42 fichas de `prototipos/`). Reúne lo que ya está decidido en `PRODUCT.md`, `DESIGN.md`, `docs/handoff-desarrollo.md` y `docs/shopify-modelo-de-contenido.md`, y lo explica en un solo lugar: tipo de diseño, recorrido, marketing, estrategias de diseño, SEO, accesibilidad, administración en Shopify, medición y pendientes.

Fecha: 07/12/2026. Todo lo marcado [EJEMPLO] o [POR CONFIRMAR] sigue sin dato real.

---

## 1. Para qué sirve la página

| | |
|---|---|
| **Trabajo de la página** | Que la persona entienda la pieza, confíe y la compre desde el celular sin ayuda. |
| **Quién llega** | Sobre todo señoras adultas y mayores en Colombia, desde el celular, muchas veces desde una publicación de Instagram o TikTok (dentro del navegador de esas apps) o desde un buscador. |
| **Para qué compran** | Decorar su casa, dar un regalo o tener algo para lucir cuando reciben visitas. |
| **Éxito** | Que agregue al carrito o compre ahora; si la pieza está agotada, que deje el aviso de llegada. |
| **Principio que manda** | La historia acompaña y no estorba: la pieza y el precio van primero. |

---

## 2. Tipo de diseño

**Comercio editorial cálido.** La ficha se ve como una casa bien puesta: papel claro, tinta café y la pieza en su lugar. Es una página para decidir y comprar, así que la expresión de marca vive en los detalles (tipografía, color con función, fotos) y no en efectos.

| Elemento | Decisión |
|---|---|
| **Fondo y superficies** | Hueso #FBFAF9 de fondo; papel suave #F3F0ED para bloques (las tres razones, reseñas). Radio de 2 px en botones, campos y tarjetas; círculos solo en muestras de color, corazón y flechas de la foto. |
| **Tipografía** | Cormorant Garamond 600 para el nombre de la pieza (h1 de 32 a 36 px) y los títulos de sección (28 px); cursiva para la historia. Jost para todo lo demás: texto de 16 px, secundario de 15 px, precio de 30 px/600. Nunca Cormorant en botones, menús ni precios. |
| **Color con función** | Cada color dice algo y no se usa para otra cosa: **champaña con canto ocre** = comprar (solo los botones de compra); **verde** = entrega y confirmaciones; **borgoña** = precio especial «−N %» y favoritos marcados; **dorado** = estrellas e íconos de razones y calidad; **ámbar** = «Quedan pocas», solo con conteo real. |
| **Botones** | Un solo par en toda la tienda. «Agregar al carrito»: champaña #F4D9A0, canto #B8862B, letra tinta 600, 56 px de alto en la ficha. «Comprar ahora»: borde tinta, sin relleno; al pasar el cursor se pone verde claro. |
| **Espacio** | Grupos apretados (4 a 8 px entre lo que va junto) y separaciones generosas (24 a 64 px entre secciones); más aire arriba de un título que debajo. |
| **Fotografía** | Cuatro tomas por pieza: fondo limpio, ambiente, detalle y escala junto a un objeto conocido. La principal, sin texto encima. Mientras no lleguen las fotos del negocio, los marcadores dicen qué foto va en cada lugar. |
| **Disposición** | Escritorio: fotos en columna a la izquierda (todas las fichas, lámparas incluidas; sin miniaturas ni contador) y el bloque de compra fijo a la derecha. Celular: foto cuadrada arriba con sus controles encima y el contador «1 / 5» pequeño en la esquina de abajo a la derecha; debajo, las miniaturas que se deslizan (llevan a cada foto y marcan la que se ve; reemplazan «Foto 1 de 5» desde el 08/12/2026) y luego todo el bloque de compra. |
| **Lo que no se usa** | Violeta, degradados de colores, vidrio esmerilado, etiquetas encima de los títulos, animaciones al hacer scroll, halos de color en los botones. |

---

## 3. Recorrido de la página: AIDCA

La ficha sigue el orden **Atención → Interés → Deseo → Convicción → Acción**. Cada dato vive en un solo lugar; las filas de beneficios llevan a ese lugar en vez de repetirlo.

| Etapa | Qué hay | Por qué |
|---|---|---|
| **Atención** | Migas de pan · galería (ampliar, «Foto 2 de 4», guardar en Pinterest, corazón de favoritos de 48 px) · sello «Exclusivo» con «¿Qué significa?» · nombre · material y color · calificación «4,8 (24 reseñas)» encima del precio · precio (anterior tachado arriba, actual grande, «−N %» al lado) | En el primer vistazo se ve qué es, cuánto vale y qué opinan quienes la compraron. |
| **Interés** | Colores en círculos con su nombre · tamaños con la medida · **tres razones** en un bloque de papel suave, cada una con su ícono dorado · cantidad · «Agregar al carrito» y «Comprar ahora» · aviso verde «Pida hoy y le llega entre el … y el …» · filas de beneficios (envíos, si llega rota, medios de pago, WhatsApp) · Descripción y Ficha técnica en acordeón · visor 3D si la pieza tiene modelo | Todo lo necesario para decidir queda junto a los botones; el detalle técnico está a un toque. |
| **Deseo** | «La historia de esta pieza» en tres niveles: **Hecho** (con fuente), **Diseño** (nuestra lectura de la forma) e **Historia** (una propuesta, no un hecho) · tarjeta de su entrada del blog | Da un lugar a la pieza en la casa de quien compra, sin inventar datos. |
| **Convicción** | «¿Qué tan buena es la calidad de esta pieza?» (material, lo que ve es lo que le llega, embalaje para piezas frágiles, acabado y revisión) · reseñas · Preguntas frecuentes (agua y flores, envíos fuera de Bogotá, si llega rota, cambios y devoluciones, si incluye las flores) | Responde las dudas que frenan la compra justo antes del cierre. |
| **Acción** | Cierre «Llévela a su casa» con foto, nombre, precio, los dos botones y la fecha de entrega · después, «Piezas que combinan», cada una con su «Agregar al carrito» | Quien llegó hasta abajo no tiene que subir para comprar. |

**Barra de compra fija:** aparece solo cuando el formulario de compra ya quedó arriba, con nombre (en escritorio), precio y los dos botones (52 px). Se oculta cuando el cierre está a la vista, para no repetir botones. En una pieza agotada dice «Avisarme cuando llegue».

**Estados de la pieza** (los calcula el tema con los datos de la plataforma, nadie los escribe):
- **Precio especial:** anterior tachado, «−N %» y vigencia; solo con una rebaja real y sus fechas.
- **Quedan pocas:** «Quedan N unidades», con el conteo real; la cantidad no pasa de N.
- **Agotada:** «Agotada por ahora», sin cantidad ni botón de agregar; bloque «Avísenme cuando llegue» (correo y autorización sin sesión; un toque con sesión) y «Parecidas y disponibles».

---

## 4. Principios de marketing aplicados

| Principio | Dónde está en la ficha | Límite que nos pusimos |
|---|---|---|
| **Claridad antes que persuasión** | Nombre que dice qué es, material y color en la bajada, precio grande | Nada de frases vagas en el lugar del nombre o el precio. |
| **Prueba social** | Calificación con promedio y total encima del precio; reseñas completas en la sección de convicción | Solo reseñas reales de quienes compraron, con fecha y permiso. Se publican todas, también las de 1 y 2 estrellas. Sin reseñas reales, el bloque no se muestra. |
| **Anclaje de precio** | Precio anterior tachado encima del actual y «−N %» al lado | Solo con precio anterior verificable. Sin «Ahorra $X» y sin «IVA incluido» en la página (los precios ya lo incluyen; lo aclara Preguntas frecuentes). |
| **Beneficios en lenguaje de uso** | Tres razones: dónde luce, con qué va, en qué estilo | Tres por pieza, elegidas para esa pieza en `custom.razones`; sin datos que no estén confirmados. |
| **Quitar el riesgo** | Filas «Si llega rota, le reponemos la pieza», «Envíos a todo Colombia · vea cómo llega embalada», bloque de calidad, cambios y devoluciones | Cada promesa con su condición real; las pendientes van marcadas [POR CONFIRMAR]. |
| **Certeza de entrega** | «Pida hoy y le llega entre el jueves 3 y el martes 8 de diciembre», en verde, junto a los botones y en el cierre | Fechas calculadas en días hábiles sin festivos; el rango final lo confirma el operador. |
| **Menos fricción** | «Comprar ahora» (agrega y abre el pago), barra fija, cantidad con botones grandes, WhatsApp siempre en el mismo lugar | Un solo botón principal por pantalla. |
| **Narrativa de producto** | Hecho · Diseño · Historia y la entrada del blog | El hecho lleva fuente; la historia se presenta como propuesta. Nada inventado. |
| **Venta complementaria** | «Piezas que combinan», con botón propio | Piezas de otro tipo que acompañen (un ramo pide un florero, no otro ramo); nunca la misma pieza ni el mismo objeto. |
| **Escasez honesta** | «Quedan N unidades» | Solo con el conteo real y un umbral fijo [POR CONFIRMAR: 3]. Sin cuentas regresivas ni «X personas están viendo». |
| **Retener la demanda** | Aviso de llegada y «Parecidas y disponibles» en las agotadas; corazón de favoritos | El aviso se envía una sola vez y no suscribe a otros correos. |
| **Umbral de envío gratis** | En la hoja del carrito: barra de progreso «Le faltan $X para el envío gratis» | Un solo monto para todo el sitio (`ENVIO_GRATIS` en `herramientas/sitio.py`) [POR CONFIRMAR: cobertura; el monto, $150.000, lo confirmó el negocio el 11/12/2026]. |

**Lo que no hacemos en la ficha:** urgencia inventada, ventanas emergentes, sellos de confianza falsos, reseñas filtradas, «Ahorra», palabras de la lista prohibida (innovador, único, lujo, auténtico, original, artesanal, entre otras). «Exclusivo» solo como sello visual, con su explicación.

---

## 5. Estrategias de diseño

1. **Primero el celular.** La mayoría llega desde Instagram o TikTok; todo se prueba primero a 375 px y en el navegador interno de esas apps.
2. **Bloque de compra siempre a mano.** En escritorio queda fijo junto a las fotos; en celular, la barra fija aparece al bajar.
3. **Jerarquía por tamaño y peso, no por adornos.** El precio (30 px/600) y el botón champaña son lo más visible del bloque; lo demás acompaña.
4. **Un color, un significado.** La persona aprende rápido que champaña es comprar y verde es entrega.
5. **Divulgación progresiva.** Descripción, ficha técnica y preguntas en acordeones nativos (`details`), con su texto dentro del HTML.
6. **Un dato en un solo lugar.** Las filas de beneficios enlazan a calidad y a preguntas frecuentes en vez de repetir el texto.
7. **Variantes legibles.** El nombre del color va en texto, no solo la muestra; la agotada se marca con texto y borde punteado; el precio cambia con el tamaño y se anuncia.
8. **Estados con texto, no solo color.** Precio especial, quedan pocas y agotada se leen y se oyen.
9. **Cierre de página que vende.** «Llévela a su casa» repite foto, precio y botones para quien leyó todo.
10. **Movimiento que responde, no que distrae.** Con Motion: los botones bajan con un resorte al presionar, las fotos se acercan 3 % al pasar el cursor, el corazón late al guardar y el contador del carrito salta. Duraciones de 160 a 500 ms. Nada se mueve al hacer scroll ni aparece con fundido; con «reducir movimiento» no carga.

---

## 6. SEO y visibilidad en buscadores e IA

**Ya está en la plantilla**
- `title` con el nombre de la pieza y la marca; `meta description` con nombre, material, medida, precio y envíos a todo Colombia.
- Un solo `h1` (el nombre); un `h2` por sección; `h3` dentro de calidad, historia y piezas que combinan.
- Migas de pan visibles y su `BreadcrumbList` en JSON-LD.
- JSON-LD `Product` con marca, categoría, material, color y `Offer` en COP con disponibilidad y condición.
- Texto completo en el HTML del servidor: descripción, ficha técnica, historia y preguntas (los acordeones usan `details`).
- Respuesta breve al inicio de la descripción (qué es, medida, para qué sirve), pensada para buscadores y asistentes de IA.
- Enlaces internos: categoría (migas), entrada del blog (historia), piezas que combinan, políticas de envío, cambios y pieza rota.
- Idioma `es-CO`. El prototipo lleva `noindex`; se quita en la tienda real.

**Falta para la tienda real**
- `ProductGroup` con sus variantes (color y tamaño), `FAQPage` con las preguntas visibles, detalles de envío, `MerchantReturnPolicy` y `Organization` (sin mencionar ningún otro negocio).
- `AggregateRating` y `Review` solo cuando haya reseñas reales (los agrega la app de reseñas).
- Texto alternativo de cada foto que describa la pieza y la toma («Jarrón de cerámica blanca con asas sobre un aparador»).
- Feeds de Google Merchant Center y Pinterest con el mismo precio y disponibilidad de la página.
- Rendimiento en celular de gama media con 4G: LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1; fotos en AVIF o WebP de menos de 300 KB, la principal con prioridad y las demás diferidas; el visor 3D solo se descarga a pedido.
- En Shopify: título y descripción SEO de cada producto, URL `/products/nombre-de-la-pieza`, canonical en filtros.

---

## 7. Accesibilidad (público mayoritario de señoras)

- Controles de 44 px o más; botones de compra de 56 px; corazón de 48 px.
- Texto de 15 px o más (salvo etiquetas de 13 px); contraste AA en todo el texto (tinta sobre champaña 10,7:1).
- Botones con palabras, no solo íconos; nada depende del hover.
- Galería con botones anterior y siguiente, flechas del teclado y «Foto 2 de 4» anunciado.
- Variantes como grupos de radio con `fieldset` y `legend`; cantidad con «Quitar una unidad» y «Agregar una unidad».
- Precio leído como «Ahora… Antes… Descuento del N %»; calificación como «4,8 de 5 estrellas, 24 reseñas».
- Cambios de precio, confirmaciones y errores anunciados (`aria-live`, `role="status"`, `role="alert"`).
- La barra fija no tapa el foco; foco visible de 2 px en ámbar.

---

## 8. Voz y contenido

- Trato de **tú** (desde el 28/12/2026; antes, usted), frases cortas, cercano y elegante: «Llévala a tu casa», «Pide hoy y te llega…», «¿Tienes una pregunta? Escríbenos por WhatsApp».
- Precios en formato colombiano: $189.900.
- El país de origen va solo en la ficha técnica.
- «Precio especial» en lugar de «oferta» ante el cliente.
- Todo lo que no es real se marca [EJEMPLO] o [POR CONFIRMAR] y se ve con `?notas`.

---

## 9. Qué administra el negocio en Shopify, sin código

| En la ficha | Dónde se edita |
|---|---|
| Nombre, descripción, precio, precio anterior (oferta), variantes, inventario, fotos, modelo 3D, categoría, marca | Campos propios del producto |
| Tres razones para comprar | `custom.razones`: tres razones elegidas de los metaobjetos «Razón para comprar» (texto de hasta 60 caracteres e ícono de una lista fija). Una razón se escribe una vez y sirve para todas las piezas que la comparten; si queda vacío, el bloque no se muestra |
| Hecho · Diseño · Historia | `custom.hecho`, `custom.diseno`, `custom.historia` |
| Material, medidas, origen, cuidados | `custom.material`, `custom.alto` / `custom.ancho` / `custom.diametro`, `custom.origen`, `custom.cuidados` |
| Sello «Exclusivo» | `custom.exclusivo` (verdadero o falso) |
| Piezas que combinan / Parecidas | `custom.combina_con` / `custom.parecidas` (si queda vacío, el tema toma tres de la misma colección y precio cercano) |
| Reseñas | App de reseñas [POR CONFIRMAR] |
| Aviso de llegada | App de «back in stock» o Klaviyo [POR CONFIRMAR] |
| Monto de envío gratis, umbral de «quedan pocas» | Ajustes del tema |
| Preguntas frecuentes | Metaobjetos |

---

## 10. Cómo se mide

Eventos que la ficha ya envía a `dataLayer`: `agregar_al_carrito`, `comprar_ahora`, `cambiar_cantidad`, `agregar_combina`, `agregar_recomendada`, `quitar_del_carrito`, `aviso_llegada`, `favorito_agregar`, `favorito_quitar`, `suscripcion_boletin`, `abrir_historia` (cuando la mitad de la historia queda en pantalla, una vez por visita) y `leer_historia_blog` (al tocar su entrada del blog).

- **Falta:** `ver_producto` al abrir la ficha y `guardar_pinterest`.
- **Corregido el 07/12/2026:** `abrir_historia` esperaba la apertura de un acordeón que ya no existe y nunca se enviaba. Ahora se cuenta cuando la sección se ve, y la entrada del blog tiene su propio evento.

Qué mirar: conversión de la ficha, uso de «Comprar ahora» frente a «Agregar al carrito», lectura de la historia y su relación con la compra, avisos de llegada por pieza agotada y origen del tráfico (Instagram, TikTok, Pinterest, buscadores, asistentes de IA). No se fijan metas hasta tener datos.

---

## 11. Pendientes por confirmar

- Fotos reales de cada pieza (cuatro tomas) y textos alternativos.
- Reseñas reales y la app que las gestiona.
- Tres razones, descripción e historia de cada pieza (hoy son de ejemplo).
- Rango de entrega por ciudad, con el operador logístico.
- Plazo para reportar una pieza rota; política de cambios y retracto revisada por un abogado (Ley 1480 de 2011); garantía.
- Pasarela de pago y medios que se muestran.
- Acabado y revisión de cada pieza, con el proveedor; si se puede usar con agua.
- Monto de envío gratis y umbral de «quedan pocas».
- Formato del sello «Exclusivo».
- Las migas de pan están en 14 px; la regla general pide 15 px o más fuera de etiquetas.
