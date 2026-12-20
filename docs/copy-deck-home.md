# Copy deck del inicio

Historias que Habitan · Versión 3 · 19/11/2026 · Estado: propuesta, sin validar con usuarios ni con el negocio.

Esta versión sigue el orden de 14 secciones aprobado por el negocio (`docs/estructura-inicio.md`) y el prototipo `prototipos/inicio.html` (hasta el 07/12/2026 se llamó `inicio-estructura.html`). Reemplaza a la versión 1, que tenía 22 secciones y el hero de la lámpara. El 19/11/2026 se agregó la sección 3 de testimonios y «Nosotros» y «Lo que se pregunta antes de comprar» pasaron a compartir franja (hoy la 8): en escritorio, lado a lado con un divisorio; cada una conserva sus textos. Después entró «Lo nuevo» en la 3, tras las categorías. El 07/12/2026 (versión 6) «¿Qué lo trae hoy?» subió a la 3, junto a las categorías; Lo nuevo pasó a la 4, los testimonios a la 5 y la temporada a la 6; la 8 quedó solo con «Nosotros» y su pregunta nueva, «¿Será como en la foto?», pasó a las desplegables de «Antes de comprar» (12).

Lo que está entre corchetes falta confirmarlo con el negocio. Nada de este documento es una cifra, una reseña o una promoción real.

## 0. Entorno (Paso 0)

| Revisión | Resultado |
|---|---|
| Perfiles | diseno, marketing, seo y scroll activos. Desarrollo: `ecc` y `superpowers` disponibles. |
| Skills del prompt | Todas disponibles. Dos cambian de nombre: `vercel:vercel-react-best-practices` se llama `vercel:react-best-practices` y `vercel:next-best-practices` se llama `vercel:nextjs`. |
| Skills cargadas en esta fase | `/marketing-skills:copywriting` → diagnóstico, prueba de las tres preguntas, CTA con verbo y objeto, sin muletillas de IA. `/marketing-skills:cro` → una acción principal por pantalla, objeciones antes del cierre. |
| Proyecto | Prototipos en HTML estático generados con Python (`herramientas/`). No hay `package.json`, `components.json`, Tailwind, TypeScript, alias `@/` ni `lib/utils.ts`. |
| Plataforma | Sigue abierta: Shopify o Next.js a medida (`docs/arquitectura-informacion.md` §9 y `docs/handoff-desarrollo.md` §1). El prompt asume Next.js + TypeScript + Tailwind + shadcn. |

**Entorno listo** para mensaje, copy y diseño. Para el código que pide el prompt (`ShoppableGallery`, `CategoryShowcase` y el resto en React) falta decidir la plataforma.

## 1. Las referencias del zip

Un video de 14 s y tres capturas de redes sociales con cuatro sitios de otros estudios: uno de interiorismo, una app de decoración, una tienda de muebles y una tienda de objetos de cerámica. Son trabajo ajeno: de ahí salen principios, no imágenes, nombres, textos ni composición.

| Se toma | Se deja |
|---|---|
| Hero a todo el ancho con un espacio cálido y un titular grande en serif | La palabra «luxury»: el manual prohíbe «lujo» |
| Tarjeta flotante con el producto y su precio sobre la foto | Las cifras «10+ años, 98 % satisfechos, 50K+ clientes»: no hay datos reales |
| Colecciones en mosaico: una pieza grande y varias pequeñas | El tuteo de los textos de ejemplo |
| Sugerencias de búsqueda en fichas («Jarrones», «Copas») | El fondo oscuro de toda la página: la paleta de la marca es clara |
| Banda final a todo el ancho con un CTA | |
| Preguntas frecuentes antes del cierre | |

## 2. Supuestos

- **Siete categorías, no seis.** El prompt pide máximo seis; con siete los arcos de la sección 2 quedan completos y no hay que esconder una.
- **No hay fotos ni modelos 3D.** El wireframe usa dibujos y marcadores `[FOTO …]`. El giro del hero necesita 24 fotos de la escultura real.
- **La pieza del hero es la Escultura curva blanca** ($179.900) [POR CONFIRMAR con el negocio]: se arma por capas, se posa en su base y gira.
- **«Más vendidos» se llama «Piezas de la selección»** hasta que haya datos de ventas.
- **Las reseñas de la sección 5 son de ejemplo** para el diseño, igual que en la ficha. La sección se publica solo con reseñas reales y con permiso. En el inicio se muestran solo reseñas de 3 estrellas o más (`MIN_ESTRELLAS` en `herramientas/inicio_secciones.py`), y entre ellas va al menos una de 3 y una de 4, porque una página con solo cinco estrellas genera menos confianza. Las de 1 y 2 no se esconden: siguen en la ficha de cada pieza, con la respuesta de la tienda. Por eso el texto de apoyo ya no dice «Publicamos las reseñas como llegan».
- **Espacios:** sala, comedor, alcoba y entrada, para el camino «Busco ideas para mi casa». Pide un campo «espacio» en cada pieza [POR CONFIRMAR].
- **Usted en todo.** Los ejemplos del prompt vienen en tú; aquí «Baje para verla armarse y girar», «Mírela de cerca».
- **Navidad:** se puede pedir cualquier día, sin fecha de corte. Ningún texto promete entrega antes del 24 de diciembre; el tiempo por ciudad se ve antes de pagar.
- **Precios especiales (arco 4 de la sección 3 y página `descuentos.html`):** solo rebajas reales, con el precio anterior verificable y sus fechas [POR CONFIRMAR: regla del precio anterior]. El cuestionario ya no está en la sección 3; sigue en el botón «Ayúdeme a elegir» de la sección 13 (Por mayor).
- **Retracto:** el inicio no fija días. El plazo lo definen la página legal y el aviso antes de pagar.
- **Envío gratis desde $150.000** y **medios de pago** (tarjeta, PSE, Nequi, Daviplata) siguen [POR CONFIRMAR], igual que en la ficha y en Preguntas.

## 3. Estrategia en 5 líneas

1. **A quién:** personas en Colombia, sobre todo en Bogotá, que arman o renuevan su casa, reciben visitas o buscan un regalo que se guarde. Compran desde el celular [HIPÓTESIS A VALIDAR].
2. **Qué las frena:** comprar una pieza frágil sin verla. No saben cómo es de verdad, de qué tamaño, ni si llegará entera.
3. **Qué deben sentir:** que ven la pieza puesta en una casa como la suya y saben de qué está hecha y por qué se eligió.
4. **Qué deben hacer:** entrar en un toque a una categoría, una colección o un espacio, o tocar un punto de la foto e ir a la ficha.
5. **Por qué aquí:** cada pieza viene contada en tres niveles (hecho, diseño e historia) y nada se inventa.

## 4. Hero

| | A · Elegida | B · Para la prueba |
|---|---|---|
| H1 | Piezas que se miran desde todos sus lados | Sepa cómo es la pieza antes de comprarla |
| Subtítulo | Esculturas, porcelanas, jarrones y lámparas para su casa. De cada pieza le contamos material, medidas y origen. | El mismo |
| CTA principal | Ver todos los artículos (a la tienda) | Ver todos los artículos (a la tienda) |
| CTA secundario | Ninguno (desde el 11/12/2026, «Ayúdeme a elegir» va en la sección 13, bajo «Solicitar cotización por mayor») | Ninguno |
| Movimiento | La Escultura curva blanca se arma por capas, se posa en su base mientras aparece la sala y gira sobre sí misma | El mismo |

**Por qué A.** El titular dice lo que el movimiento muestra: la escultura gira y se ve por todos sus lados. El subtítulo dice qué se vende y qué distingue a la tienda.

**El botón principal lleva a la tienda** («Ver todos los artículos», a `tienda.html`), no a una sola pieza: quien llega al inicio todavía está mirando. La escultura tiene su propia etiqueta en la escena, «Escultura curva blanca · $179.900», que lleva a su ficha sin competir con el botón.

**Prueba A/B:** A contra B con el mismo movimiento. B responde al miedo de comprar algo frágil sin verlo, y el giro le da la prueba. Métrica principal: clics en «Ver todos los artículos» sobre sesiones. Secundaria: piezas agregadas al carrito desde el inicio. Control: rebote. El tamaño de muestra depende del tráfico mensual [POR CONFIRMAR].

**Qué pasó con las variantes anteriores.** La A de la lámpara («La mesa puesta y la luz encendida») salió cuando la lámpara dejó el hero. La C de Navidad («Regalos que se guardan, para esta Navidad») ya no es hero: es la sección 6 y cambia con cada temporada; su nota de fechas quedó bajo el botón: «Puede pedir cualquier día. El tiempo de entrega a su ciudad lo ve antes de pagar.». La B sigue como la variante de la prueba A/B. La página que comparaba las tres (`inicio-variantes.html`) se borró el 07/12/2026, después de pasar aquí lo que servía; queda en el historial de git.

**El inicio anterior.** Hasta el 07/12/2026 había otro `inicio.html`, el primer diseño, con el H1 «Porcelanas, jarrones y piezas para su mesa y su casa». Sus secciones están todas en el inicio aprobado, salvo dos que el negocio quitó: el retracto en «Antes de comprar» y el camino al cuestionario en «¿Qué lo trae hoy?», que se cambió por precios especiales. El cuestionario sigue a un clic, en «Ayúdeme a elegir», bajo «Solicitar cotización por mayor» (sección 13). Ese H1 nombra lo que más se busca; si la prueba A/B no mejora los clics, es la alternativa para el posicionamiento.

La frase del manual («Hay objetos que no solo decoran. Cuentan historias.») firma la portada hasta el 13/12/2026: iba bajo los botones, en la cursiva de los títulos (antes iba como antetítulo sobre el H1; se movió el 27/11/2026 porque la etiqueta en mayúsculas sobre el título es un recurso de plantilla). Su estructura («no solo… sino…») es la que la skill de copy pide evitar, pero es el lema del manual y no se cambia aquí. (Reemplazado el 14/12/2026: desde esa fecha la firma va en el cierre (14), como línea sobre el título; la 2b usa el texto del negocio «Descubra esas cosas que acompañan los domingos en familia».)

## 5. Copy deck

Orden propuesto del inicio. Los caracteres no cuentan lo que está entre corchetes. ⚠ marca un texto que pasa su límite de palabras.

| Sección | Elemento | Copy | Caracteres | Intención | Variante A/B |
|---|---|---|---|---|---|
| Global · Anuncio y cabecera | Barra de anuncio | Envío gratis en pedidos desde $150.000 [POR CONFIRMAR: cobertura] | 38 | actuar | A |
| Global · Anuncio y cabecera | Barra de anuncio (si no hay envío gratis) | Enviamos a todo el país, con embalaje para piezas frágiles | 58 | confiar | B |
| Global · Anuncio y cabecera | Buscador: etiqueta | Buscar en la tienda | 19 | actuar | — |
| Global · Anuncio y cabecera | Buscador: texto de ejemplo | Buscar jarrones, copas, lámparas… | 33 | actuar | — |
| Global · Modal de bienvenida (variante D) | H2 | Precios especiales solo para suscriptores | 41 | atrapar | — |
| Global · Modal de bienvenida (variante D) | Línea | Y le avisamos cuando lleguen piezas nuevas. | 43 | desear | — |
| Global · Modal de bienvenida (variante D) | Etiqueta del celular | Celular para WhatsApp | 21 | confiar | — |
| Global · Modal de bienvenida (variante D) | Casilla de novedades por correo (sin marcar) | Quiero recibir novedades y ofertas de Historias que Habitan por correo. Puedo retirarme con el enlace de cada mensaje. | 118 | confiar | — |
| Global · Modal de bienvenida (variante D) | Casilla de novedades por WhatsApp (sin marcar) | Quiero recibir novedades y ofertas de Historias que Habitan por WhatsApp. Puedo responder «No quiero recibir novedades». | 120 | confiar | — |
| Global · Modal de bienvenida (variante D) | Botón principal | Quiero los precios especiales | 29 | actuar | — |
| Global · Modal de bienvenida (variante D) | Botón secundario (grande, con borde) | Ahora no | 8 | actuar | — |
| Global · Modal de bienvenida (variante D) | Letra chica | Puede darse de baja cuando quiera. | 34 | confiar | — |
| Global · Modal de bienvenida (variante D) | Confirmación | Listo, ya le llegarán los precios especiales. Le escribiremos a [correo] y por WhatsApp al [celular]. | 84 | confiar | — |
| Global · Modal de bienvenida (variante D) | Paso 2 · Invitación | Si quiere, cuéntenos un poco más | 32 | desear | — |
| Global · Modal de bienvenida (variante D) | Paso 2 · Ayuda de la empresa (opcional) | Si compra para un negocio, así le contamos también los precios al por mayor. | 76 | confiar | — |
| Global · Modal de bienvenida (variante D) | Paso 2 · Botones | Guardar / Seguir mirando | 24 | actuar | — |
| 1 · Portada (video de la mesa puesta) | H1 | Decoración y regalos para el hogar | 34 | atrapar | A (elegida por el negocio, 13/12/2026) |
| 1 · Portada (video de la mesa puesta) | H1 | Sepa cómo es la pieza antes de comprarla | 40 | confiar | B (prueba) |
| 1 · Portada (video de la mesa puesta) | Subtítulo | Descubra vajillas, juegos de té, copas, jarrones y flores artificiales. Cada pieza le da vida e identidad a su hogar. | 117 | desear | A y B |
| 1 · Portada (video de la mesa puesta) | CTA principal (lleva a la tienda) | Quiero ver cosas para el hogar | 30 | actuar | — |
| 1 · Portada (video de la mesa puesta) | Nombre accesible de la foto | Una mujer con delantal de lino pone la mesa: servilleta con servilletero dorado sobre un plato de porcelana con filo dorado, copa de cristal tallado y florero de cristal con tulipanes blancos | 191 | confiar | — |
| 2b · Escena «domingos en familia» (entre 2 y 3) | H2 (texto del negocio, 14/12/2026) | Descubra esas cosas que acompañan los domingos en familia | 57 | atrapar | — |
| 2b · Escena «domingos en familia» (entre 2 y 3) | Frase 1 (con la visita: las señoras toman tinto; palabras del negocio, 15/12/2026) | La vajilla bonita se alista para consentir a los que más quieres. | 65 | desear | — |
| 2b · Escena «domingos en familia» (entre 2 y 3) | Frase 2 (mientras la mano sirve el pocillo; palabras del negocio, 15/12/2026) | El tinto se prepara con calma y se sirve con cariño. | 52 | desear | — |
| 2b · Escena «domingos en familia» (entre 2 y 3) | Frase 3 (con el pocillo ya en la mesa; palabras del negocio, 15/12/2026) | E Historias junto con usted crean el ambiente para su hogar. | 60 | confiar | — |
| 2b · Escena «domingos en familia» (entre 2 y 3) | Nombre accesible de la foto | Tres señoras toman tinto en pocillos con borde de flores, en una sala con luz de tarde: dos ríen en el sofá, la tercera las escucha desde la poltrona y al fondo hay un ánfora con flores crema y durazno | 201 | confiar | — |
| 2 · Categorías por tipo (arcos) | H2 | Elija por tipo de pieza | 23 | actuar | — |
| 2 · Categorías por tipo (arcos) | Apoyo | En cada una puede buscar por material, color y tamaño. | 54 | confiar | — |
| 2 · Categorías por tipo (arcos) | Porcelanas y figuras: línea | Figuras y piezas para la repisa | 31 | desear | — |
| 2 · Categorías por tipo (arcos) | Porcelanas y figuras: CTA | Ver porcelanas | 14 | actuar | — |
| 2 · Categorías por tipo (arcos) | Jarrones y recipientes: línea | Para flores, ramas o solos | 26 | desear | — |
| 2 · Categorías por tipo (arcos) | Jarrones y recipientes: CTA | Ver jarrones | 12 | actuar | — |
| 2 · Categorías por tipo (arcos) | Flores artificiales: línea | Ramos que no se marchitan | 25 | desear | — |
| 2 · Categorías por tipo (arcos) | Flores artificiales: CTA | Ver flores | 10 | actuar | — |
| 2 · Categorías por tipo (arcos) | Mesa: línea | Vajillas, copas y accesorios para servir | 40 | desear | — |
| 2 · Categorías por tipo (arcos) | Mesa: CTA | Ver la mesa | 11 | actuar | — |
| 2 · Categorías por tipo (arcos) | Centros de mesa: línea | Para el centro del comedor | 26 | desear | — |
| 2 · Categorías por tipo (arcos) | Centros de mesa: CTA | Ver centros de mesa | 19 | actuar | — |
| 2 · Categorías por tipo (arcos) | Esculturas pequeñas: línea | Formas para la mesa de centro | 29 | desear | — |
| 2 · Categorías por tipo (arcos) | Esculturas pequeñas: CTA | Ver esculturas | 14 | actuar | — |
| 2 · Categorías por tipo (arcos) | Decoraciones del hogar: línea | Relojes y objetos para cada rincón | 34 | desear | — |
| 2 · Categorías por tipo (arcos) | Decoraciones del hogar: CTA | Ver decoración | 14 | actuar | — |
| 2 · Categorías por tipo (arcos) | Candelabros y portavelas: línea | Luz para la mesa y repisas | 26 | desear | — |
| 2 · Categorías por tipo (arcos) | Candelabros y portavelas: CTA | Ver candelabros | 15 | actuar | — |
| 2 · Categorías por tipo (arcos) | Navidad y pesebres: línea | Pesebres, faroles y bolas de nieve | 34 | desear | — |
| 2 · Categorías por tipo (arcos) | Navidad y pesebres: CTA | Ver Navidad | 11 | actuar | — |
| 2 · Categorías por tipo (arcos) | Bolsos y sombrillas: línea | Para llevar todos los días | 26 | desear | — |
| 2 · Categorías por tipo (arcos) | Bolsos y sombrillas: CTA | Ver bolsos y sombrillas | 23 | actuar | — |
| 2 · Categorías por tipo (arcos) | Botón al pie (centrado, lleva a la tienda) | Ver todos los artículos | 23 | actuar | — |
| 2 · Categorías por tipo (arcos) | Flechas en celular y tableta (nombre y etiqueta) | Ver categorías anteriores · Ver categorías siguientes | 53 | actuar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | H2 | ¿Qué lo trae hoy? | 17 | actuar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Apoyo | Elija por dónde empezar. | 24 | actuar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: antetítulo | Inspiración | 11 | atrapar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: título | Busco ideas para mi casa | 24 | atrapar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: línea | Sala, comedor, alcoba o entrada | 31 | confiar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: CTA | Ver ideas por espacio | 21 | actuar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: antetítulo | Búsqueda | 8 | atrapar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: título | Ya sé qué pieza quiero | 22 | atrapar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: línea | Búsquela por su nombre | 22 | confiar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: CTA | Buscar una pieza | 16 | actuar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: antetítulo | Regalos | 7 | atrapar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: título | Busco un regalo | 15 | atrapar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: línea | Por ocasión o por presupuesto | 29 | confiar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: CTA | Ver regalos | 11 | actuar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: antetítulo | Precios especiales | 18 | atrapar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: título | Busco precios especiales | 24 | atrapar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: línea | Piezas rebajadas, con el precio anterior a la vista | 51 | confiar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Arco: CTA | Ver precios especiales | 22 | actuar | — |
| 3 · ¿Qué lo trae hoy? (arcos con foto) | Flechas en celular y tableta (nombre y etiqueta) | Ver opciones anteriores · Ver opciones siguientes | 49 | actuar | — |
| 4 · Lo nuevo | H2 | Lo nuevo | 8 | desear | — |
| 4 · Lo nuevo | Apoyo | Las piezas que acaban de llegar a la tienda. [POR CONFIRMAR: cada cuánto llegan piezas nuevas] | 44 | desear | — |
| 4 · Lo nuevo | Botón sobre la foto (lleva a Lo nuevo) | Lo quiero todo | 14 | actuar | — |
| 4 · Lo nuevo | Tarjeta de cada pieza (4, las más recientes) | [Nombre de la pieza] · [Precio]. Oferta y «Quedan pocas» salen del catálogo | 46 | desear | — |
| 5 · Testimonios | H2 | Lo que dicen quienes ya compraron | 33 | confiar | — |
| 5 · Testimonios | Apoyo | Una muestra de lo que dicen quienes ya compraron. En la ficha de cada pieza están todas sus reseñas. [POR CONFIRMAR: política de reseñas] | 100 | confiar | — |
| 5 · Testimonios | Flechas (nombre y etiqueta) | Ver reseñas anteriores · Ver reseñas siguientes | 47 | confiar | — |
| 5 · Testimonios | Aviso del prototipo | [Reseñas de ejemplo para el diseño. Esta sección se publica solo con reseñas reales y con permiso de quien las escribe.] | 0 | confiar | — |
| 5 · Testimonios | Reseña de ejemplo · 5 estrellas | Llegó entera y bien empacada. Pedí el jarrón con asas para Medellín. Venía en caja, con papel de seda, y es igual al de la foto. | 128 | confiar | — |
| 5 · Testimonios | Reseña de ejemplo · 5 estrellas | La mesa quedó lista para la visita. Compré la vajilla blanca y las copas. Combinan entre sí y no tuve que buscar nada más. | 122 | desear | — |
| 5 · Testimonios | Reseña de ejemplo · 3 estrellas | Una copa llegó despicada. La caja venía golpeada y una de las seis copas tenía el borde despicado. Me la cambiaron, pero tardó más de lo que esperaba. | 150 | confiar | — |
| 5 · Testimonios | Respuesta de la tienda (reseñas de 3 o menos) | [RESPUESTA REAL PENDIENTE] | 0 | confiar | — |
| 5 · Testimonios | Regla | En el inicio, solo reseñas de 3 estrellas o más. Las de 1 y 2 siguen en la ficha de cada pieza. | 95 | confiar | — |
| 5 · Testimonios | Reseña de ejemplo · 4 estrellas | Bonita, más pequeña de lo que imaginé. La escultura es preciosa, pero la imaginaba más grande. Las medidas estaban en la ficha; debí mirarlas mejor. | 148 | confiar | — |
| 5 · Testimonios | Reseña de ejemplo · 5 estrellas | Llegó bien hasta Pereira. La mandé directo a la casa de mi mamá como regalo de Navidad y le llegó bien embalada. | 112 | confiar | — |
| 5 · Testimonios | Reseña de ejemplo · 5 estrellas | Nadie cree que sean de tela. Llevo meses con el ramo en la entrada y sigue igual. Todos preguntan si son naturales. | 115 | desear | — |
| 5 · Testimonios | Firma de cada reseña | [Nombre e inicial del apellido] · [ciudad] · [pieza, con enlace a su ficha] | 4 | confiar | — |
| 6 · Temporada | Antetítulo | Temporada de Navidad | 20 | atrapar | — |
| 6 · Temporada | H2 | Regalos que se guardan, para esta Navidad | 41 | atrapar | — |
| 6 · Temporada | Apoyo | Porcelanas, cristalería y figuras para regalar, embaladas para viajar. Envíos a todo el país. | 93 | desear | — |
| 6 · Temporada | Presupuestos | Hasta $100.000 · De $100.000 a $250.000 · Más de $250.000 | 57 | actuar | — |
| 6 · Temporada | CTA | Encontrar un regalo | 19 | actuar | — |
| 6 · Temporada | Fechas (bajo el botón) | Puede pedir cualquier día. El tiempo de entrega a su ciudad lo ve antes de pagar. | 81 | confiar | — |
| 7 · Galería de colecciones | H2 | Mire cada colección puesta en casa | 34 | desear | — |
| 7 · Galería de colecciones | Apoyo | Toque una pieza de la foto para ver su precio y abrir su ficha. | 63 | actuar | — |
| 7 · Galería de colecciones | Franja cerrada (escritorio) | [Nombre de la colección] | 0 | actuar | — |
| 7 · Galería de colecciones | Punto: nombre accesible | Ver [nombre de la pieza], [precio] | 5 | actuar | — |
| 7 · Galería de colecciones | Tarjeta del punto: CTA | Ver la pieza | 12 | actuar | — |
| 7 · Galería de colecciones | Lista bajo la foto (celular) | [n] piezas en esta foto | 19 | confiar | — |
| 7 · Galería de colecciones | Flechas en celular y tableta (nombre y etiqueta) | Ver colecciones anteriores · Ver colecciones siguientes | 55 | actuar | — |
| 7 · Galería de colecciones | La mesa que recibe | Vajillas, cristalería y centros de mesa que funcionan juntos, para cuando llega visita. | 87 | desear | — |
| 7 · Galería de colecciones | CTA | Ver La mesa que recibe | 22 | actuar | — |
| 7 · Galería de colecciones | Primer hogar | Pocas piezas que combinan, para empezar una casa sin comprarlo todo de una vez. | 79 | desear | — |
| 7 · Galería de colecciones | CTA | Ver Primer hogar | 16 | actuar | — |
| 7 · Galería de colecciones | Regalos que se guardan | Para bodas, inauguraciones y fechas especiales, con medidas y material a la vista. | 82 | desear | — |
| 7 · Galería de colecciones | CTA | Ver regalos | 11 | actuar | — |
| 7 · Galería de colecciones | Piezas protagonistas | Las piezas de mayor presencia, las que se ven al entrar a una sala. | 67 | desear | — |
| 7 · Galería de colecciones | CTA | Ver las protagonistas | 21 | actuar | — |
| 8 · Nosotros | H2 | Cómo contamos cada pieza | 24 | confiar | — |
| 8 · Nosotros | Apoyo | Separamos lo que se puede comprobar, nuestra lectura del diseño y un lugar posible en su casa. | 94 | confiar | — |
| 8 · Nosotros | Hecho | Material, medidas y origen. | 27 | confiar | — |
| 8 · Nosotros | Diseño | Nuestra lectura de su forma y su estilo. | 40 | confiar | — |
| 8 · Nosotros | Historia | Un lugar posible para ella en su casa. | 38 | desear | — |
| 8 · Nosotros | Texto de marca | [TEXTO PENDIENTE en la voz de Paula Heredia] | 0 | confiar | — |
| 8 · Nosotros | CTA | Conocer la marca | 16 | confiar | — |
| 9 · Estantería | H2 | Piezas de la selección | 22 | desear | — |
| 9 · Estantería | Apoyo | Mírela de cerca, póngala en su carrito y recíbala en su ciudad. | 63 | actuar | — |
| 9 · Estantería | Enlace | Ver toda la selección | 21 | actuar | — |
| 9 · Estantería | Botón de cada pieza | Agregar al carrito | 18 | actuar | — |
| 9 · Estantería | Botón tras agregar (1,3 s) | Agregada | 8 | confiar | — |
| 9 · Estantería | Aviso tras agregar | Agregó [pieza]. [n] piezas en el carrito. Ya casi lo tiene: agregue algo más por [$] y el envío le sale gratis. | 98 | actuar | — |
| 9 · Estantería | Enlace del aviso | Ver el carrito | 14 | actuar | — |
| 9 · Estantería | Debajo de la repisa | Envío gratis desde $150.000 [POR CONFIRMAR: cobertura] | 27 | actuar | — |
| 10 · Materiales | H2 | Calidad que se ve de cerca | 26 | desear | — |
| 10 · Materiales | Apoyo | Mire de cerca el esmalte, el vidrio soplado y las facetas del cristal antes de elegir. | 86 | desear | — |
| 10 · Materiales | Nota | El material exacto de cada pieza está en su ficha. | 50 | confiar | — |
| 10 · Materiales | Porcelana | Esmalte liso, de brillo suave. [POR CONFIRMAR con las piezas reales] | 30 | desear | — |
| 10 · Materiales | CTA | Ver piezas de porcelana | 23 | actuar | — |
| 10 · Materiales | Cerámica | Más gruesa, con una textura que se siente al tacto. | 51 | desear | — |
| 10 · Materiales | CTA | Ver piezas de cerámica | 22 | actuar | — |
| 10 · Materiales | Vidrio | Soplado y liso, transparente o en ámbar, como los jarrones. | 59 | desear | — |
| 10 · Materiales | CTA | Ver piezas de vidrio | 20 | actuar | — |
| 10 · Materiales | Cristal | Tallado en facetas que reparten la luz, como las copas. | 55 | desear | — |
| 10 · Materiales | CTA | Ver cristalería | 15 | actuar | — |
| 11 · Historias | H2 | Historias | 9 | desear | — |
| 11 · Historias | Apoyo | Guías para poner la mesa, empezar una casa y conocer de dónde viene cada forma. | 79 | desear | — |
| 11 · Historias | Guía 1 | Costumbres · El pesebre en casa [GUÍA PENDIENTE] | 31 | desear | — |
| 11 · Historias | Guía 2 | Costumbres · Cómo poner la mesa para recibir [GUÍA PENDIENTE] | 44 | desear | — |
| 11 · Historias | Guía 3 | Origen · La forma del ánfora en el jarrón de hoy [GUÍA PENDIENTE] | 48 | desear | — |
| 11 · Historias | Guía 4 | Por comenzar · El primer jarrón de una casa [GUÍA PENDIENTE] | 43 | desear | — |
| 11 · Historias | Enlace de cada guía | Leer la guía | 12 | actuar | — |
| 11 · Historias | CTA | Ver todas las guías de diseño | 29 | actuar | — |
| 12 · Antes de comprar | H2 | Antes de comprar | 16 | confiar | — |
| 12 · Antes de comprar | Envíos a todo el país | El costo y el tiempo se calculan con su ciudad antes de pagar. Gratis desde $150.000 [POR CONFIRMAR: cobertura] | 84 | confiar | — |
| 12 · Antes de comprar | Embalaje para piezas frágiles | En caja, con papel de seda y protección. [POR CONFIRMAR] | 40 | confiar | — |
| 12 · Antes de comprar | Pago sin crear cuenta | Tarjeta, PSE, Nequi y Daviplata. [POR CONFIRMAR: pasarela] | 32 | confiar | — |
| 12 · Antes de comprar | Cambios y garantía | Las condiciones están a la vista antes de pagar. [POR CONFIRMAR: plazo de cambios] | 48 | confiar | — |
| 12 · Antes de comprar | Enlace | Ver cambios y garantía | 22 | confiar | — |
| 12 · Antes de comprar | Si llega rota | Le reponemos la pieza o se la cambiamos por otra. | 49 | confiar | — |
| 12 · Antes de comprar | Enlace | Reportar una pieza rota | 23 | confiar | — |
| 12 · Antes de comprar | Atención por WhatsApp | Escribirnos por WhatsApp [POR CONFIRMAR: horario] | 24 | confiar | — |
| 12 · Antes de comprar | Subtítulo | Preguntas frecuentes | 20 | confiar | — |
| 12 · Antes de comprar | Pregunta 1 (viene de la antigua sección 8) | ¿Será como en la foto? | 22 | confiar | — |
| 12 · Antes de comprar | Respuesta 1 | Cada ficha trae medidas, material, origen y fotos de la pieza en una casa. | 74 | confiar | — |
| 12 · Antes de comprar | CTA | Ver todas las preguntas | 23 | confiar | — |
| 13 · Por mayor | H2 | ¿Compra para un negocio? | 24 | actuar | — |
| 13 · Por mayor | Apoyo | Cotizamos por volumen y le respondemos por WhatsApp. | 52 | actuar | — |
| 13 · Por mayor | CTA | Solicitar cotización por mayor | 30 | actuar | — |
| 13 · Por mayor | CTA secundario | Escribirnos por WhatsApp | 24 | actuar | — |
| 14 · Cierre | Antetítulo | Tienda en línea | 15 | atrapar | — |
| 14 · Cierre | Firma del manual de marca (sobre el título; estaba en la 2b hasta el 14/12/2026) | Hay objetos que no solo decoran. Cuentan historias. | 51 | confiar | — |
| 14 · Cierre | H2 | Recorra la tienda, pieza por pieza | 34 | actuar | — |
| 14 · Cierre | Apoyo (palabras de búsqueda) | Porcelanas, jarrones, vajillas, flores artificiales y lámparas para decorar su casa, con envío a todo Colombia. | 111 | desear | — |
| 14 · Cierre | Botón grande | Ver todos los artículos | 23 | actuar | — |
| Página nueva · Todos los artículos | H1 | Todos los artículos | 19 | actuar | — |
| Página nueva · Todos los artículos | Introducción | Porcelanas, jarrones, vajillas, flores artificiales, esculturas y lámparas para decorar su casa, con envío a todo Colombia. En cada pieza encuentra el material, las medidas y el origen. | 185 | confiar | — |
| Página nueva · Todos los artículos | Descripción para buscadores | Decoración para el hogar en línea: porcelanas, jarrones, vajillas, flores artificiales, esculturas y lámparas. Envíos a todo Colombia. | 134 | atrapar | — |
| Página nueva · Precios especiales (descuentos.html) | H1 | Precios especiales | 18 | actuar | — |
| Página nueva · Precios especiales (descuentos.html) | Introducción | Piezas con el precio rebajado. Al lado de cada precio está el anterior, para que vea cuánto ahorra. [POR CONFIRMAR: fechas y condiciones de cada precio especial] | 99 | confiar | — |
| Página nueva · Precios especiales (descuentos.html) | Pregunta 1 | ¿El precio anterior es real? Sí. Es el precio al que se vendió la pieza antes de la rebaja. [POR CONFIRMAR: regla del precio anterior] | 91 | confiar | — |
| Página nueva · Precios especiales (descuentos.html) | Descripción para buscadores | Piezas de decoración con precio especial, con el precio anterior a la vista. Envíos a todo Colombia. | 100 | atrapar | — |
| Página nueva · Lo nuevo | Introducción | Las piezas que acaban de llegar a la tienda, de la más reciente a la más antigua. [POR CONFIRMAR: cada cuánto llegan piezas nuevas y por cuánto tiempo una pieza se muestra aquí] | 81 | desear | — |
| Página nueva · Lo nuevo | Pregunta 1 | ¿Cada cuánto llegan piezas nuevas? [POR CONFIRMAR] | 34 | confiar | — |
| Página nueva · Lo nuevo | Descripción para buscadores | Piezas de decoración recién llegadas: porcelanas, jarrones, centros de mesa y vajilla. Envíos a todo Colombia. | 110 | atrapar | — |
| Pie · Boletín | H2 | Precios especiales solo para suscriptores | 41 | desear | — |
| Pie · Boletín | Apoyo | Y le avisamos cuando lleguen piezas nuevas. | 43 | confiar | — |
| Pie · Boletín | Etiqueta del correo | Correo electrónico | 18 | actuar | — |
| Pie · Boletín | Etiqueta del celular | Celular para WhatsApp | 21 | actuar | — |
| Pie · Boletín | Casilla de novedades por correo (sin marcar) | Quiero recibir novedades y ofertas de Historias que Habitan por correo. Puedo retirarme con el enlace de cada mensaje. | 118 | confiar | — |
| Pie · Boletín | Casilla de novedades por WhatsApp (sin marcar) | Quiero recibir novedades y ofertas de Historias que Habitan por WhatsApp. Puedo responder «No quiero recibir novedades». | 120 | confiar | — |
| Pie · Boletín | Botón | Quiero los precios especiales | 29 | actuar | — |
| Pie · Boletín | Letra chica | Puede darse de baja cuando quiera. | 34 | confiar | — |
| Pie · Boletín | Confirmación | Listo, ya le llegarán los precios especiales. Le escribiremos a [correo] y por WhatsApp al [celular]. | 84 | confiar | — |
| Pie · Boletín | Paso 2 · Invitación | Si quiere, cuéntenos un poco más | 32 | desear | — |
| Pie · Boletín | Paso 2 · Botones | Guardar / Seguir mirando | 24 | actuar | — |
| Pie · Boletín | Error: correo | Revise el correo: le falta la @ o el dominio. | 45 | confiar | — |
| Pie · Boletín | Error: casilla | Para avisarle, marque la casilla de autorización. | 49 | confiar | — |
| Pie · Por mayor | Enlace | Solicitar cotización por mayor | 30 | actuar | — |
| Microcopy | Buscador: sugerencias | Jarrones · Copas · Centros de mesa · Regalos de boda · Lámparas | 63 | actuar | — |
| Microcopy | Buscador: sin resultados | No encontramos «{término}». Pruebe con «jarrón», «copa» o «lámpara», o escríbanos por WhatsApp. | 95 | confiar | — |
| Microcopy | Carrito vacío | Su carrito está vacío. Empiece por las piezas de la selección. | 62 | actuar | — |
| Microcopy | Carrito vacío: CTA | Ver la selección | 16 | actuar | — |
| Microcopy | Pieza agregada (anuncio) | Pieza agregada al carrito. {n} en total. | 40 | confiar | — |
| Cargas | Rejilla de piezas (> 1 s) | Cargando piezas… | 16 | confiar | — |
| Cargas | Colección La mesa que recibe (> 1 s) | Preparando su mesa… | 19 | confiar | — |
| Cargas | Giro de la escultura (> 1 s) | Preparando la escultura… | 24 | confiar | — |
| Cargas | Búsqueda (> 1 s) | Buscando piezas… | 16 | confiar | — |

**Ritmo:** solo el hero tiene movimiento fuerte. Las secciones de imagen (1, 3, 6, 7, 8, 10, 11 y 14) se alternan con secciones claras de producto o texto. La 2 y la 3 van seguidas y comparten la forma de arco, pero la 3 lleva una foto de fondo en cada arco, así que no se repiten: la 2 es por tipo de objeto y la 3 por intención (ideas, buscar, regalo, precios especiales).

**Lo nuevo (3).** En escritorio, una foto grande a la izquierda con el botón «Lo quiero todo» (lleva a `lo-nuevo.html`) y, a la derecha, las 4 piezas más recientes en una cuadrícula de 2 × 2, con su nombre y su precio. La foto toma el alto de la cuadrícula. En celular, la foto va arriba y las piezas debajo. Solo muestra piezas que llegaron de verdad; oferta y «Quedan pocas» salen del catálogo, igual que en la tienda.

**Galería de colecciones (7).** Una foto por colección, con un punto sobre cada pieza que abre su tarjeta (nombre, material, precio y «Ver la pieza»). Es el diseño de image-gallery: en escritorio la colección se abre al pasar el cursor, al llegar con el teclado o al tocarla, y no se cierra mientras haya una tarjeta abierta. En celular las fotos pasan de lado, con flechas debajo, y cada una lleva debajo la lista de sus piezas. En Shopify es una sección del tema con un bloque por colección y un bloque por punto.

**Testimonios (4).** Tarjetas quietas en una fila, sin el cargo de la persona. Se pasan con las flechas «Ver reseñas anteriores» y «Ver reseñas siguientes» o deslizando; nada pasa solo (decisión D1). Cada reseña enlaza a la pieza que se compró.

**¿Qué lo trae hoy? (6).** Cada arco lleva una foto que lo llena por completo y el texto va abajo, sobre un degradado oscuro: antetítulo, título, una línea y un botón píldora con flecha. Título y línea tienen alto fijo de dos renglones, así los cuatro arcos quedan alineados. Fotos por producir: una sala con piezas de la tienda, una repisa con piezas, un regalo abierto con una figura y tres piezas distintas sobre una mesa.

**Cierre (14): SEO e incentivo.** Antes invitaba a los regalos de Navidad; ahora invita a recorrer toda la tienda y no cambia con la temporada (la temporada vive en la 6).
- *SEO:* el H2 y la línea de apoyo nombran lo que la gente busca (porcelanas, jarrones, vajillas, flores artificiales, lámparas, decorar la casa, Colombia) en una frase natural, sin repetir palabras. El enlace dice adónde va («Ver todos los artículos») y siempre apunta a `/tienda`, la página comercial principal; el hero y la cabecera apuntan al mismo lugar, así esa señal se refuerza. En producción la foto de las repisas va como `<img>` con texto alternativo, carga diferida y medidas fijas.
- *Incentivo:* «Recorra la tienda, pieza por pieza» invita a mirar sin presión, como en una tienda física. Las repisas llenas muestran surtido. Hay una sola acción grande, con el mismo texto del hero. Desde el 07/12/2026 no lleva frases de confianza debajo: envío, embalaje y compra sin cuenta se dicen una sola vez, en «Antes de comprar» (12). Sin urgencia ni escasez.
- *Si se confirma:* «Más de [N] piezas» en el antetítulo (la cifra concreta convence más) y el envío gratis desde $150.000, solo con datos reales.

**Estantería (9).** Cada pieza tiene «Agregar al carrito». Al agregar, el aviso dice cuánto falta para el envío gratis, con el monto real del carrito.

**Si el inicio queda muy largo, se quitan en este orden:** 11 (Historias) y 10. Las secciones 1, 2, 3, 5, 7, 8, 9, 12 y 14 no se tocan.

## 6. Piezas destacadas: nombre y una línea

Se usan los nombres del catálogo, que dicen qué es cada pieza. El prompt sugiere nombres evocadores («Jarrón Aurora»), pero inventarlos es decisión del negocio. Si se quieren, la regla sería «nombre + descripción» («Jarrón [nombre], de cerámica blanca con asas») para no perder la búsqueda. Los materiales se confirman con cada ficha.

| Pieza | Línea de material o uso |
|---|---|
| Escultura curva blanca | Cerámica, para la mesa de centro o una repisa |
| Jarrón de cerámica blanca con asas | Cerámica, para la consola o el centro del comedor |
| Lámpara de mesa con base de cerámica | Tres tonos de luz, para la mesa de noche |
| Juego de 6 copas de vino | Vidrio, para la mesa de domingo |
| Recipiente pequeño de cerámica | Cerámica, para la mesa o la entrada |
| Vajilla de 16 piezas blanca | Porcelana, para la mesa de todos los días |
| Ramo de flores rosa y champaña | Flores artificiales, para un jarrón de la entrada |

## 7. Preguntas frecuentes del inicio

Salen de `preguntas.html`; la sección 12 muestra cinco desplegables y enlaza al resto. La primera, «¿Será como en la foto?», venía de la columna «Lo que se pregunta antes de comprar», que salió de la 8 el 07/12/2026 para dejar un solo bloque de garantías. Van en HTML real, con marcado FAQPage solo cuando las respuestas estén confirmadas.

1. **¿Será como en la foto?** Cada ficha trae medidas, material, origen y fotos de la pieza en una casa.
2. **¿Hacen envíos fuera de Bogotá?** Sí. Enviamos a todo el país. El costo y el tiempo se calculan con su ciudad antes de pagar.
3. **¿Desde qué valor el envío es gratis?** Desde $150.000 [POR CONFIRMAR: ciudades]. Por debajo, el costo aparece en el carrito antes de pagar.
4. **¿Cómo llegan embaladas las piezas frágiles?** En caja, con papel de seda y protección [POR CONFIRMAR: materiales del embalaje].
5. **¿Qué pasa si una pieza llega rota?** Le reponemos la pieza o se la cambiamos por otra. Repórtela con fotos en «Reportar una pieza rota» [POR CONFIRMAR: plazo].
6. **¿Puedo cambiar una pieza?** Sí, con las condiciones de «Cambios, garantía y retracto», que están a la vista antes de pagar [POR CONFIRMAR: plazo y estado de la pieza]. El inicio no fija días: el plazo lo define la página legal.
7. **¿Qué medios de pago reciben?** Tarjeta, PSE, Nequi y Daviplata [POR CONFIRMAR: pasarela]. Puede comprar sin crear una cuenta.
8. **¿Cómo cuido la porcelana y el cristal?** [POR CONFIRMAR: indicaciones de cuidado por material, por ejemplo si van o no al lavavajillas].

## 8. Lo que no se escribió y qué lo desbloquea

| Texto que falta | Por qué no se escribió | Qué lo desbloquea |
|---|---|---|
| «Más vendidos» | No hay datos de ventas | Informe de ventas por pieza |
| «Con precio con IVA y la ficha completa a un toque» | Es cierto, pero no empuja la compra; el negocio lo quitó | — (el IVA sigue incluido en cada precio) |
| Cifras de clientes o satisfacción | No hay datos | Una encuesta real con su fecha y su muestra |
| «Si llega rota, se la reponemos sin costo» | La política no tiene plazo ni condiciones | Política escrita de piezas rotas |
| Tiempos de entrega («llega en 2 días») | No hay acuerdo con transportadora | Tiempos por ciudad de la transportadora |
| «Hecho a mano», «soplado», «pintado a mano» | No está en las fichas; además «artesanal» está prohibido | Ficha del proveedor por pieza |
| Reseñas reales de la sección 5 | No hay reseñas; las del prototipo son de ejemplo | Reseñas reales con permiso de publicar y respuesta de la tienda a las de 3 estrellas o menos |
| «Llega antes del 24 de diciembre» | Se puede pedir cualquier día y el tiempo depende de la ciudad | Tiempos por ciudad de la transportadora, mostrados antes de pagar |

## 9. Revisión automática del copy deck

196 textos revisados con un guion: límite de palabras por tipo, palabras prohibidas del manual (incluidas las de la lista ampliada), CTA genéricos («Ver más», «Enviar», «OK»), tuteo y rayas en textos cortos.

Sin avisos: ningún texto pasa su límite de palabras, no aparece ninguna palabra prohibida, no hay CTA genéricos, tuteo ni rayas en textos cortos.

Excepciones aprobadas:
- 2b · Escena «domingos en familia» (entre 2 y 3) / Frase 1 (con la visita: las señoras toman tinto; palabras del negocio, 15/12/2026): «quieres» en «tú», pedido por el negocio el 15/12/2026 («cambia quiere por quieres»); el resto de la tienda va en «usted»

Revisado a mano: «Exclusivo» solo como sello visual y nunca en textos, el origen solo en la ficha técnica y el tratamiento de usted.

## 10. Lo que sigue

Con este orden aprobado: confirmar la plataforma (la recomendación es Shopify con un tema propio), luego dirección de arte y lista de tomas, empezando por las 24 fotos de la escultura girando y las fotos de detalle de los materiales.
