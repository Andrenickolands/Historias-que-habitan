"""Genera docs/copy-deck-home.md desde copy_deck_home_plantilla.md, con conteo de caracteres y revisión automática.
Uso: python herramientas/copy_deck_home.py docs/copy-deck-home.md herramientas/copy_deck_home_plantilla.md"""
import io, re, sys
from sitio import ENVIO_GRATIS, pesos
GRATIS = pesos(ENVIO_GRATIS)   # monto del envío gratis: herramientas/sitio.py

SALIDA = sys.argv[1]

# Límite de palabras por tipo de elemento (del prompt v3)
LIM = {'h1': 8, 'sub': 20, 'apoyo': 25, 'confianza': 5, 'cat': 6, 'paso': 12}

# (sección, elemento, copy, intención, variante, tipo de límite o None). Orden del inicio: versión 6, 07/12/2026
D = [
    ('Global · Anuncio y cabecera', 'Barra de anuncio', 'Envío gratis en pedidos desde ' + GRATIS + ' [POR CONFIRMAR: cobertura]', 'actuar', 'A', None),
    ('Global · Anuncio y cabecera', 'Barra de anuncio (si no hay envío gratis)', 'Enviamos a todo el país, con embalaje para piezas frágiles', 'confiar', 'B', None),
    ('Global · Anuncio y cabecera', 'Buscador: etiqueta', 'Buscar en la tienda', 'actuar', '', None),
    ('Global · Anuncio y cabecera', 'Buscador: texto de ejemplo', 'Buscar jarrones, copas, lámparas…', 'actuar', '', None),
    ('Global · Modal de bienvenida (variante D)', 'H2', 'Precios especiales solo para suscriptores', 'atrapar', '', None),
    ('Global · Modal de bienvenida (variante D)', 'Línea', 'Y te avisamos cuando lleguen piezas nuevas.', 'desear', '', 'apoyo'),
    ('Global · Modal de bienvenida (variante D)', 'Etiqueta del celular', 'Celular para WhatsApp', 'confiar', '', None),
    ('Global · Modal de bienvenida (variante D)', 'Casilla de novedades por correo (sin marcar)', 'Quiero recibir novedades y ofertas de Historias que Habitan por correo. Puedo retirarme con el enlace de cada mensaje.', 'confiar', '', None),
    ('Global · Modal de bienvenida (variante D)', 'Casilla de novedades por WhatsApp (sin marcar)', 'Quiero recibir novedades y ofertas de Historias que Habitan por WhatsApp. Puedo responder «No quiero recibir novedades».', 'confiar', '', None),
    ('Global · Modal de bienvenida (variante D)', 'Botón principal', 'Quiero los precios especiales', 'actuar', '', None),
    ('Global · Modal de bienvenida (variante D)', 'Botón secundario (grande, con borde)', 'Ahora no', 'actuar', '', None),
    ('Global · Modal de bienvenida (variante D)', 'Letra chica', 'Puedes darte de baja cuando quieras.', 'confiar', '', None),
    ('Global · Modal de bienvenida (variante D)', 'Confirmación', 'Listo, ya te llegarán los precios especiales. Te escribiremos a [correo] y por WhatsApp al [celular].', 'confiar', '', None),
    ('Global · Modal de bienvenida (variante D)', 'Paso 2 · Invitación', 'Si quieres, cuéntanos un poco más', 'desear', '', 'apoyo'),
    ('Global · Modal de bienvenida (variante D)', 'Paso 2 · Ayuda de la empresa (opcional)', 'Si compras para un negocio, así te contamos también los precios al por mayor.', 'confiar', '', 'apoyo'),
    ('Global · Modal de bienvenida (variante D)', 'Paso 2 · Botones', 'Guardar / Seguir mirando', 'actuar', '', None),

    ('1 · Portada (video de la mesa puesta)', 'H1', 'Decoración y regalos para el hogar', 'atrapar', 'A (elegida por el negocio, 13/12/2026)', 'h1'),
    ('1 · Portada (video de la mesa puesta)', 'H1', 'Sepa cómo es la pieza antes de comprarla', 'confiar', 'B (prueba)', 'h1'),
    ('1 · Portada (video de la mesa puesta)', 'Subtítulo', 'Descubre vajillas, juegos de té, copas, jarrones y flores artificiales. Cada pieza le da vida e identidad a tu hogar.', 'desear', 'A y B', 'sub'),
    ('1 · Portada (video de la mesa puesta)', 'CTA principal (lleva a la tienda)', 'Quiero ver cosas para el hogar', 'actuar', '', None),
    ('1 · Portada (video de la mesa puesta)', 'Nombre accesible de la foto', 'Una mujer con delantal de lino pone la mesa: servilleta con servilletero dorado sobre un plato de porcelana con filo dorado, copa de cristal tallado y florero de cristal con tulipanes blancos', 'confiar', '', None),
    ('2b · Escena «domingos en familia» (entre 2 y 3)', 'H2 (texto del negocio, 14/12/2026)', 'Descubre esas cosas que acompañan los domingos en familia', 'atrapar', '', None),
    ('2b · Escena «domingos en familia» (entre 2 y 3)', 'Frase 1 (con la visita: las señoras toman tinto; palabras del negocio, 15/12/2026)', 'La vajilla bonita se alista para consentir a los que más quieres.', 'desear', '', 'apoyo'),   # antes «La vajilla bonita sale de la vitrina para consentir a los que más quiere.»; y antes «La sala se arregla antes de que suene el timbre.»
    ('2b · Escena «domingos en familia» (entre 2 y 3)', 'Frase 2 (mientras la mano sirve el pocillo; palabras del negocio, 15/12/2026)', 'El tinto se prepara con calma y se sirve con cariño.', 'desear', '', 'apoyo'),   # antes «El tinto se prepara con calma y se sirve en los pocillos buenos.»; y antes «Los pocillos buenos salen cuando llega la visita.»
    ('2b · Escena «domingos en familia» (entre 2 y 3)', 'Frase 3 (con el pocillo ya en la mesa; palabras del negocio, 15/12/2026)', 'E Historias junto contigo crean el ambiente para tu hogar.', 'confiar', '', 'apoyo'),   # antes «Historias junto con usted crean el ambiente para su hogar.», «Historias y usted crean el ambiente de su hogar.» y «Con usted, Historias que Habitan crea el ambiente de su hogar.»
    ('2b · Escena «domingos en familia» (entre 2 y 3)', 'Nombre accesible de la foto', 'Tres señoras toman tinto en pocillos con borde de flores, en una sala con luz de tarde: dos ríen en el sofá, la tercera las escucha desde la poltrona y al fondo hay un ánfora con flores crema y durazno', 'confiar', '', None),

    ('2 · Categorías por tipo (arcos)', 'H2', 'Elige por tipo de pieza', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Apoyo', 'En cada una puedes buscar por material, color y tamaño.', 'confiar', '', 'apoyo'),
    ('2 · Categorías por tipo (arcos)', 'Porcelanas y figuras: línea', 'Figuras y piezas para la repisa', 'desear', '', 'cat'),
    ('2 · Categorías por tipo (arcos)', 'Porcelanas y figuras: CTA', 'Ver porcelanas', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Jarrones y recipientes: línea', 'Para flores, ramas o solos', 'desear', '', 'cat'),
    ('2 · Categorías por tipo (arcos)', 'Jarrones y recipientes: CTA', 'Ver jarrones', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Flores artificiales: línea', 'Ramos que no se marchitan', 'desear', '', 'cat'),
    ('2 · Categorías por tipo (arcos)', 'Flores artificiales: CTA', 'Ver flores', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Mesa: línea', 'Vajillas, copas y accesorios para servir', 'desear', '', 'cat'),
    ('2 · Categorías por tipo (arcos)', 'Mesa: CTA', 'Ver la mesa', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Centros de mesa: línea', 'Para el centro del comedor', 'desear', '', 'cat'),
    ('2 · Categorías por tipo (arcos)', 'Centros de mesa: CTA', 'Ver centros de mesa', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Esculturas pequeñas: línea', 'Formas para la mesa de centro', 'desear', '', 'cat'),
    ('2 · Categorías por tipo (arcos)', 'Esculturas pequeñas: CTA', 'Ver esculturas', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Decoraciones del hogar: línea', 'Relojes y objetos para cada rincón', 'desear', '', 'cat'),
    ('2 · Categorías por tipo (arcos)', 'Decoraciones del hogar: CTA', 'Ver decoración', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Candelabros y portavelas: línea', 'Luz para la mesa y repisas', 'desear', '', 'cat'),
    ('2 · Categorías por tipo (arcos)', 'Candelabros y portavelas: CTA', 'Ver candelabros', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Navidad y pesebres: línea', 'Pesebres, faroles y bolas de nieve', 'desear', '', 'cat'),
    ('2 · Categorías por tipo (arcos)', 'Navidad y pesebres: CTA', 'Ver Navidad', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Bolsos y sombrillas: línea', 'Para llevar todos los días', 'desear', '', 'cat'),
    ('2 · Categorías por tipo (arcos)', 'Bolsos y sombrillas: CTA', 'Ver bolsos y sombrillas', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Botón al pie (centrado, lleva a la tienda)', 'Ver todos los artículos', 'actuar', '', None),
    ('2 · Categorías por tipo (arcos)', 'Flechas en celular y tableta (nombre y etiqueta)', 'Ver categorías anteriores · Ver categorías siguientes', 'actuar', '', None),

    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'H2', '¿Qué te trae hoy?', 'actuar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Apoyo', 'Elige por dónde empezar.', 'actuar', '', 'apoyo'),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: antetítulo', 'Inspiración', 'atrapar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: título', 'Busco ideas para mi casa', 'atrapar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: línea', 'Sala, comedor, alcoba o entrada', 'confiar', '', 'apoyo'),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: CTA', 'Ver ideas por espacio', 'actuar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: antetítulo', 'Búsqueda', 'atrapar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: título', 'Ya sé qué pieza quiero', 'atrapar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: línea', 'Búscala por su nombre', 'confiar', '', 'apoyo'),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: CTA', 'Buscar una pieza', 'actuar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: antetítulo', 'Regalos', 'atrapar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: título', 'Busco un regalo', 'atrapar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: línea', 'Por ocasión o por presupuesto', 'confiar', '', 'apoyo'),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: CTA', 'Ver regalos', 'actuar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: antetítulo', 'Precios especiales', 'atrapar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: título', 'Busco precios especiales', 'atrapar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: línea', 'Piezas rebajadas, con el precio anterior a la vista', 'confiar', '', 'apoyo'),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Arco: CTA', 'Ver precios especiales', 'actuar', '', None),
    ('3 · ¿Qué te trae hoy? (arcos con foto)', 'Flechas en celular y tableta (nombre y etiqueta)', 'Ver opciones anteriores · Ver opciones siguientes', 'actuar', '', None),

    ('4 · Lo nuevo', 'H2', 'Lo nuevo', 'desear', '', None),
    ('4 · Lo nuevo', 'Apoyo', 'Las piezas que acaban de llegar a la tienda. [POR CONFIRMAR: cada cuánto llegan piezas nuevas]', 'desear', '', 'apoyo'),
    ('4 · Lo nuevo', 'Botón sobre la foto (lleva a Lo nuevo)', 'Lo quiero todo', 'actuar', '', None),
    ('4 · Lo nuevo', 'Tarjeta de cada pieza (4, las más recientes)', '[Nombre de la pieza] · [Precio]. Oferta y «Quedan pocas» salen del catálogo', 'desear', '', None),

    ('5 · Testimonios', 'H2', 'Lo que dicen quienes ya compraron', 'confiar', '', None),
    ('5 · Testimonios', 'Apoyo', 'Una muestra de lo que dicen quienes ya compraron. En la ficha de cada pieza están todas sus reseñas. [POR CONFIRMAR: política de reseñas]', 'confiar', '', 'apoyo'),
    ('5 · Testimonios', 'Flechas (nombre y etiqueta)', 'Ver reseñas anteriores · Ver reseñas siguientes', 'confiar', '', None),
    ('5 · Testimonios', 'Aviso del prototipo', '[Reseñas de ejemplo para el diseño. Esta sección se publica solo con reseñas reales y con permiso de quien las escribe.]', 'confiar', '', None),
    ('5 · Testimonios', 'Reseña de ejemplo · 5 estrellas', 'Llegó entera y bien empacada. Pedí el jarrón con asas para Medellín. Venía en caja, con papel de seda, y es igual al de la foto.', 'confiar', '', None),
    ('5 · Testimonios', 'Reseña de ejemplo · 5 estrellas', 'La mesa quedó lista para la visita. Compré la vajilla blanca y las copas. Combinan entre sí y no tuve que buscar nada más.', 'desear', '', None),
    ('5 · Testimonios', 'Reseña de ejemplo · 3 estrellas', 'Una copa llegó despicada. La caja venía golpeada y una de las seis copas tenía el borde despicado. Me la cambiaron, pero tardó más de lo que esperaba.', 'confiar', '', None),
    ('5 · Testimonios', 'Respuesta de la tienda (reseñas de 3 o menos)', '[RESPUESTA REAL PENDIENTE]', 'confiar', '', None),
    ('5 · Testimonios', 'Regla', 'En el inicio, solo reseñas de 3 estrellas o más. Las de 1 y 2 siguen en la ficha de cada pieza.', 'confiar', '', None),
    ('5 · Testimonios', 'Reseña de ejemplo · 4 estrellas', 'Bonita, más pequeña de lo que imaginé. La escultura es preciosa, pero la imaginaba más grande. Las medidas estaban en la ficha; debí mirarlas mejor.', 'confiar', '', None),
    ('5 · Testimonios', 'Reseña de ejemplo · 5 estrellas', 'Llegó bien hasta Pereira. La mandé directo a la casa de mi mamá como regalo de Navidad y le llegó bien embalada.', 'confiar', '', None),
    ('5 · Testimonios', 'Reseña de ejemplo · 5 estrellas', 'Nadie cree que sean de tela. Llevo meses con el ramo en la entrada y sigue igual. Todos preguntan si son naturales.', 'desear', '', None),
    ('5 · Testimonios', 'Firma de cada reseña', '[Nombre e inicial del apellido] · [ciudad] · [pieza, con enlace a su ficha]', 'confiar', '', None),

    ('6 · Temporada', 'Antetítulo', 'Temporada de Navidad', 'atrapar', '', None),
    ('6 · Temporada', 'H2', 'Regalos que se guardan, para esta Navidad', 'atrapar', '', None),
    ('6 · Temporada', 'Apoyo', 'Porcelanas, cristalería y figuras para regalar, embaladas para viajar. Envíos a todo el país.', 'desear', '', 'apoyo'),
    ('6 · Temporada', 'Presupuestos', 'Hasta $100.000 · De $100.000 a $250.000 · Más de $250.000', 'actuar', '', None),
    ('6 · Temporada', 'CTA', 'Encontrar un regalo', 'actuar', '', None),
    ('6 · Temporada', 'Fechas (bajo el botón)', 'Puedes pedir cualquier día. El tiempo de entrega a tu ciudad lo ves antes de pagar.', 'confiar', '', 'apoyo'),

    ('7 · Galería de colecciones', 'H2', 'Mira cada colección puesta en casa', 'desear', '', None),
    ('7 · Galería de colecciones', 'Apoyo', 'Toca una pieza de la foto para ver su precio y abrir su ficha.', 'actuar', '', 'apoyo'),
    ('7 · Galería de colecciones', 'Franja cerrada (escritorio)', '[Nombre de la colección]', 'actuar', '', None),
    ('7 · Galería de colecciones', 'Punto: nombre accesible', 'Ver [nombre de la pieza], [precio]', 'actuar', '', None),
    ('7 · Galería de colecciones', 'Tarjeta del punto: CTA', 'Ver la pieza', 'actuar', '', None),
    ('7 · Galería de colecciones', 'Lista bajo la foto (celular)', '[n] piezas en esta foto', 'confiar', '', None),
    ('7 · Galería de colecciones', 'Flechas en celular y tableta (nombre y etiqueta)', 'Ver colecciones anteriores · Ver colecciones siguientes', 'actuar', '', None),
    ('7 · Galería de colecciones', 'La mesa que recibe', 'Vajillas, cristalería y centros de mesa que funcionan juntos, para cuando llega visita.', 'desear', '', 'apoyo'),
    ('7 · Galería de colecciones', 'CTA', 'Ver La mesa que recibe', 'actuar', '', None),
    ('7 · Galería de colecciones', 'Primer hogar', 'Pocas piezas que combinan, para empezar una casa sin comprarlo todo de una vez.', 'desear', '', 'apoyo'),
    ('7 · Galería de colecciones', 'CTA', 'Ver Primer hogar', 'actuar', '', None),
    ('7 · Galería de colecciones', 'Regalos que se guardan', 'Para bodas, inauguraciones y fechas especiales, con medidas y material a la vista.', 'desear', '', 'apoyo'),
    ('7 · Galería de colecciones', 'CTA', 'Ver regalos', 'actuar', '', None),
    ('7 · Galería de colecciones', 'Piezas protagonistas', 'Las piezas de mayor presencia, las que se ven al entrar a una sala.', 'desear', '', 'apoyo'),
    ('7 · Galería de colecciones', 'CTA', 'Ver las protagonistas', 'actuar', '', None),

    ('8 · Nosotros', 'H2', 'Cómo contamos cada pieza', 'confiar', '', None),
    ('8 · Nosotros', 'Apoyo', 'Separamos lo que se puede comprobar, nuestra lectura del diseño y un lugar posible en tu casa.', 'confiar', '', 'apoyo'),
    ('8 · Nosotros', 'Hecho', 'Material, medidas y origen.', 'confiar', '', None),
    ('8 · Nosotros', 'Diseño', 'Nuestra lectura de su forma y su estilo.', 'confiar', '', None),
    ('8 · Nosotros', 'Historia', 'Un lugar posible para ella en tu casa.', 'desear', '', None),
    ('8 · Nosotros', 'Texto de marca', '[TEXTO PENDIENTE en la voz de Paula Heredia]', 'confiar', '', None),
    ('8 · Nosotros', 'CTA', 'Conocer la marca', 'confiar', '', None),

    ('9 · Estantería', 'H2', 'Piezas de la selección', 'desear', '', None),
    ('9 · Estantería', 'Apoyo', 'Mírala de cerca, ponla en tu carrito y recíbala en tu ciudad.', 'actuar', '', 'apoyo'),
    ('9 · Estantería', 'Enlace', 'Ver toda la selección', 'actuar', '', None),
    ('9 · Estantería', 'Botón de cada pieza', 'Agregar al carrito', 'actuar', '', None),
    ('9 · Estantería', 'Botón tras agregar (1,3 s)', 'Agregada', 'confiar', '', None),
    ('9 · Estantería', 'Aviso tras agregar', 'Agregó [pieza]. [n] piezas en el carrito. Ya casi lo tienes: agrega algo más por [$] y el envío te sale gratis.', 'actuar', '', None),
    ('9 · Estantería', 'Enlace del aviso', 'Ver el carrito', 'actuar', '', None),
    ('9 · Estantería', 'Debajo de la repisa', 'Envío gratis desde ' + GRATIS + ' [POR CONFIRMAR: cobertura]', 'actuar', '', None),

    ('10 · Materiales', 'H2', 'Calidad que se ve de cerca', 'desear', '', None),
    ('10 · Materiales', 'Apoyo', 'Mira de cerca el esmalte, el vidrio soplado y las facetas del cristal antes de elegir.', 'desear', '', 'apoyo'),
    ('10 · Materiales', 'Nota', 'El material exacto de cada pieza está en su ficha.', 'confiar', '', None),
    ('10 · Materiales', 'Porcelana', 'Esmalte liso, de brillo suave. [POR CONFIRMAR con las piezas reales]', 'desear', '', 'apoyo'),
    ('10 · Materiales', 'CTA', 'Ver piezas de porcelana', 'actuar', '', None),
    ('10 · Materiales', 'Cerámica', 'Más gruesa, con una textura que se siente al tacto.', 'desear', '', 'apoyo'),
    ('10 · Materiales', 'CTA', 'Ver piezas de cerámica', 'actuar', '', None),
    ('10 · Materiales', 'Vidrio', 'Soplado y liso, transparente o en ámbar, como los jarrones.', 'desear', '', 'apoyo'),
    ('10 · Materiales', 'CTA', 'Ver piezas de vidrio', 'actuar', '', None),
    ('10 · Materiales', 'Cristal', 'Tallado en facetas que reparten la luz, como las copas.', 'desear', '', 'apoyo'),
    ('10 · Materiales', 'CTA', 'Ver cristalería', 'actuar', '', None),


    ('11 · Historias', 'H2', 'Historias', 'desear', '', None),
    ('11 · Historias', 'Apoyo', 'Guías para poner la mesa, empezar una casa y conocer de dónde viene cada forma.', 'desear', '', 'apoyo'),
    ('11 · Historias', 'Guía 1', 'Costumbres · El pesebre en casa [GUÍA PENDIENTE]', 'desear', '', None),
    ('11 · Historias', 'Guía 2', 'Costumbres · Cómo poner la mesa para recibir [GUÍA PENDIENTE]', 'desear', '', None),
    ('11 · Historias', 'Guía 3', 'Origen · La forma del ánfora en el jarrón de hoy [GUÍA PENDIENTE]', 'desear', '', None),
    ('11 · Historias', 'Guía 4', 'Por comenzar · El primer jarrón de una casa [GUÍA PENDIENTE]', 'desear', '', None),
    ('11 · Historias', 'Enlace de cada guía', 'Leer la guía', 'actuar', '', None),
    ('11 · Historias', 'CTA', 'Ver todas las guías de diseño', 'actuar', '', None),

    ('12 · Antes de comprar', 'H2', 'Antes de comprar', 'confiar', '', None),
    ('12 · Antes de comprar', 'Envíos a todo el país', 'El costo y el tiempo se calculan con tu ciudad antes de pagar. Gratis desde ' + GRATIS + ' [POR CONFIRMAR: cobertura]', 'confiar', '', 'apoyo'),
    ('12 · Antes de comprar', 'Embalaje para piezas frágiles', 'En caja, con papel de seda y protección. [POR CONFIRMAR]', 'confiar', '', 'apoyo'),
    ('12 · Antes de comprar', 'Pago sin crear cuenta', 'Tarjeta, PSE, Nequi y Daviplata. [POR CONFIRMAR: pasarela]', 'confiar', '', 'apoyo'),
    ('12 · Antes de comprar', 'Cambios y garantía', 'Las condiciones están a la vista antes de pagar. [POR CONFIRMAR: plazo de cambios]', 'confiar', '', 'apoyo'),
    ('12 · Antes de comprar', 'Enlace', 'Ver cambios y garantía', 'confiar', '', None),
    ('12 · Antes de comprar', 'Si llega rota', 'Escríbenos con una foto de la pieza y de la caja.', 'confiar', '', 'apoyo'),
    ('12 · Antes de comprar', 'Enlace', 'Reportar una pieza rota', 'confiar', '', None),
    ('12 · Antes de comprar', 'Atención por WhatsApp', 'Escribirnos por WhatsApp [POR CONFIRMAR: horario]', 'confiar', '', None),
    ('12 · Antes de comprar', 'Subtítulo', 'Preguntas frecuentes', 'confiar', '', None),
    ('12 · Antes de comprar', 'Pregunta 1 (viene de la antigua sección 8)', '¿Será como en la foto?', 'confiar', '', None),
    ('12 · Antes de comprar', 'Respuesta 1', 'Cada ficha trae medidas, material, origen y fotos de la pieza en una casa.', 'confiar', '', 'apoyo'),
    ('12 · Antes de comprar', 'CTA', 'Ver todas las preguntas', 'confiar', '', None),

    ('13 · Por mayor', 'H2', '¿Compras para un negocio?', 'actuar', '', None),
    ('13 · Por mayor', 'Apoyo', 'Cotizamos por volumen y te respondemos por WhatsApp.', 'actuar', '', 'apoyo'),
    ('13 · Por mayor', 'CTA', 'Solicitar cotización por mayor', 'actuar', '', None),
    ('13 · Por mayor', 'CTA secundario', 'Escribirnos por WhatsApp', 'actuar', '', None),


    ('14 · Cierre', 'Antetítulo', 'Tienda en línea', 'atrapar', '', None),
    ('14 · Cierre', 'Firma del manual de marca (sobre el título; estaba en la 2b hasta el 14/12/2026)', 'Hay objetos que no solo decoran. Cuentan historias.', 'confiar', '', None),
    ('14 · Cierre', 'H2', 'Recorre la tienda, pieza por pieza', 'actuar', '', None),
    ('14 · Cierre', 'Apoyo (palabras de búsqueda)', 'Porcelanas, jarrones, vajillas, flores artificiales y lámparas para decorar tu casa, con envío a todo Colombia.', 'desear', '', 'apoyo'),
    ('14 · Cierre', 'Botón grande', 'Ver todos los artículos', 'actuar', '', None),
    ('Página nueva · Todos los artículos', 'H1', 'Todos los artículos', 'actuar', '', None),
    ('Página nueva · Todos los artículos', 'Introducción', 'Porcelanas, jarrones, vajillas, flores artificiales, esculturas y lámparas para decorar tu casa, con envío a todo Colombia. En cada pieza encuentras el material, las medidas y el origen.', 'confiar', '', None),
    ('Página nueva · Todos los artículos', 'Descripción para buscadores', 'Decoración para el hogar en línea: porcelanas, jarrones, vajillas, flores artificiales, esculturas y lámparas. Envíos a todo Colombia.', 'atrapar', '', None),
    ('Página nueva · Precios especiales (descuentos.html)', 'H1', 'Precios especiales', 'actuar', '', None),
    ('Página nueva · Precios especiales (descuentos.html)', 'Introducción', 'Piezas con el precio rebajado. Al lado de cada precio está el anterior, para que veas cuánto ahorras. [POR CONFIRMAR: fechas y condiciones de cada precio especial]', 'confiar', '', None),
    ('Página nueva · Precios especiales (descuentos.html)', 'Pregunta 1', '¿El precio anterior es real? Sí. Es el precio al que se vendió la pieza antes de la rebaja. [POR CONFIRMAR: regla del precio anterior]', 'confiar', '', None),
    ('Página nueva · Precios especiales (descuentos.html)', 'Descripción para buscadores', 'Piezas de decoración con precio especial, con el precio anterior a la vista. Envíos a todo Colombia.', 'atrapar', '', None),
    ('Página nueva · Lo nuevo', 'Introducción', 'Las piezas que acaban de llegar a la tienda, de la más reciente a la más antigua. [POR CONFIRMAR: cada cuánto llegan piezas nuevas y por cuánto tiempo una pieza se muestra aquí]', 'desear', '', None),
    ('Página nueva · Lo nuevo', 'Pregunta 1', '¿Cada cuánto llegan piezas nuevas? [POR CONFIRMAR]', 'confiar', '', None),
    ('Página nueva · Lo nuevo', 'Descripción para buscadores', 'Piezas de decoración recién llegadas: porcelanas, jarrones, centros de mesa y vajilla. Envíos a todo Colombia.', 'atrapar', '', None),

    ('Pie · Boletín', 'H2', 'Precios especiales solo para suscriptores', 'desear', '', None),
    ('Pie · Boletín', 'Apoyo', 'Y te avisamos cuando lleguen piezas nuevas.', 'confiar', '', 'apoyo'),
    ('Pie · Boletín', 'Etiqueta del correo', 'Correo electrónico', 'actuar', '', None),
    ('Pie · Boletín', 'Etiqueta del celular', 'Celular para WhatsApp', 'actuar', '', None),
    ('Pie · Boletín', 'Casilla de novedades por correo (sin marcar)', 'Quiero recibir novedades y ofertas de Historias que Habitan por correo. Puedo retirarme con el enlace de cada mensaje.', 'confiar', '', None),
    ('Pie · Boletín', 'Casilla de novedades por WhatsApp (sin marcar)', 'Quiero recibir novedades y ofertas de Historias que Habitan por WhatsApp. Puedo responder «No quiero recibir novedades».', 'confiar', '', None),
    ('Pie · Boletín', 'Botón', 'Quiero los precios especiales', 'actuar', '', None),
    ('Pie · Boletín', 'Letra chica', 'Puedes darte de baja cuando quieras.', 'confiar', '', None),
    ('Pie · Boletín', 'Confirmación', 'Listo, ya te llegarán los precios especiales. Te escribiremos a [correo] y por WhatsApp al [celular].', 'confiar', '', None),
    ('Pie · Boletín', 'Paso 2 · Invitación', 'Si quieres, cuéntanos un poco más', 'desear', '', 'apoyo'),
    ('Pie · Boletín', 'Paso 2 · Botones', 'Guardar / Seguir mirando', 'actuar', '', None),
    ('Pie · Boletín', 'Error: correo', 'Revisa el correo: le falta la @ o el dominio.', 'confiar', '', None),
    ('Pie · Boletín', 'Error: casilla', 'Para avisarte, marca la casilla de autorización.', 'confiar', '', None),

    ('Pie · Por mayor', 'Enlace', 'Solicitar cotización por mayor', 'actuar', '', None),

    ('Microcopy', 'Buscador: sugerencias', 'Jarrones · Copas · Centros de mesa · Regalos de boda · Lámparas', 'actuar', '', None),
    ('Microcopy', 'Buscador: sin resultados', 'No encontramos «{término}». Prueba con «jarrón», «copa» o «lámpara», o escríbenos por WhatsApp.', 'confiar', '', None),
    ('Microcopy', 'Carrito vacío', 'Tu carrito está vacío. Empiece por las piezas de la selección.', 'actuar', '', None),
    ('Microcopy', 'Carrito vacío: CTA', 'Ver la selección', 'actuar', '', None),
    ('Microcopy', 'Pieza agregada (anuncio)', 'Pieza agregada al carrito. {n} en total.', 'confiar', '', None),

    ('Cargas', 'Rejilla de piezas (> 1 s)', 'Cargando piezas…', 'confiar', '', None),
    ('Cargas', 'Colección La mesa que recibe (> 1 s)', 'Preparando tu mesa…', 'confiar', '', None),
    ('Cargas', 'Giro de la escultura (> 1 s)', 'Preparando la escultura…', 'confiar', '', None),
    ('Cargas', 'Búsqueda (> 1 s)', 'Buscando piezas…', 'confiar', '', None),
]

# Palabras que el manual prohíbe en interfaz, microcopy y metadatos
PROHIBIDAS = r'\b(innovador\w*|únic[oa]s?|revolucionari\w*|sostenible\w*|lujo\w*|monopolio\w*|auténtic\w*|original\w*|históric\w*|artesanal\w*|ecológic\w*|heredad\w*|de época|asesoría personalizada|exclusiv\w*)\b'
CTA_DEBILES = r'^(Ver más|Clic aquí|Enviar|OK|Más información|Comprar ahora)$'
# La tienda tutea desde el 28/12/2026 (antes trataba de usted). Formas de usted que no se confunden con la 3.ª persona:
# «usted», imperativos («Elija», «Escríbanos»), «su» y «le» con lo de la persona («su pedido», «le avisamos») y «puede/tiene/quiere»
# al empezar una frase. «Su ficha», «su precio» o «la pieza puede…» son de la pieza y no se marcan.
USTED = (r'\b(usted|elija|agregue|escriba|descubra|consulte|ingrese|revise|seleccione|guarde|pida|pregunte|recorra|marque|busque|'
         r'pruebe|toque|baje|mire|vea|escríbanos|cuéntenos|díganos|síganos|llévela|mírela|póngala|suscríbase|regístrese|ayúdeme)\b'
         r'|\b(su|sus) (pedido|carrito|cuenta|casa|hogar|correo|celular|datos|compra|mesa|ciudad|elección|favoritos)\b'
         r'|\ble (avisamos|enviamos|llega|llegarán|escribimos|escribiremos|contamos|respondemos|reponemos)\b'
         r'|(^|[.¿!¡] )(puede|tiene|quiere|necesita|prefiere)\b')


def sin_marcas(t):
    return re.sub(r'\[[^\]]*\]', '', t).strip()


def palabras(t):
    return len([w for w in re.split(r'\s+', sin_marcas(t)) if re.search(r'\w', w)])


# Excepciones que el negocio aprobó a sabiendas; quedan listadas en la revisión, no se esconden
# (El 15/12/2026 la frase 1 de la escena 2b fue la única en tú, a pedido del negocio; desde el 28/12/2026 toda la tienda tutea.)
EXCEPCIONES = {}
filas, avisos, aprobadas = [], [], []
for sec, el, copy, intencion, var, lim in D:
    limpio = sin_marcas(copy)
    n = len(limpio)
    p = palabras(copy)
    nota = ''
    if lim and p > LIM[lim]:
        avisos.append('%s / %s: %d palabras (límite %d)' % (sec, el, p, LIM[lim]))
        nota = ' ⚠'
    if re.search(PROHIBIDAS, copy, re.I):
        if (sec, el) in EXCEPCIONES:
            aprobadas.append('%s / %s: %s' % (sec, el, EXCEPCIONES[(sec, el)]))
        else:
            avisos.append('%s / %s: palabra prohibida' % (sec, el))
    if el.startswith('CTA') and re.match(CTA_DEBILES, copy):
        avisos.append('%s / %s: CTA genérico' % (sec, el))
    if re.search(USTED, limpio.lower()):
        if (sec, el) in EXCEPCIONES:
            aprobadas.append('%s / %s: %s' % (sec, el, EXCEPCIONES[(sec, el)]))
        else:
            avisos.append('%s / %s: posible trato de usted, revisar' % (sec, el))
    if '—' in copy:
        avisos.append('%s / %s: raya en texto corto' % (sec, el))
    filas.append('| %s | %s | %s | %d%s | %s | %s |' % (sec, el, copy, n, nota, intencion, var or '—'))

TABLA = '\n'.join(['| Sección | Elemento | Copy | Caracteres | Intención | Variante A/B |',
                   '|---|---|---|---|---|---|'] + filas)
REVISION = ('Sin avisos: ningún texto pasa su límite de palabras, no aparece ninguna palabra prohibida, '
            'no hay CTA genéricos, trato de usted ni rayas en textos cortos.' if not avisos
            else '\n'.join('- ' + a for a in avisos))
if aprobadas:
    REVISION += '\n\nExcepciones aprobadas:\n' + '\n'.join('- ' + a for a in aprobadas)

plantilla = io.open(sys.argv[2], encoding='utf-8').read()
doc = plantilla.replace('{{TABLA}}', TABLA).replace('{{REVISION}}', REVISION).replace('{{N}}', str(len(D))).replace('{{ENVIO_GRATIS}}', GRATIS)
io.open(SALIDA, 'w', encoding='utf-8', newline='\n').write(doc)
print(REVISION)
print(len(D), 'filas')
