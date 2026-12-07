# DESIGN.md · Historias que Habitan

Sistema visual de la tienda. Es la referencia para los prototipos (`prototipos/`), las plantillas (`herramientas/`) y el tema de Shopify. Los valores de color salen de `docs/tokens.json` (manual de marca); este documento dice **para qué** se usa cada uno. El producto, la voz y el público están en `PRODUCT.md`.

## 1. Carácter

Tienda de decoración para el hogar, cálida y editorial, sin lujo impostado. Se ve como una casa bien puesta: papel claro, tinta café, fotos de la pieza en su lugar. Público mayoritario: señoras de 45 años en adelante. Por eso: letra grande, controles de 44 px o más, contraste alto y nada que se mueva solo.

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
- Opciones que se probaron y no quedaron (por si se cambia el token): borgoña #722F37, mostaza quemada #C9962E, ocre tostado #94641C con letra hueso, caramelo quemado #9C5F18 con letra hueso, tinta con hilo dorado. Elegida por el negocio el 30/11/2026: champaña con canto ocre.

## 6. Cabecera y menú

- **Escritorio:** logo, cinco palabras (Tienda, Lo nuevo, Precios especiales, Colecciones, Historias) en Jost 15 px; Precios especiales solo con letra borgoña (lleva a la página de precios especiales, `descuentos.html`; nombre decidido el 07/12/2026); al pasar el cursor se dibuja una línea; la página actual la deja puesta (2 px). A la derecha: Buscar, Ingresar, Favoritos, Carrito.
- **Celular y tableta:** Menú, logo, Ingresar, Favoritos y Carrito, cada uno con su palabra de 13 px bajo el ícono (áreas de 48 × 52 px; por debajo de 360 px de ancho quedan solo los íconos). Debajo, cuatro atajos iguales en papel suave, en 2 × 2 y de 44 px de alto, todos a la vista sin deslizar: Buscar, Lo nuevo, Precios especiales y Ver todos los artículos (decidido el 07/12/2026).
- **Menú lateral:** buscador; Lo nuevo y Precios especiales como filas; «Tienda» con sus categorías (filas de 56 px con flecha) y «Ver todos los artículos»; Colecciones e Historias; al pie, en letra pequeña y dos columnas: cuenta, favoritos, seguir el pedido, ayuda para elegir, por mayor y WhatsApp. Un solo título de grupo («Tienda»). Nada de tarjetas ni colores de fondo distintos.

## 7. Tarjetas de pieza

Foto 4:5 (en estanterías, la pieza recortada sobre su repisa), nombre en Cormorant 22 px, material o meta 15 px en café humo, precio 17 px/600 con el anterior tachado de 15 px y el sello de oferta. Etiquetas de estado 13 px. Corazón de favoritos arriba a la derecha. Al pasar el cursor la foto se acerca 3 % dentro de su marco.

## 8. Ficha de producto (AIDCA)

1. **Atención:** fotos (escritorio: en columna con el bloque de compra fijo; celular: cuadrada con controles encima), nombre, material y color, calificación con promedio y total, precio.
2. **Interés:** colores en círculos, tamaño, tres razones en un bloque de papel suave (cada una con su ícono dorado en un círculo claro de 44 px y texto 16 px/500), Agregar al carrito + Comprar ahora, aviso verde de entrega, filas de beneficios; Descripción y Ficha técnica en acordeón.
3. **Deseo:** la historia de la pieza con su entrada del blog.
4. **Convicción:** calidad, reseñas y Preguntas frecuentes (envíos, si llega rota, cambios y devoluciones). Cada dato en un solo lugar.
5. **Acción:** cierre «Llévela a su casa» con los botones; después, piezas que combinan (complementarias, nunca la misma pieza ni el mismo objeto), cada una con «Agregar al carrito».

La barra fija aparece solo al bajar, con nombre, precio y los dos botones; se oculta en el cierre.

## 9. Movimiento

Motion (motion.dev) en JavaScript puro: presión con resorte en botones, acercamiento de fotos al pasar el cursor, latido del corazón al guardar y salto del contador del carrito. Duraciones de 160 a 500 ms con salida exponencial. **Nada se mueve por hacer scroll** ni aparece con fundido. Con «reducir movimiento» no carga.

**Única excepción (decidida por el negocio el 07/12/2026):** el hero 3D del inicio se arma y gira al bajar la página, como en el inicio aprobado. Condiciones: no retiene el desplazamiento (la página sigue bajando normal), los botones y el texto se ven desde el primer momento sin esperar la animación, y con «reducir movimiento» la escultura aparece armada y quieta. Ninguna otra sección se anima con el scroll ni se mueve sola: las reseñas del inicio van quietas, con flechas y deslizamiento.

**Modal de bienvenida (ajuste del 07/12/2026 a la variante D):** se abre solo una vez, desde la segunda página vista, a los 20 s o al bajar la mitad; **no** se abre al intentar salir. Pide como obligatorios solo correo y celular; nombre y empresa son opcionales.

## 10. Reglas que no se rompen

- La palabra «oferta» no se usa ante el cliente: se dice «precio especial». La página de todo el catálogo se llama «Todos los artículos» y sus enlaces dicen «Ver todos los artículos».

- Voz en «usted»; ninguna palabra de la lista prohibida de `PRODUCT.md`; nada inventado (precios, reseñas y fechas de ejemplo van marcados con `[EJEMPLO]` o `[POR CONFIRMAR]`, visibles con `?notas`).
- El origen de la pieza solo en la ficha técnica.
- Nombres y categorías de piezas (decidido el 07/12/2026): **primero el tipo de objeto, luego el material**. Todo jarrón va en «Jarrones y recipientes» y se llama «Jarrón de <material> …» («Jarrón de porcelana con relieve»); el material también es filtro, no categoría. Lo mismo para las demás piezas (recipiente, figura, plato…).
- Sin violeta, sin degradados de colores, sin vidrio esmerilado, sin etiquetas sobre los títulos.
- Texto de 15 px o más salvo etiquetas; contraste AA en todo el texto.
