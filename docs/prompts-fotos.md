# Prompts para generar las fotos de muestra en Codex

Versión 1 · 27/11/2026. Para el prototipo de alta fidelidad.

## Para qué sirven

Estas fotos reemplazan las fotos de banco (Pexels) mientras llegan las fotos reales de las piezas.

Las fotos generadas con IA son **ilustrativas**. No se publican en la tienda real como si fueran la pieza que se vende: en Shopify cada producto lleva su foto real. En el prototipo, el pie de cada página ya lo aclara.

## Cómo se usan

1. Genere la imagen en Codex con el **estilo común** más el prompt de la pieza o la escena.
2. Guárdela con el nombre exacto de la tabla, en la carpeta indicada:
   - piezas: `prototipos/fotos/piezas/`
   - escenas: `prototipos/fotos/escenas/`
3. Formato: `.jpg`. También sirven `.webp` y `.png`.
4. Reconstruya el sitio:

   ```
   python herramientas/construir_todo.py prototipos
   ```

La foto guardada gana sobre la de banco en todas las páginas: tienda, fichas, inicio, carrito y pago. No hay que tocar código. Si después llega la foto real, se guarda con el mismo nombre y reemplaza a la generada.

## Estilo común

Péguelo al inicio de cada prompt.

> Product photograph for an online home decor store in Colombia. Soft natural daylight from a window on the left, warm and diffuse, gentle soft shadow under the object. Photorealistic, true-to-life colors and materials, sharp focus, shot with a 70mm lens at eye level, slightly above the object. Calm, elegant, uncluttered. No people, no hands, no text, no logos, no watermarks, no brand names, no price tags.

### Piezas

Agregue:

> Single object centered with generous empty space around it, seamless background in warm off-white (#FBFAF9) fading to light oatmeal (#E8DCC6) at the bottom. Vertical 4:5, 1600 × 2000 px.

### Escenas

Agregue:

> Lived-in Colombian home, warm neutral palette (off-white, oatmeal, sand, warm wood, touches of burgundy), real furniture, natural light. Decorative objects (vases, porcelain figures, glassware, artificial flowers) styled in the space, nothing staged like an antique shop.

## Piezas: `prototipos/fotos/piezas/`

Todas en 4:5 vertical, 1600 × 2000 px.

| Archivo | Prompt de la pieza |
|---|---|
| `anfora-decorativa-de-ceramica.jpg` | A decorative amphora-shaped ceramic vase with two small handles, smooth glazed surface. |
| `arreglo-bajo-en-cuenco.jpg` | A low arrangement of artificial fabric flowers in a shallow ceramic bowl, soft blush and cream tones. |
| `ave-de-ceramica-cafe.jpg` | A small decorative bird figurine in glazed brown ceramic, sitting pose. |
| `ave-de-porcelana-azul.jpg` | A small decorative bird figurine in glossy pale blue porcelain, sitting pose. |
| `ave-de-porcelana-blanca.jpg` | A small decorative bird figurine in glossy white porcelain, sitting pose. |
| `azucarera-de-ceramica.jpg` | A ceramic sugar bowl with a lid and a small knob, cream glaze. |
| `bandeja-con-florero.jpg` | A flat decorative tray with a small clear glass bud vase on it, holding one artificial stem. |
| `centro-de-mesa-con-flores.jpg` | A table centerpiece of artificial fabric flowers in a low ceramic base, cream, blush and champagne tones. |
| `centro-de-mesa-en-cuenco-blanco.jpg` | A table centerpiece of artificial latex flowers in a round white ceramic bowl. |
| `cuenco-bajo-blanco.jpg` | A shallow white ceramic bowl, wide and low, matte glaze. |
| `cuenco-para-servir.jpg` | A medium ceramic serving bowl, warm sand glaze. |
| `escultura-curva-blanca.jpg` | A small abstract sculpture with soft curved organic shapes, white matte ceramic. |
| `escultura-curva-cafe.jpg` | A small abstract sculpture with soft curved organic shapes, brown matte ceramic. |
| `esfera-de-porcelana.jpg` | A decorative sphere in glossy white porcelain on a small round base. |
| `esfera-decorativa.jpg` | A decorative resin sphere with a smooth satin finish, sand color. |
| `esfera-sobre-base.jpg` | A decorative resin sphere resting on a small cylindrical base. |
| `figura-de-ceramica-arena.jpg` | A small decorative ceramic figure in sand-colored matte glaze, simple abstract form. |
| `figura-de-porcelana-rosa.jpg` | A small decorative porcelain figure in soft pink glaze, simple abstract form. |
| `florero-de-vidrio-transparente.jpg` | A tall clear glass flower vase, empty, with subtle reflections. |
| `jarra-de-vidrio.jpg` | A clear glass pitcher with a handle, empty. |
| `jarron-alto-de-porcelana.jpg` | A tall slender white porcelain vase, glossy, with a narrow neck. |
| `jarron-con-relieve.jpg` | A white porcelain vase with a subtle horizontal relief pattern on its body. |
| `jarron-de-porcelana-con-relieve.jpg` | A rounded porcelain vase with a raised relief pattern, ivory glaze. |
| `jarron-de-vidrio-ambar.jpg` | A rounded amber glass vase, warm translucent color, light passing through it. |
| `juego-de-6-copas-ambar.jpg` | Six amber glass goblets arranged in two rows, empty. |
| `juego-de-6-copas-de-vino.jpg` | Six clear wine glasses arranged in two rows, empty. |
| `juego-de-6-platos-arena.jpg` | A neat stack of six ceramic dinner plates in sand color, one plate leaning in front. |
| `juego-de-6-platos-verdes.jpg` | A neat stack of six ceramic dinner plates in muted sage green, one plate leaning in front. |
| `ramo-alto-con-florero.jpg` | A tall bouquet of artificial fabric flowers in a clear glass vase, cream and blush. |
| `ramo-de-flores-rosa-y-champana.jpg` | A bouquet of artificial fabric flowers in pink and champagne tones, wrapped stems, lying on its side. |
| `ramo-en-cuenco-blanco.jpg` | An arrangement of artificial latex flowers in a white ceramic bowl. |
| `recipiente-con-tapa-de-ceramica.jpg` | A ceramic canister with a lid, cream glaze. |
| `recipiente-con-tapa-verde.jpg` | A ceramic canister with a lid, muted green glaze. |
| `recipiente-de-porcelana-con-tapa.jpg` | A small white porcelain jar with a lid, glossy. |
| `recipiente-pequeno-de-ceramica.jpg` | A small ceramic container, sand glaze, simple cylindrical shape. |
| `vajilla-de-16-piezas-blanca.jpg` | A white porcelain 16-piece dinnerware set: four dinner plates, four side plates, four bowls and four mugs, neatly stacked. |
| `jarron-de-ceramica-blanca-con-asas.jpg` | A white ceramic vase with two handles, matte glaze. |
| `lampara-1.jpg` | A table lamp with a ceramic base and a white fabric shade, switched on, warm light. |
| `lampara-2.jpg` | A small mushroom-shaped table lamp, switched on, warm light. |
| `lampara-3.jpg` | A slim floor lamp with a fabric shade, switched on, in a corner. |
| `lampara-4.jpg` | A table lamp with a glass base, switched off, daylight. |
| `lampara-5.jpg` | A globe-shaped table lamp in white glass, switched on, warm light. |
| `lampara-6.jpg` | A small bedside lamp, switched on, warm light. |

Las lámparas 2 a 6 tienen nombres de ejemplo: ajuste el prompt cuando se conozcan las piezas reales.

## Escenas: `prototipos/fotos/escenas/`

| Archivo | Dónde se ve | Formato | Prompt de la escena |
|---|---|---|---|
| `cat-porcelanas.jpg` | Inicio, categoría Porcelanas y figuras | 4:5 · 1600 × 2000 | Porcelain figures and a small bird figurine on a living room shelf. |
| `cat-jarrones.jpg` | Inicio, Jarrones y recipientes | 4:5 | Three ceramic vases of different heights on a sideboard. |
| `cat-flores.jpg` | Inicio, Flores artificiales | 4:5 | A bouquet of artificial flowers in a glass vase on a dining table. |
| `cat-mesa.jpg` | Inicio, Mesa | 4:5 | A set table for four with white dinnerware, wine glasses and linen napkins. |
| `cat-centros.jpg` | Inicio, Centros de mesa | 4:5 | A floral centerpiece in the middle of a long dining table. |
| `cat-esculturas.jpg` | Inicio, Esculturas pequeñas | 4:5 | A small curved white sculpture on a coffee table, with two books. |
| `cat-decoracion.jpg` | Inicio, Decoraciones del hogar | 4:5 | A corner with a table lamp, a vase and a small sculpture on a console. |
| `cat-lamparas.jpg` | Página de lámparas | 4:5 | A table lamp switched on beside an armchair at dusk. |
| `lo-nuevo.jpg` | Inicio, Lo nuevo (foto grande) | 1:1 · 1600 × 1600 | A blue porcelain bird figurine, an amber glass vase and a floral centerpiece together on a wooden table. |
| `temporada.jpg` | Inicio, temporada de Navidad | 4:3 · 1600 × 1200 | A festive dining table at night with candles, white dinnerware and an open gift box beside a white ceramic vase. |
| `nosotros.jpg` | Inicio, Nosotros | 4:3 | A tidy workspace with decorative pieces being unwrapped from tissue paper, no people. |
| `arco-ideas.jpg` | Inicio, ¿Qué lo trae hoy?, ideas | 3:4 · 1500 × 2000 | A warm living room with vases and flowers styled on shelves and a coffee table. |
| `arco-buscar.jpg` | Inicio, ¿Qué lo trae hoy?, buscar | 3:4 | A wall shelf with several decorative pieces lined up. |
| `arco-regalos.jpg` | Inicio, ¿Qué lo trae hoy?, regalos | 3:4 | A wrapped gift with a ribbon next to a porcelain figure on a table. |
| `arco-descuentos.jpg` | Inicio, ¿Qué lo trae hoy?, descuentos | 3:4 | Several ceramic vases grouped on a table in warm light. |
| `col-mesa.jpg` | Colección La mesa que recibe | 4:3 | A dining table ready to receive guests: dinnerware, glassware and a centerpiece. |
| `col-primer-hogar.jpg` | Colección Primer hogar | 4:3 | A small first apartment living room, simple and warm, with a few decorative pieces. |
| `col-regalos.jpg` | Colección Regalos | 4:3 | Decorative pieces with gift wrapping on a table. |
| `col-protagonistas.jpg` | Colección Piezas protagonistas | 4:3 | One statement sculpture on a pedestal in a calm room. |
| `historia-1.jpg` a `historia-4.jpg` | Inicio y Historias, guías | 1:1 | 1: a first vase on an empty shelf; 2: an amphora-shaped vase in soft light; 3: a nativity scene on a sideboard; 4: flowers in a vase on a table. |
| `ambiente-mesa.jpg` | Fichas de mesa, foto «en un ambiente» | 4:5 | A set dining table, close view of the place settings. |
| `ambiente-sala.jpg` | Fichas, foto «en un ambiente» | 4:5 | A living room console with decorative objects. |
| `ambiente-flores.jpg` | Fichas de flores, foto «en un ambiente» | 4:5 | Artificial flowers in a vase on a kitchen table. |
| `ambiente-repisa.jpg` | Fichas, foto de escala | 4:5 | A shelf with books and objects of known size, to read the scale of a piece. |
| `cierre.jpg` | Inicio, cierre a todo el ancho | 16:9 · 2400 × 1350, oscura | Dimly lit shelves with decorative pieces, warm accent lights, dark wood. Dark enough for white text on top. |

## Ambientes por estilo de decoración (galería de la ficha)

La ficha muestra cada pieza en dos lugares de una casa y en una repisa, con un rótulo corto («En la sala», «En el comedor», «En una repisa»). Hoy son fotos de banco por tipo de pieza; lo ideal es una por pieza y por estilo, con la pieza real y siempre en el mismo tamaño que tiene. Guárdelas como `prototipos/fotos/escenas/ambiente-<lugar>.jpg` o, por pieza, con la clave de la pieza y el lugar.

- **Nórdico:** «[pieza] sobre una mesa de roble claro en una sala nórdica, paredes blancas, luz de mañana por la ventana, una manta de lana gris y un libro al lado, foto editorial de interiores, 4:5».
- **Rústico:** «[pieza] sobre una mesa de comedor de madera maciza con vetas, sillas de mimbre, pared de ladrillo encalado, luz cálida de tarde, foto editorial de interiores, 4:5».
- **Clásico:** «[pieza] sobre un aparador de madera oscura con molduras, espejo de marco dorado al fondo, lámpara encendida, tonos crema y tabaco, foto editorial de interiores, 4:5».
- **Moderno cálido:** «[pieza] en una repisa flotante de madera clara junto a libros y una vela, pared color arena, luz suave lateral, foto editorial de interiores, 4:5».
- **Entrada de la casa:** «[pieza] sobre una consola de entrada con un espejo redondo, llaves en un cuenco pequeño, piso de baldosa, luz de día, foto editorial de interiores, 4:5».

Para todas: la pieza nítida y en su escala real, sin personas, sin marcas ni textos visibles, colores fieles a la pieza.

## Recortes sin fondo: `prototipos/fotos/recortes/`

Los arcos de «Elija por tipo de pieza», en el inicio, llevan **una pieza recortada, sin fondo**, de pie en la base del arco. Aquí no sirve una foto con fondo. Mientras no haya recorte, el arco muestra el dibujo de la pieza.

- Formato: **PNG con transparencia** (o WebP con transparencia), vertical 3:4, 1200 × 1600 px.
- La pieza entera, con margen arriba y a los lados, apoyada en el borde de abajo.
- En Codex, pida fondo transparente (`background: transparent`). Si sale con fondo, quítelo antes de guardar.
- Con la foto real de la pieza, el recorte se hace a partir de ella.

Estilo común para los recortes; péguelo al inicio de cada prompt:

> Studio product cutout for an online home decor store. One single object, isolated on a fully transparent background (PNG with alpha channel), no floor, no backdrop, no cast shadow, only a very faint contact shadow at the base. Front three-quarter view at eye level, the whole object visible and centered, resting on the bottom edge of the frame with empty space above and on the sides. Soft natural light from the left, true-to-life materials and colors. No text, no logos, no props. Vertical 3:4, 1200 × 1600 px.

| Archivo | Arco | Prompt de la pieza |
|---|---|---|
| `cat-porcelanas.png` | Porcelanas y figuras | A small decorative figure in glossy white porcelain, simple elegant form. |
| `cat-jarrones.png` | Jarrones y recipientes | A decorative amphora-shaped ceramic vase with two small handles, sand-colored glaze. |
| `cat-flores.png` | Flores artificiales | A bouquet of artificial fabric flowers in blush, cream and champagne tones, in a clear glass vase. |
| `cat-mesa.png` | Mesa | A single clear wine glass, elegant and thin-stemmed. |
| `cat-centros.png` | Centros de mesa | A low table centerpiece of artificial flowers in a wide sand-colored ceramic bowl. |
| `cat-esculturas.png` | Esculturas pequeñas | A small abstract sculpture with soft curved organic shapes, dark brown matte ceramic. |
| `cat-decoracion.png` | Decoraciones del hogar | A decorative white porcelain sphere on a small round base. |

Son las mismas piezas que hoy muestran los dibujos. Cuando el negocio elija la pieza que representa cada categoría, se ajusta el prompt.

### Recortes de cada pieza, para las estanterías

Las vistas de **estantería** (la de «Toda la tienda», la de cada categoría y «Piezas de la selección» en el inicio) muestran cada pieza recortada, sin fondo, apoyada en la repisa. La vista de **cuadrícula** sigue con la foto con fondo.

- Use el estilo común de los recortes (arriba) y, después, el prompt de la pieza de la tabla «Piezas».
- Guárdelo con la clave de la pieza y extensión `.png`, en esta misma carpeta: `prototipos/fotos/recortes/jarron-con-relieve.png`, `prototipos/fotos/recortes/lampara-1.png`, etc.
- Mientras una pieza no tenga recorte, la repisa muestra su dibujo.

## Lo que todavía no se puede generar bien

- **La galería de colecciones del inicio** («Mire cada colección puesta en casa»). Necesita la foto real de cada colección y la posición de cada pieza en esa foto. Mientras tanto sigue dibujada.
- **La portada 3D** (la escultura que se arma por capas). Necesita los recortes reales de la escultura o su modelo 3D.
- **Las fichas técnicas.** Medidas, peso y cuidados salen del proveedor, no de una imagen.
