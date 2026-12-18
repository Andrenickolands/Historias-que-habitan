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

## Inicio premium (12/12/2026)

**Decisión del negocio del 12/12/2026:** por ahora, las imágenes del inicio se generan por completo con IA para darle a la página la calidad de una tienda premium. Las fotos de producto de las fichas y las tarjetas se hacen después con las piezas reales. Las imágenes del inicio son ilustrativas: muestran el tipo de pieza, la luz y el ambiente de la marca, y se reemplazan por fotos reales cuando existan. La regla del manual sigue en pie para la venta: la ficha muestra la pieza real que se entrega.

Referencias: la carpeta «marketing» del Drive (fotos editadas) y las fotos del proveedor (`fotos_ENTREGA_CTN1`). Los originales generados se guardan en `Contexto/ia-inicio/`, que no se sube al repositorio; al sitio solo van las versiones optimizadas.

### Estilo común del inicio

Sale de la sección 10 del manual de marca (fotografía e imagen y moodboard). Se pega igual, palabra por palabra, al inicio de cada prompt del inicio; así todas las imágenes parecen de la misma sesión de fotos.

> Editorial interior photograph for a premium home decor store in Bogota, Colombia. Warm natural window light from the left, soft and diffuse, with long gentle shadows. Palette: warm greige plaster walls, oatmeal and bone-white linen, warm walnut wood and aged bronze, with one quiet accent of deep burgundy or champagne. Materials: porcelain, crystal, linen, bronze, velvet, jute. Calm, uncluttered composition with generous negative space and straight, level lines, shot at eye level with a 50mm lens, shallow depth of field, true-to-life colors, subtle film grain. Lived-in and elegant, never an antique shop, never a white catalog background, no saturated filters. No people, no hands, no text, no letters, no logos, no watermarks.

### Imágenes del inicio, en orden de prioridad

| Archivo | Sección | Formato | Escena |
|---|---|---|---|
| `portada-mesa.webp` / `portada-mesa-m.webp` | 1 · Portada (13/12/2026) | Desde el video: 16:9 (1920 × 1080, ≈ 126 KB) y celular 4:5 (720 × 900, ≈ 40 KB), sacadas del primer cuadro del video (versión 2). La foto de la mesa al atardecer descrita aquí, 3:2 (1536 × 1024), fue la de la primera versión y quedó en `Contexto/ia-inicio/video-portada/` | Mesa puesta con platos de porcelana blanca con filo dorado, servilletas con servilleteros dorados, copas de cristal tallado y un florero de cristal con las flores de la foto PJH-301-2. Hecha con Codex (sin créditos) el 13/12/2026. Prompt: `Contexto/ia-inicio/p/portada-mesa.txt`. Referencias: `drive-flores/pjh-301-2.jpg`, `ref/florero.png`, `ref/copas.png`, `ref/hero-escena-limpia.png`. Es el primer cuadro del video (fila siguiente). |
| `sala-ambiente.png` (no va a la página) | 1 · Portada, último cuadro del video (13/12/2026) | 3:2 (1536 × 1024), recortada a 16:9 | La sala de la misma casa: mesa de centro redonda de nogal, juego de té de porcelana blanca con filo dorado en su bandeja, florero de cristal tallado con flores PJH-301-2, sofá de lino crema; misma luz y pared que la mesa. Hecha con Codex (sin créditos). Prompt: `Contexto/ia-inicio/p/sala-ambiente.txt`. Referencias: `out/portada-mesa.png`, `ref/juego-te.png`, `ref/florero.png`, `drive-flores/pjh-301-2.jpg`. |
| `plantilla-mesa.png` / `plantilla-sala.png` (no van a la página) | 1 · Portada, primer y último cuadro del video, versión 2 (13/12/2026) | 3:2 (1536 × 1024), recortadas a 16:9 | Mesa: recrea el encuadre y la luz clara del video de Pexels (cuadro a los 3 s) con una mujer de delantal de lino caramelo que pone la servilleta con servilletero dorado sobre platos de porcelana con filo dorado, copa de cristal tallado y florero de cristal con tulipanes blancos naturales. Sala: la misma casa, mesa de centro redonda de roble claro con el juego de té en su bandeja y el florero con tulipanes, poltrona verde al fondo. Hechas con Codex (sin créditos). Prompts: `Contexto/ia-inicio/p/plantilla-mesa.txt` y `plantilla-sala.txt`. Referencias: `../pexels-plantilla/cuadros/t3.png`, `ref/florero.png`, `ref/copas.png`, `ref/juego-te.png`. |
| `videos/portada.mp4` / `portada-m.mp4` (versión 2, vigente) | 1 · Portada, video (13/12/2026) | 16:9 (1920 × 1080, ≈ 2,7 MB); celular 4:5 (720 × 900, ≈ 0,9 MB), 12 s en bucle, sin sonido | Video de 12 s en 1080p hecho con Higgsfield (Seedance 2.0, 144 créditos, aprobado por el negocio el 13/12/2026) siguiendo como plantilla el video de banco que le gustó al negocio (Pexels 6949594, «una persona poniendo la mesa», de Mikhail Nilov, descargado con su permiso en `Contexto/pexels-plantilla/`): una mujer con delantal de lino, sin que se le vea la cara, pone la servilleta con su servilletero dorado en el plato de porcelana con filo dorado, deja la copa de cristal tallado, endereza los cubiertos y acomoda tulipanes blancos naturales en el florero de cristal; al final la escena pasa a la sala de la misma casa, donde deja la última taza del juego de té junto a otro florero con tulipanes. Primer y último cuadro: `plantilla-mesa.png` y `plantilla-sala.png`; referencia de movimiento: `Contexto/pexels-plantilla/referencia-9s.mp4` (tres planos del video de Pexels); referencias de imagen: `ref/juego-te.png`, `ref/florero.png`, `ref/copas.png`. Prompt: `Contexto/ia-inicio/p/portada-video-2.txt`. Clip original en `Contexto/ia-inicio/video-portada/v2/`. El bucle funde el final con el primer cuadro (1 s); el recorte de celular cambia de posición en cada plano (cortes a los 3,0, 5,9 y 8,5 s). |
| `videos/portada.mp4` / `portada-m.mp4` (versión 1, reemplazada el 13/12/2026: el negocio no la aprobó) | 1 · Portada, video | 16:9 (1280 × 720, ≈ 2,8 MB); celular 4:5 (576 × 720, ≈ 1,2 MB), 12 s en bucle, sin sonido | Video de 12 s hecho con Higgsfield (Seedance 2.0, 720p, 54 créditos, aprobado por el negocio el 13/12/2026): unas manos terminan de poner la mesa (enderezan la servilleta con su servilletero y acomodan la copa) y la escena pasa, con un deslizamiento lateral, a la sala de la misma casa, donde las manos acomodan el juego de té junto al florero con las flores PJH-301-2. Primer cuadro: la mesa (`out/portada-mesa.png` recortada a 16:9); último: `sala-ambiente.png`; referencias: `ref/juego-te.png`, `drive-flores/pjh-301-2.jpg`, `ref/copas.png`, `ref/florero.png`. Prompt: `Contexto/ia-inicio/p/portada-video.txt`. Clip original en `Contexto/ia-inicio/video-portada/portada-seedance.mp4`; el bucle funde el final con el primer cuadro (1,4 s). Para un clip más nítido: el mismo en 1080p cuesta 144 créditos. |
| `hero-escena.jpg` | (Reemplazado el 14/12/2026; archivos guardados en `Contexto/ia-inicio/capas/bodegon-2b-anterior/`) 2b · Escena con scroll (antes «1 · Portada»), imagen completa (también la versión quieta) | 3:2 | Bodegón sobre un aparador de nogal contra pared greige: juego de té de porcelana blanca con filo dorado en bandeja redonda, ánfora de cristal tallado con flores de foami rubor, durazno y salvia, dos copas de cristal, servilleta de lino. La mitad izquierda queda casi vacía para el titular. |
| `hero-fondo.png` | (Reemplazado el 14/12/2026; archivos guardados en `Contexto/ia-inicio/capas/bodegon-2b-anterior/`) 2b · Escena con scroll, capa del fondo | 3:2 | La misma escena sin los objetos: la pared y el aparador limpios, con la misma luz. |
| `hero-bodegon.png` | (Reemplazado el 14/12/2026; archivos guardados en `Contexto/ia-inicio/capas/bodegon-2b-anterior/`) 2b · Escena con scroll, capa de las piezas | 3:2, fondo transparente | Solo los objetos del bodegón, en la misma posición y escala, con su sombra de contacto. |
| `hero-flores.webp` (reemplazado el 13/12/2026: la versión del prompt `hero-flores-a`/`hero-flores-c` ya no es la vigente; ver la fila siguiente) | (Reemplazado el 14/12/2026; guardado en `Contexto/ia-inicio/capas/bodegon-2b-anterior/`) 2b · Escena con scroll, ramo al frente | Fondo verde para recortar; queda transparente, 1000 × 507 | Una rama corta de las flores de espuma de la foto real PJH-301-2 (primera referencia), con la luz cálida de la escena del hero (segunda referencia), casi horizontal, con el tallo entrando por el borde derecho. Prompt en `Contexto/ia-inicio/p/hero-flores-a.txt`; se recorta con el método del fondo verde. Historia (13/12/2026): la rama desenfocada hecha con IA (`hero-primer-plano.png`) no se veía real; el recorte directo de la foto PJH-301-2 se veía pegado (luz plana y la rama de lado). Las dos quedaron en `Contexto/ia-inicio/capas/`, y la foto original en `Contexto/ia-inicio/drive-flores/pjh-301-2.jpg`. |
| `hero-flores.webp` (cuarta versión, 13/12/2026) | (Reemplazado el 14/12/2026; guardado en `Contexto/ia-inicio/capas/bodegon-2b-anterior/`) 2b · Escena con scroll, ramo al frente | Fondo verde para recortar; transparente | Solo flores de la foto real PJH-301-2, muchas y enteras (sin cortes), con la luz de la escena, para quedar pegado al borde derecho de la pantalla, sobre el aparador. Prompt: `Contexto/ia-inicio/p/hero-flores-e.txt`. Referencias: `drive-flores/pjh-301-2.jpg` y `ref/hero-escena-limpia.png`. Se recorta del verde croma. Versiones anteriores archivadas en `Contexto/ia-inicio/capas/` (`hero-flores-ramo-c.webp`, `hero-flores-ramo-d-vertical.webp`, `hero-flores-rama-descartada.webp`). Pendiente: el florero del bodegón aún tiene flores que no son PJH-301-2. |
| `dom-escena.webp` / `dom-escena-m.webp` (14/12/2026) | (Reemplazado el 14/12/2026 por `jar-*`; archivos guardados en `Contexto/ia-inicio/capas/domingo-anterior/`) 2b · «Domingos en familia», imagen completa (también la versión quieta) | 3:2 (1536 × 1024); celular recorte cuadrado 900 × 900 | [EJEMPLO] hecha con Codex a partir de las fotos del Drive (juego de té perlado, copas de cristal tallado, florero de cristal, flores artificiales rosa y verde salvia; referencias en `Contexto/ia-inicio/ref/`). Comedor con luz de tarde: mesa con mantel de lino, juego de té en su bandeja, copas, florero de cristal con flores, torta casera, sillas corridas, jardín al fondo y, al frente, un jarrón de porcelana perlada con flores rosa y verde salvia. Pared libre a la izquierda para el texto. Prompt: `Contexto/ia-inicio/p/domingo-escena-2.txt` (la primera, `domingo-escena.txt`, no se usó). ≈ 128 KB (celular ≈ 95 KB). |
| `dom-fondo.webp` / `dom-fondo-m.webp` (14/12/2026) | (Reemplazado el 14/12/2026 por `jar-*`; archivos guardados en `Contexto/ia-inicio/capas/domingo-anterior/`) 2b · capa de la mesa nítida | 3:2; celular 900 × 900 | La misma escena sin el jarrón del frente. Prompt: `Contexto/ia-inicio/p/domingo-fondo.txt`. ≈ 120 KB (celular ≈ 88 KB). |
| `dom-fondo-borroso` / `-m` (14/12/2026) | (Reemplazado el 14/12/2026 por `jar-*`; archivos guardados en `Contexto/ia-inicio/capas/domingo-anterior/`) 2b · capa de la mesa desenfocada | 3:2; celular 900 × 900 | Copia desenfocada de `dom-fondo`, hecha por `capas-domingo.py`. ≈ 27 KB (celular ≈ 17 KB). |
| `dom-frente` / `-m` (14/12/2026) | (Reemplazado el 14/12/2026 por `jar-*`; archivos guardados en `Contexto/ia-inicio/capas/domingo-anterior/`) 2b · capa del jarrón nítido | 3:2, fondo transparente; celular 900 × 900 | El jarrón del frente con su sombra, sobre fondo transparente, en la misma posición y escala que la escena. Sale de la versión sobre verde (`Contexto/ia-inicio/p/domingo-verde.txt`). ≈ 36 KB (celular ≈ 33 KB). |
| `dom-frente-borroso` / `-m` (14/12/2026) | (Reemplazado el 14/12/2026 por `jar-*`; archivos guardados en `Contexto/ia-inicio/capas/domingo-anterior/`) 2b · capa del jarrón desenfocado | 3:2, fondo transparente; celular 900 × 900 | Copia desenfocada de `dom-frente`, hecha por `capas-domingo.py`. ≈ 29 KB (celular ≈ 26 KB). |
| `jar-escena.webp` / `jar-escena-m.webp` (14/12/2026) | (Reemplazado el 14/12/2026 por `sala-*`; archivos guardados en `Contexto/ia-inicio/capas/jardin-anterior/`) 2b · «Domingos en familia» con piezas reales, imagen completa (también la versión quieta) | 3:2 (1536 × 1024); celular recorte cuadrado 900 × 900 | [EJEMPLO] hecha con Codex editando `dom-escena` (mismo comedor, luz y encuadre) con las fotos del Drive de cuatro piezas del inventario: pocillos Jardín de Casa PJH-403, copas con borde dorado PJH-108, ánfora con borde dorado PJH-51 y flores PJH-300-2 (recortes en `Contexto/ia-inicio/ref/`). En la mesa, seis pocillos con platos y tres copas; al frente, el ánfora con las flores y su tapa al lado. Nada que repita el video de la portada. Prompt: `Contexto/ia-inicio/p/jardin-escena.txt`. ≈ 114 KB (celular ≈ 89 KB). |
| `jar-fondo.webp` / `-m` (14/12/2026) | (Reemplazado el 14/12/2026 por `sala-*`; archivos guardados en `Contexto/ia-inicio/capas/jardin-anterior/`) 2b · capa de la mesa nítida | 3:2; celular 900 × 900 | La misma escena sin el ánfora ni su tapa. Prompt: `Contexto/ia-inicio/p/jardin-fondo.txt`. ≈ 95 KB (celular ≈ 71 KB). |
| `jar-fondo-borroso` / `-m` (14/12/2026) | (Reemplazado el 14/12/2026 por `sala-*`; archivos guardados en `Contexto/ia-inicio/capas/jardin-anterior/`) 2b · capa de la mesa desenfocada | 3:2; celular 900 × 900 | Copia desenfocada de `jar-fondo`, hecha por `capas-jardin.py`. ≈ 26 KB (celular ≈ 15 KB). |
| `jar-frente` / `-m` (14/12/2026) | (Reemplazado el 14/12/2026 por `sala-*`; archivos guardados en `Contexto/ia-inicio/capas/jardin-anterior/`) 2b · capa del ánfora nítida | 3:2, fondo transparente; celular 900 × 900 | El ánfora con flores y su tapa, con sombra, en la misma posición y escala que la escena. Sale de la versión sobre verde (`Contexto/ia-inicio/p/jardin-verde.txt`; error 0 contra la escena). ≈ 41 KB (celular ≈ 38 KB). |
| `jar-frente-borroso` / `-m` (14/12/2026) | (Reemplazado el 14/12/2026 por `sala-*`; archivos guardados en `Contexto/ia-inicio/capas/jardin-anterior/`) 2b · capa del ánfora desenfocada | 3:2, fondo transparente; celular 900 × 900 | Copia desenfocada de `jar-frente`, hecha por `capas-jardin.py`. ≈ 35 KB (celular ≈ 33 KB). |
| `sala-escena.webp` / `-m` (14/12/2026) | 2b · la sala con el florero al fondo. **Ya no se muestra** (15/12/2026): la página usa `sala-visita`, que salió de editar esta foto; el archivo queda como base para rehacer la visita. (Reemplazado el 15/12/2026: «foto quieta y primera capa».) | 3:2 (1536 × 1024); celular 900 × 900 | [EJEMPLO] hecha con Codex (`p/sala-escena.txt`): la sala con los pocillos Jardín de Casa PJH-403 en la mesa de centro y, al fondo en una esquina, el ánfora PJH-51 con las flores PJH-300-2, a partir de las fotos del Drive |
| `sala-cerca.webp` / `-m` (14/12/2026, con las señoras) | 2b · plano cercano de la mesa, sin la mano, con las tres señoras desenfocadas al fondo | 3:2; celular 900 × 900, recorte desde x = 636, y = 100 | [EJEMPLO] Codex edita `out/sala-cerca.png` con `out/sala-visita-b.png` de referencia (`p/sala-cerca-visita.txt`): solo cambia el fondo desenfocado; la mesa y los pocillos quedan igual píxel a píxel. Se eligió la primera de dos; el recuadro de fondo viejo que quedó detrás del pocillo de atrás se rellenó con el fondo nuevo (`out/sala-cerca-visita-limpia.png`) |
| `sala-cerca.webp` / `-m` (14/12/2026) | (Reemplazado el 14/12/2026 por la fila de arriba: el fondo estaba vacío.) 2b · plano cercano de la mesa, sin la mano | 3:2; celular 900 × 900 | Codex edita `sala-mano` y quita la mano, el brazo y el pocillo que pone (`p/sala-cerca.txt`) |
| `sala-mano.webp` / `-m` (14/12/2026) | 2b · la mano con el pocillo con tinto | 3:2, fondo transparente; celular 900 × 900 | Recorte de `sala-mano.png` (Codex, `p/sala-mano.txt`: plano cercano a la altura de la mesa) con la máscara de la versión sobre verde (`p/sala-mano-verde.txt`) |
| `sala-sombra.webp` / `-m` (14/12/2026) | 2b · la sombra del pocillo al apoyarse | 3:2, transparente; celular 900 × 900 | Lo que la foto con mano tiene más oscuro que la mesa sin mano, cerca del plato (`capas-sala.py`) |
| `sala-visita.webp` / `-m` (14/12/2026) | 2b · la visita: tres señoras toman tinto en la sala (toma ancha y foto quieta; del mismo día, por unas horas, fue la última capa) | 3:2 (1536 × 1024); celular 900 × 900, recorte desde x = 636 | [EJEMPLO] Codex edita `sala-escena` (`p/sala-visita.txt`, con `ref/jardin-pocillos.png`): dos señoras en la mitad derecha del sofá y una en la poltrona, cada una con su pocillo Jardín de Casa con tinto; la sala, la luz y el ánfora con flores se conservan. Elegida la versión «b» de tres (la primera traía a un señor) |
| `envios.webp` (15/12/2026) | Envíos · portada: tres cajas de cartón atadas con cabuya sobre un aparador | 3:2 (1400 × 933) | [EJEMPLO] hecha con Codex (`Contexto/ia-inicio/p/envios.txt`, estilo `estilo.txt`) |
| `cambios-rota.webp` (15/12/2026) | Cambios y garantía · «Si una pieza llega rota»: pocillo de borde dorado sobre papel de seda | 3:2 (1400 × 933) | [EJEMPLO] hecha con Codex (`p/cambios-rota.txt`); reemplaza a `nosotros`, que se repetía con la portada de Nosotros |
| `por-mayor.webp` (15/12/2026) | Por mayor · portada: mesa larga servida para muchos invitados | 3:2 (1200 × 800) | [EJEMPLO] hecha con Codex (`p/por-mayor.txt`); reemplaza la foto de banco que tenía la clave `por-mayor` en `fotos.py` (no se mostraba en ninguna página) |
| `col-mesa.jpg`, `col-primer-hogar.jpg`, `col-regalos.jpg`, `col-protagonistas.jpg` | 7 · Galería de colecciones | 4:3 | Una sala por colección con sus cuatro piezas en fila, en la franja central (en celular solo se ve el centro). Los puntos de cada pieza se miden sobre la foto y van en `FOTO_COL` de `herramientas/galeria_colecciones.py`; si cambia la foto, se vuelven a medir. |
| `mat-porcelana.jpg`, `mat-ceramica.jpg`, `mat-vidrio.jpg`, `mat-cristal.jpg` | 10 · Calidad que se ve de cerca | 16:9 | Macro de cada material: el filo dorado de una taza, el esmalte de la cerámica, el vidrio soplado y liso (transparente y ámbar, con burbujas finas) y el tallado del cristal. Desde el 13/12/2026 el cristal reemplazó a la tela; la foto tallada que antes era «vidrio» pasó a «cristal» y el vidrio se generó de nuevo (prompt en `Contexto/ia-inicio/p/mat-vidrio.txt`). |
| `recortes/cat-*.png` (7) | 2 · Categorías por tipo (arcos) | Fondo transparente | Una pieza por categoría, de pie y entera: ave de porcelana, jarrón, flores en florero, tetera, centro de mesa, escultura y candelabro. |
| `arco-ideas.jpg` | 3 · ¿Qué lo trae hoy?, ideas | 3:4 | Sala cálida con floreros y flores en una repisa y una mesa de centro. |
| `arco-buscar.jpg` | 3 · ¿Qué lo trae hoy?, buscar | 3:4 | Repisa de pared con varias piezas en fila: porcelana, cristal y un jarrón. |
| `arco-regalos.jpg` | 3 · ¿Qué lo trae hoy?, regalos | 3:4 | Caja de regalo envuelta en papel de seda con cinta de raso tinta, junto a una taza de porcelana. |
| `arco-descuentos.jpg` | 3 · ¿Qué lo trae hoy?, precios especiales | 3:4 | Varios jarrones de cerámica agrupados sobre una mesa con luz cálida. |
| `lo-nuevo.jpg` | 4 · Lo nuevo, foto grande | 4:5 | Pieza nueva sobre lino oatmeal, con una copa de cristal y flores al lado. |
| `temporada.jpg` | 6 · Regalos de Navidad | 4:3 | Mesa de Navidad de noche: vajilla blanca con filo dorado, copas, velas y una caja de regalo abierta. |
| `nosotros.jpg` | 8 · Cómo contamos cada pieza | 4:3 | Mesa de trabajo con una pieza de porcelana saliendo del papel de seda, una etiqueta en blanco y yute. |
| `historia-1.jpg` a `historia-4.jpg` | 11 · Historias | 1:1 | 1: un primer jarrón en una repisa vacía; 2: un ánfora en luz suave; 3: un pesebre de porcelana en un aparador; 4: flores en un florero sobre una mesa. |
| `cierre.jpg` | 14 · Cierre a todo el ancho | 16:9, oscura | Repisas de nogal en penumbra con piezas iluminadas por luces cálidas. Oscura para poner texto blanco encima. |

### Cómo se arma la escena por capas (la 2b; hasta el 12/12/2026 era la portada)

*(Reemplazado el 14/12/2026: la 2b ahora es «Domingos en familia»; los pasos del bodegón siguen abajo como historia. Pasos vigentes:)*

Con la visita (14/12/2026, la vigente): los mismos pasos de abajo y, además, `sala-visita`: Codex edita `sala-escena` para sentar a tres señoras con sus pocillos de tinto (`bash Contexto/ia-inicio/gen.sh sala-visita out/sala-escena.png ref/jardin-pocillos.png`); se exporta a .webp (calidad 80) y su recorte de celular desde x = 636, y = 110. No lleva recorte de capas. Además, `sala-cerca` se rehízo con las señoras desenfocadas al fondo (`bash Contexto/ia-inicio/gen.sh sala-cerca-visita out/sala-cerca.png out/sala-visita-b.png`) y se exporta igual, con su recorte de celular desde x = 636, y = 100. `sala-escena` (la sala vacía) ya no se usa en la escena.

Cuarta versión (14/12/2026, la sala y la mano): 1. `sala-escena` (la sala). 2. `sala-mano`: el plano cercano de la misma mesa con la mano que apoya el pocillo, con `sala-escena` y la foto de los pocillos como referencias. 3. Sobre `sala-mano`, dos ediciones: `sala-cerca` (sin la mano) y `sala-mano-verde` (solo la mano y el pocillo, sobre verde). 4. `Contexto/ia-inicio/capas-sala.py 560 110 636 100` recorta la mano con la máscara del verde (con el color de la foto original), saca la sombra comparando la foto con la mesa sin mano y escribe las versiones de escritorio y celular. Comprobación: placa + sombra + mano = la foto con la mano (diferencia media 3 de 255). Los comandos de Codex: `bash Contexto/ia-inicio/gen.sh <clave> <referencias>`.

*(Reemplazado el 14/12/2026 por la cuarta versión; pasos de la segunda:)* Segunda versión (14/12/2026, piezas reales del inventario): 1. Se edita `dom-escena` con las fotos de las cuatro piezas (`jar-escena`, prompt `jardin-escena.txt`). 2. Sobre ella, el ánfora con flores y tapa sobre verde (`jardin-verde.txt`) y la mesa sin el ánfora (`jardin-fondo.txt`). 3. `Contexto/ia-inicio/capas-jardin.py` (copia de `capas-domingo.py` con los nombres nuevos y el recorte de celular `(590, 80, 1490, 980)`) recorta, desenfoca y hace los `-m`.

*(Primera versión, reemplazada el 14/12/2026:)*

1. Se genera la escena completa (`dom-escena`, prompt `domingo-escena-2.txt`).
2. Sobre esa misma imagen se piden dos ediciones: el jarrón del frente sobre fondo verde (`domingo-verde.txt`) y la mesa sin el jarrón (`domingo-fondo.txt`). Coinciden píxel a píxel: se comprobó error 0 entre el jarrón del verde y el de la escena.
3. `Contexto/ia-inicio/capas-domingo.py` recorta el jarrón con su sombra, hace las copias desenfocadas (`dom-fondo-borroso`, `dom-frente-borroso`) y el recorte cuadrado de celular. El movimiento («cambio de foco») funde las copias con opacidad; no anima `filter: blur`.

*(Pasos anteriores, del bodegón:)*

1. Se genera `hero-escena` completa.
2. Sobre esa misma imagen se pide la versión sin objetos (`hero-fondo`) y la versión con solo los objetos sobre fondo transparente (`hero-bodegon`), para que coincidan en posición, escala y luz. Se revisa que el canal alfa sea real y que no queden bordes claros.
3. Al bajar, el fondo se mueve más lento que las piezas y las flores del frente más rápido; las piezas no se separan del aparador. Las flores van fuera de la foto y se salen del marco hacia abajo. En celular la imagen va arriba y el texto debajo. Con «reducir movimiento» se muestra `hero-escena` quieta y completa.

**Método que funcionó (12/12/2026): fondo verde.** Restar la escena menos el fondo no sirve: la porcelana blanca se confunde con la pared y quedan huecos. Lo que funcionó:
1. Se pide una edición de la escena con todo igual menos el fondo, que pasa a verde plano `#00B140` («Edit the attached photograph only…»). Codex conserva el encuadre al píxel (desfase de 0 a 1 px; se comprueba).
2. La transparencia sale del verde (cuánto le sobra de verde a cada píxel frente al rojo y al azul) y se quita el reflejo verde de los bordes. El color sale de la escena original, no de la edición.
3. La capa del fondo es la escena fuera de los objetos (con un margen) y, detrás de ellos, la pared limpia de `hero-fondo`.
4. La portada que se publica es la suma de las capas, para que no haya salto cuando aparecen.
Los recortes de las categorías (`cat-*`) se hicieron igual: la pieza sola sobre verde. Los originales y los guiones están en `Contexto/ia-inicio/` (interno, no se sube).

## Lo que todavía no se puede generar bien

- **La galería de colecciones del inicio** («Mire cada colección puesta en casa»). Necesita la foto real de cada colección y la posición de cada pieza en esa foto. Mientras tanto sigue dibujada.
- **La portada 3D** (la escultura que se arma por capas). Necesita los recortes reales de la escultura o su modelo 3D.
- **Las fichas técnicas.** Medidas, peso y cuidados salen del proveedor, no de una imagen.
