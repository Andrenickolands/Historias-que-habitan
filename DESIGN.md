# DESIGN.md · Historias que Habitan

Sistema visual de la tienda. Es la referencia para los prototipos (`prototipos/`), las plantillas (`herramientas/`) y el tema de Shopify. Los valores de color salen de `docs/tokens.json` (manual de marca); este documento dice **para qué** se usa cada uno. El producto, la voz y el público están en `PRODUCT.md`.

## 1. Carácter

Tienda de decoración para el hogar, cálida y editorial, sin lujo impostado. Se ve como una casa bien puesta: papel claro, tinta café, fotos de la pieza en su lugar. Público mayoritario: señoras de 45 años en adelante. Por eso: letra grande, controles de 44 px o más y contraste alto.

## 2. Color: roles

| Rol | Token | Valor | Uso | No se usa para |
|---|---|---|---|---|
| Fondo | `--hueso` | #FBFAF9 | Fondo de todas las páginas | |
| Papel suave | `--suave` | #F3F0ED | Bloques, botones de menú y atajos, las tres razones de la ficha, reseñas | Texto |
| Tinta | `--tinta` | #312620 | Texto, títulos, bordes de controles, foco | Botones de compra |
| Texto secundario | `--cafe-humo` | #705C51 | Bajadas, metadatos, precio anterior | Texto de menos de 14 px |
| Líneas | `--perla` | #CDC9C6 | Divisores decorativos | Bordes de controles |
| **Compra** | `--compra` | #F4D9A0 (champaña) + canto #B8862B | **Solo** los botones de comprar: Agregar al carrito, Ir a pagar, Pagar | Fondos, textos, íconos |
| Borgoña | `--borgona` | #722F37 | Sello de precio especial «−N %», «Precios especiales» de la cabecera (letra), favoritos marcados | Botones de compra |
| Dorado | #A8823E | | Estrellas, íconos finos de razones y calidad | Texto pequeño |
| Éxito | `--exito` / `--exito-fondo` | #3F6B4E / #E6EEE7 | Aviso de entrega, confirmaciones, hover de «Comprar ahora» | |
| Aviso | #8A4F0E sobre #F7EAD6 | | «Quedan pocas», solo con conteo real | Urgencia inventada |
| Foco | #C8792C | | Anillo de foco visible (2 px, separado 3 px) | |

Contrastes: tinta sobre hueso 14,1:1 · tinta sobre champaña 10,7:1 · hueso sobre borgoña 9,25:1 · éxito sobre su fondo 5,4:1.

## 3. Tipografía

- **Cormorant Garamond** (600; cursiva 500): nombres de piezas, títulos de página y de sección, historias. Nunca en botones, menús ni precios.
- **Jost** (400 y 500; 600 solo en precios y botones de compra): todo lo demás. El menú, la cabecera y los atajos van **todos** en Jost: una sola letra en la navegación.
- Escala: cuerpo 16 px (1rem) · secundario 15 px · mínimo 13 px solo en etiquetas · h1 de ficha 32-36 px · h2 de sección 28 px · nombre en tarjeta 22 px · precio en tarjeta 17 px/600 · precio en ficha 30 px/600.
- Precio: el anterior va **encima**, tachado y pequeño; el actual grande; el sello «−N %» al lado. Sin «Ahorra» y sin «IVA incluido»: no se escribe en la ficha, el carrito ni el pago (los precios ya lo incluyen; lo aclara Preguntas frecuentes).

## 4. Espacio y forma

- Escala `--s1`…`--s8` = 4, 8, 12, 16, 24, 32, 48, 64 px. Grupos apretados (4-8 px entre lo que va junto), separaciones generosas (24-64 px entre secciones), más aire arriba de un título que debajo.
- Radio: 2 px en botones, campos y tarjetas; 50 % solo en círculos (muestras de color, corazón, flechas sobre la foto); 999 px solo en el contador de fotos.
- Controles: 44 px de alto como mínimo; botones de compra 56 px en la ficha, 52 px en la barra fija.

## 5. Botones

Un solo par en toda la tienda:

- **Comprar** (`.boton.comprar`): champaña #F4D9A0, canto ocre #B8862B de 1,5 px, letra tinta 600, brillo fino arriba (`inset 0 1px 0 rgba(255,255,255,.5)`) y sombra neutra en tinta (`0 8px 18px -8px rgba(49,38,32,.32)`; nunca un halo de color). Al pasar el cursor: #EDCB85, canto #9C6F22, sube 1 px y la sombra crece. Al presionar: baja y se encoge (Motion).
- **Secundario** (`.boton.secundario`): sin relleno, borde tinta de 1,5 px. «Comprar ahora» se pone verde claro (`--exito-fondo`, borde `--exito`) al pasar el cursor.
- Enlaces: texto subrayado de 1 px, separado 3 px.
- **Flechas de galería** (`.flecha`, `herramientas/sitio.py` · `flechas()`; ajuste del 07/12/2026): círculos de 44 px que flotan sobre la galería, a media altura de la foto y a cada lado (en «¿Qué lo trae hoy?», en celular, en la parte alta del arco, para no tapar el texto). Solo los botones llevan la clase de estilo (`button.flecha`); los íconos de flecha de las filas no. Fondo tinta translúcido (`rgba(49,38,32,.44)`) con desenfoque de 14 px, borde hueso de 1 px al 40 %, sombra suave y chevrón hueso de 20 px con un halo oscuro fino para que se lea también sobre fondos claros (el 44 % es decisión del negocio del 08/12/2026 y riesgo aceptado: sobre una foto casi blanca el contraste baja a 2,49:1, por debajo del 3:1 de WCAG 1.4.11; 52 % lo cumpliría con 3,10:1). Cada clic avanza las tarjetas que se ven completas. Al pasar el cursor el fondo se oscurece (.68) y aparece una etiqueta en tinta con su nombre («Ver categorías siguientes»); con el teclado, contorno tinta de 2 px y la misma etiqueta. En los extremos la flecha de ese lado se esconde (con `aria-disabled`, y el foco pasa a la otra). Donde la galería cabe entera (escritorio, o tableta en la ficha) no se muestran. La barra de desplazamiento va oculta: la galería se pasa con las flechas, deslizando con el dedo o arrastrando con el ratón (al soltar se acomoda en la tarjeta más cercana y el arrastre no abre la tarjeta). Las fotos de la ficha conservan sus flechas propias, con miniaturas y contador (ver «Galería de la ficha»).
- **Galería de la ficha** (decidido el 08/12/2026; reemplaza el texto «Foto 1 de 5»): debajo de la foto principal, una fila de miniaturas, una por foto y en el mismo orden, que se desliza de lado (con el dedo o arrastrando con el ratón, sin barra). Cada miniatura lleva directo a su foto y la que se está viendo queda marcada por dentro con un borde tinta de 2 px y un aro hueso de 2 px que la separa de las fotos oscuras, así que también hace de numeración (el foco del teclado va por fuera, en el ámbar de todo el sitio). Miden 64 px en celular y 72 px desde 640 px, separadas 8 px, con radio de 2 px y borde perla. En la esquina de abajo a la derecha de la foto (12 px del borde), el contador «1 / 5»: una pastilla pequeña hueso al 86 %, sin sombra, con letra tinta de 14 px (radio 999 px), para que no estorbe la foto (decidido el 08/12/2026). Arriba a la derecha va el corazón, arriba a la izquierda el rótulo del lugar y las flechas a media altura. El lector de pantalla oye «Foto 1 de 5» cuando la foto se detiene, y cada miniatura se llama solo «Foto 2 de 5» (la descripción ya la dice la foto grande; 08/12/2026). Si una foto grande es un detalle recortado de otra, su miniatura lleva el mismo recorte. Con una sola foto no hay miniaturas ni contador. Las miniaturas y el contador son para celular y tableta (bajo 960 px), donde se ve una foto a la vez. En escritorio todas las fichas, lámparas incluidas, muestran las fotos en columna al costado del bloque de compra, sin miniaturas, contador ni flechas (decidido el 08/12/2026); en las lámparas, el interruptor de luz va encima de la primera foto. El corazón va siempre arriba a la derecha de la primera foto. Bajo 960 px el WhatsApp flotante se aparta solo mientras quedaría encima de una miniatura que se ve, sin fundido, y vuelve apenas deja de tocarla (08/12/2026).
- **Flechas de las reseñas:** las notas son texto, no fotos, así que en celular y tableta (menos de 960 px) el par va debajo de la fila, a la derecha; desde 960 px flotan a los lados como las demás. En todos los anchos el círculo va más lleno (.72), porque detrás hay papel liso y no una foto: así el chevrón pasa de 3:1 (5,79:1).
- **Arcos de «tipo de pieza»** (categorías del inicio): siempre la pieza sola, sin fondo, sobre el arco avena; nunca una foto de ambiente. Mientras no haya recortes reales se ve el dibujo de la pieza; los recortes van en `prototipos/fotos/recortes/<clave>.png` (PNG con fondo transparente) y `alta_fidelidad.py` los pone solos.
- Opciones que se probaron y no quedaron (por si se cambia el token): borgoña #722F37, mostaza quemada #C9962E, ocre tostado #94641C con letra hueso, caramelo quemado #9C5F18 con letra hueso, tinta con hilo dorado. Elegida por el negocio el 30/11/2026: champaña con canto ocre.

## 6. Cabecera y menú

- **Escritorio:** logo, cinco palabras (Tienda, Lo nuevo, Precios especiales, Colecciones, Historias) en Jost 15 px; Precios especiales solo con letra borgoña (lleva a la página de precios especiales, `descuentos.html`; nombre decidido el 07/12/2026); al pasar el cursor se dibuja una línea; la página actual la deja puesta (2 px). A la derecha: Buscar, Ingresar, Favoritos, Carrito.
- **Celular y tableta:** Menú, logo, Ingresar, Favoritos y Carrito, cada uno con su palabra de 13 px bajo el ícono (áreas de 48 × 52 px; por debajo de 360 px de ancho quedan solo los íconos). Debajo, cuatro atajos iguales en papel suave, en 2 × 2 y de 44 px de alto, todos a la vista sin deslizar: Buscar, Lo nuevo, Precios especiales y Ver todos los artículos (decidido el 07/12/2026).
- **Menú lateral:** buscador; Lo nuevo y Precios especiales como filas; «Tienda» con sus categorías (filas de 56 px con flecha) y «Ver todos los artículos»; Colecciones e Historias; al pie, en letra pequeña y dos columnas: cuenta, favoritos, seguir el pedido, ayuda para elegir, por mayor y WhatsApp. Un solo título de grupo («Tienda»). Nada de tarjetas ni colores de fondo distintos.

## 7. Tarjetas de pieza

Foto 4:5 (en estanterías, la pieza recortada sobre su repisa), nombre en Cormorant 22 px, material o meta 15 px en café humo, precio 17 px/600 con el anterior tachado de 15 px y el sello de oferta. Etiquetas de estado 13 px. Corazón de favoritos arriba a la derecha. Al pasar el cursor la foto se acerca 3 % dentro de su marco.

## 8. Ficha de producto (AIDCA)

1. **Atención:** fotos (escritorio: en columna con el bloque de compra fijo; celular: cuadrada con controles encima, contador «1 / 5» y miniaturas debajo), nombre, material y color, calificación con promedio y total, precio.
2. **Interés:** colores en círculos, tamaño, tres razones en un bloque de papel suave (cada una con su ícono dorado en un círculo claro de 44 px y texto 16 px/500), Agregar al carrito + Comprar ahora, aviso verde de entrega, filas de beneficios; Descripción y Ficha técnica en acordeón.
3. **Deseo:** la historia de la pieza con su entrada del blog.
4. **Convicción:** calidad, reseñas y Preguntas frecuentes (envíos, si llega rota, cambios y devoluciones). Cada dato en un solo lugar.
5. **Acción:** cierre «Llévela a su casa» con los botones; después, piezas que combinan (complementarias, nunca la misma pieza ni el mismo objeto), cada una con «Agregar al carrito».

La barra fija aparece solo al bajar, con nombre, precio y los dos botones; se oculta en el cierre.

## 9. Movimiento

Motion (motion.dev) en JavaScript puro: presión con resorte en botones, acercamiento de fotos al pasar el cursor, latido del corazón al guardar y salto del contador del carrito. Duraciones de 160 a 500 ms con salida exponencial. Con «reducir movimiento» no carga.

**Scroll en el inicio (decidido por el negocio el 11/12/2026; reemplaza la «única excepción» del hero del 07/12/2026):** el inicio puede contar su recorrido con escenas que se animan al hacer scroll, las que pida la página: no hay límite de tramos y una escena puede fijarse en pantalla mientras avanza. Se construyen con la skill `scroll-craft` y con fotos reales de las piezas. Se mantiene: el texto y los botones de cada escena se leen sin esperar la animación, hay una composición propia para celular y con «reducir movimiento» cada escena queda quieta y completa. **Fuera del inicio** (colecciones, fichas, carrito, páginas de contenido) nada se anima con el scroll ni aparece con fundido.

**Reseñas que pasan solas (decidido por el negocio el 07/12/2026; reemplaza las reseñas quietas de D1):** la fila de reseñas del inicio avanza sola y sin fin, despacio (28 px por segundo, para leer sin perseguir la tarjeta), sin botón de pausa. Se detiene sola con el cursor encima, con el foco del teclado dentro, al tocarla (queda quieta hasta que sale de la pantalla), cuando no está a la vista y con «reducir movimiento» (ahí queda quieta del todo). Las flechas y el deslizamiento siguen funcionando. Las copias que hacen la fila sin fin son inertes y no se leen dos veces (`inert`, `aria-hidden`). Advertencia registrada: WCAG 2.2.2 pide un control para pausar lo que se mueve más de 5 s; la opción discreta si se quiere cumplir al pie de la letra es un disco de 32 px en la esquina de la fila.

**Modal de bienvenida (ajuste del 07/12/2026 a la variante D):** se abre solo una vez, desde la segunda página vista, a los 20 s o al bajar la mitad; **no** se abre al intentar salir. Pide como obligatorios solo correo y celular; nombre y empresa son opcionales.

## 10. Reglas que no se rompen

- Toda galería que se desliza de lado lleva flechas «anterior» y «siguiente» (decidido el 07/12/2026, principio de UX); deslizar con el dedo y arrastrar con el ratón siguen funcionando. Solo las reseñas del inicio pasan solas (ver §9); ninguna otra galería.
- La palabra «oferta» no se usa ante el cliente: se dice «precio especial». La página de todo el catálogo se llama «Todos los artículos» y sus enlaces dicen «Ver todos los artículos».

- Voz en «usted»; ninguna palabra de la lista prohibida de `PRODUCT.md`; nada inventado (precios, reseñas y fechas de ejemplo van marcados con `[EJEMPLO]` o `[POR CONFIRMAR]`, visibles con `?notas`).
- El origen de la pieza solo en la ficha técnica.
- Nombres y categorías de piezas (decidido el 07/12/2026): **primero el tipo de objeto, luego el material**. Todo jarrón va en «Jarrones y recipientes» y se llama «Jarrón de <material> …» («Jarrón de porcelana con relieve»); el material también es filtro, no categoría. Lo mismo para las demás piezas (recipiente, figura, plato…).
- Sin violeta, sin degradados de colores, sin vidrio esmerilado, sin etiquetas sobre los títulos.
- Texto de 15 px o más salvo etiquetas; contraste AA en todo el texto.
