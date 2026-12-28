"""Secciones 1, 4 y 6 del inicio (prototipos/inicio.html).
1: portada (foto o video de una mesa puesta, sin efecto de scroll). 2b: «Domingos en familia», la sala con el florero al fondo;
al bajar, la cámara se acerca a la mesa y, en un plano cercano, una mano apoya un pocillo con tinto (14/12/2026; antes, la
firma de la marca sobre un bodegón por capas). Va entre «Elige por tipo de pieza» y «¿Qué te trae hoy?».
4: «¿Qué te trae hoy?» con tarjetas en arco y la pieza saliendo del arco (diseño de team-showcase, adaptado).
6: categorías por tipo en tarjetas con flechas, como en el video.
Uso: python herramientas/inicio_secciones.py prototipos
Cada bloque se reemplaza entre sus marcadores; la primera vez usa los comentarios de sección del archivo."""
import io, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reintento  # noqa: F401,E402  reintenta escrituras bloqueadas por Windows
import arte as _arte
from arte import arte
from catalogo import estado as estado_pieza, texto_pocas, texto_unidades
import sitio as _sitio   # cabecera, menú, pie con boletín y favoritos
import fotos             # fotos de ejemplo del inicio (fotos/escenas): hero por capas y materiales
_arte._n[0] = 1000  # ids propios: la galería de colecciones, en la misma página, usa pz1, pz2…

ARCHIVO = os.path.join(sys.argv[1], 'inicio.html')

# ---------- 1 · Portada y 2b · escena con scroll (13/12/2026) ----------
# Lo que se aprendió de la competencia (docs/competencia-hero.md): las marcas de porcelana y cristal abren con su pieza real en
# escena (foto o video), un título corto y una sola acción; ninguna tienda colombiana de las revisadas se mueve con el scroll.
# Por eso la portada no se mueve con el scroll y el efecto pasa a la escena 2b, entre «Elige por tipo de pieza» y
# «¿Qué te trae hoy?» (pedido del negocio, 13/12/2026).
#
# 1 · Portada: video de 12 s en bucle, sin sonido (13/12/2026, aprobado por el negocio). Sigue como plantilla el video de banco que le
# gustó al negocio (Pexels 6949594, «una persona poniendo la mesa», de Mikhail Nilov): una mujer con delantal de lino pone la servilleta
# con su servilletero dorado en el plato de porcelana con filo dorado, deja la copa de cristal tallado y acomoda tulipanes blancos
# naturales en el florero de cristal; al final la escena pasa a la sala de la misma casa, donde deja la última taza del juego de té.
# Hecho con Higgsfield (Seedance 2.0, 1080p, 144 créditos) con el video de Pexels como referencia de movimiento, el primer y el último
# cuadro hechos con Codex (Contexto/ia-inicio/p/plantilla-mesa.txt y plantilla-sala.txt) y las fotos de las piezas como referencia
# (prompt Contexto/ia-inicio/p/portada-video-2.txt). El final se funde con el comienzo para que el bucle no salte. En celular va un
# recorte 4:5 del mismo clip (no es un video vertical propio). La foto de la portada es el primer cuadro del video, para que entre sin
# salto. La versión anterior (mesa al atardecer que pasa a la sala) quedó en Contexto/ia-inicio/video-portada/v1/.
# Corre en bucle sin sonido, no arranca con «reducir movimiento» ni con ahorro de datos y se pausa fuera de la pantalla. Sin botón de
# pausa: decisión del negocio (13/12/2026), aunque WCAG 2.2.2 lo pide para lo que se mueve más de 5 s. En Shopify: sección «Portada».
PORTADA_FOTO = 'fotos/escenas/portada-mesa%s.webp'
PORTADA_VIDEO = 'videos/portada.mp4'       # escritorio, 16:9, 1920 × 1080
PORTADA_VIDEO_M = 'videos/portada-m.mp4'   # celular, 4:5, 720 × 900 (recorte del mismo clip que sigue a cada plano)

# 2b · «Domingos en familia». El 14/12/2026 reemplazó el bodegón por capas (Contexto/ia-inicio/capas/) y ese mismo día se rehízo
# dos veces. Primera versión: repetía el juego de té, la copa y el florero del video de la portada. Segunda: piezas reales del
# inventario en un comedor, con cambio de foco al ánfora del frente (capas jar-*, guardadas en Contexto/ia-inicio/capas/jardin-anterior/).
# Tercera (pedido del negocio: «mantengamos los pocillos, en una sala con la visita; el jarrón al fondo en alguna esquina; el
# efecto de scroll hazlo con otra cosa»): la sala de la visita con el cambio de luz de tarde a atardecer. No se llegó a publicar.
# Cuarta, la vigente (pedido del negocio, 14/12/2026: «debe ser en una sala, con el florero al fondo, y cuando se hace scroll hay
# una transición con una mano colocando un pocillo con tinto en una mesa, para mostrarlo en un plano cercano»; «fotos con codex
# con efecto scroll»): la sala con los pocillos Jardín de Casa (PJH-403) en la mesa de centro y, al fondo en una esquina, el
# ánfora con borde dorado (PJH-51) con el ramo crema y durazno (PJH-300-2). Al bajar, la cámara se acerca a la mesa y pasa a un
# plano cercano donde una mano baja un pocillo con tinto y lo apoya en su plato. Fotos del Drive del negocio en
# Contexto/drive-banner-2b-2026-12-14/; escenas hechas con Codex (sin créditos), prompts p/sala-escena.txt, p/sala-mano.txt,
# p/sala-cerca.txt (la misma mesa sin la mano) y p/sala-mano-verde.txt (la mano sobre verde, para recortarla); las capas las
# arma Contexto/ia-inicio/capas-sala.py. 1536 × 1024; en celular, recortes cuadrados -m (900 × 900).
HERO_FOTO = 'fotos/escenas/sala-visita%s.webp'   # la visita: es la foto quieta y la última capa (14/12/2026; antes, la sala vacía)
# Orden de apilado: la sala, que se acerca a la mesa; encima, el plano cercano (la mesa sin la mano), la sombra del pocillo y
# la mano con el pocillo. Las tres últimas se mueven juntas (el guion las pone en .bod-plano)
HERO_CAPAS = (('ancha', 'sala-visita'), ('cerca', 'sala-cerca'), ('sombra', 'sala-sombra'), ('mano', 'sala-mano'))
# (14/12/2026, a pedido del negocio: «La primer imagen sola sin la gente quítala, ahí va la gente sentada y luego el pocillo en
# primer plano». La toma ancha es la visita: tres señoras tomando tinto en la sala; la cámara entra a la mesa y pasa al plano
# cercano, donde una mano apoya un pocillo con tinto. Reemplazado el mismo día: la escena empezaba en la sala vacía
# (sala-escena) y terminaba saliendo de la mesa a la visita.)
# Una sola tabla de tiempos para el movimiento de la 2b (14/12/2026): capa, movimiento (MOV en el guion), curva y el tramo del
# recorrido fijo en que ocurre, en % del rango «contain» de la sección. Sirve igual en escritorio y celular, con o sin
# animation-timeline (sin él, el guion mueve las mismas animaciones con el scroll). La cámara entra con --curva-mueve; lo que
# entra en cuadro frena al final (--curva-sale)
CURVA_MUEVE, CURVA_SALE = 'cubic-bezier(.77,0,.175,1)', 'cubic-bezier(.33,1,.68,1)'
TRAMOS = (('.bod-frase:nth-child(1)', 'frase', 'linear', 0, 10),    # la visita: la vajilla bonita
          ('.bod-ancha', 'acerca', CURVA_MUEVE, 10, 44),               # la cámara entra a la mesa de centro
          ('.bod-plano', 'funde', 'linear', 34, 46),                   # se funde con el plano cercano
          ('.bod-plano', 'sigue', 'linear', 34, 100),                  # y sigue entrando, despacio
          ('.bod-mano', 'mano', CURVA_SALE, 46, 76),                   # la mano baja con el pocillo y se posa
          ('.bod-sombra', 'funde', 'linear', 66, 75),                  # el plato toca la madera
          ('.bod-frase:nth-child(2)', 'frase', 'linear', 56, 70),      # mientras la mano sirve: el tinto
          ('.bod-frase:nth-child(3)', 'frase', 'linear', 82, 94))      # el pocillo ya en la mesa: el cierre; queda quieto hasta soltarse
RECORRIDO = '120svh'   # el recorrido de la escena fija (escritorio y celular): unas dos pantallas de sección a 1440 × 900
# Frases que tocan la emoción: hoy son tres, una con cada momento (ver FRASES abajo). (Reemplazado el 15/12/2026: «Dos frases
# que tocan la emoción, una con cada plano».) Sin enlaces (14/12/2026: el negocio pidió quitar los enlaces y la línea de
# mayoristas, que «no hacían nada ahí»). Las categorías siguen en «Elige por tipo de pieza» (2) y la venta por mayor en
# «¿Compras para un negocio?»: no se pierde nada. (Reemplazado el 14/12/2026: la segunda frase era «Y cuando la visita se va,
# las flores se quedan.», que iba con el foco en el ánfora; la de los pocillos era la primera y ahora va con la mano.)
HERO_ALT = ('Tres señoras toman tinto en pocillos con borde de flores, en una sala con luz de tarde: dos ríen en el sofá, la tercera las escucha desde la poltrona y al fondo hay un ánfora con flores crema y durazno')
# (Reemplazado el 14/12/2026: «Sala con luz de tarde: pocillos con tinto sobre una mesa de centro de nogal, un sofá de lino con
# un cojín vino y, al fondo, en la esquina, un ánfora con flores crema y durazno», cuando la foto quieta era la sala vacía.)
# Tres frases, una con cada momento: la visita, la mano que sirve y el cierre. Son las palabras del negocio (15/12/2026);
# la primera va en «tú» («quieres») porque así lo pidió el negocio, aunque el resto de la tienda va en «usted».
# La tercera empieza con «E» porque sigue a la segunda (el negocio la escribió así el 15/12/2026; antes «Historias junto con
# usted crean el ambiente para tu hogar.»).
# (Reemplazadas el 15/12/2026: «La vajilla bonita sale de la vitrina para consentir a los que más quiere.», «El tinto se prepara con calma y se sirve en los pocillos buenos.» y «Historias y usted crean el ambiente de tu hogar.», que había propuesto Claude el 14/12/2026 a partir de las ideas del negocio;
# y antes «La sala se arregla antes de que suene el timbre.» y «Los pocillos buenos salen cuando llega la visita.», que según el
# negocio no tenían mucha emoción ni coherencia con la imagen.)
FRASES = ('La vajilla bonita se alista para consentir a los que más quieres.',
          'El tinto se prepara con calma y se sirve con cariño.',
          'E Historias junto contigo crean el ambiente para tu hogar.')
PESO_SALA = '≈ 138 KB en escritorio y ≈ 87 KB en celular'   # la foto quieta (la visita), que también es la toma ancha, la primera capa (antes decía «la última capa»; corregido el 15/12/2026)
PESO_PLANO = '≈ 106 KB en escritorio y ≈ 82 KB en celular'   # el plano cercano, la sombra y la mano (la visita ya está)


def hero_capas():
    """La lista de capas (clase y archivo). No van como <img>: el guion las crea solo si hay movimiento y las muestra
    cuando todas están listas; así la página quieta no lleva imágenes sin src."""
    return '|'.join('%s %s' % (c, k) for c, k in HERO_CAPAS if fotos._local('escenas', k))


def medida_webp(ruta):
    """Ancho y alto de un .webp (VP8, VP8L o VP8X), para poner width y height sin depender de otra biblioteca."""
    with open(os.path.join(sys.argv[1], ruta), 'rb') as f:
        b = f.read(30)
    t = b[12:16]
    if t == b'VP8X':
        return int.from_bytes(b[24:27], 'little') + 1, int.from_bytes(b[27:30], 'little') + 1
    if t == b'VP8 ':
        return int.from_bytes(b[26:28], 'little') & 0x3fff, int.from_bytes(b[28:30], 'little') & 0x3fff
    v = int.from_bytes(b[21:25], 'little')
    return (v & 0x3fff) + 1, ((v >> 14) & 0x3fff) + 1


HERO_HTML = """  <section class="sec pv-sec" aria-labelledby="s1">
    <p class="nota"><b>1</b><span>Atención</span><span>CTA: Quiero ver cosas para el hogar (tienda)</span><span>Movimiento: la foto se asienta una vez al cargar; no se mueve con el scroll (el efecto de scroll está en 2b, después de «Elige por tipo de pieza»). Con video: bucle sin sonido, sin botón de pausa (decisión del negocio); con «reducir movimiento» o ahorro de datos queda la foto</span><span>Peso: foto ≈ 126 KB en escritorio y ≈ 40 KB en celular, primera en cargar; el video (≈ 2,7 MB en escritorio, ≈ 0,9 MB en celular) se pide después de cargar la página</span><span class="pendiente">[EJEMPLO: video hecho con IA (Higgsfield) a partir de fotos de piezas del catálogo: una mujer pone la mesa con piezas como las del catálogo y la escena pasa a la sala, donde deja el juego de té. Se cambia por un video propio cuando lo haya]</span></p>
    <div class="pv"%(datos)s>
      <div class="pv-medio">
        <picture><source media="(max-width:959px)" srcset="%(fm)s" width="720" height="900"><img class="pv-poster" src="%(fd)s" width="1920" height="1080" alt="Una mujer con delantal de lino pone la mesa: servilleta con servilletero dorado sobre un plato de porcelana con filo dorado, copa de cristal tallado y florero de cristal con tulipanes blancos" fetchpriority="high" decoding="async"></picture>%(video)s
      </div>
      <div class="pv-texto">
        <h1 id="s1">Decoración y regalos para el hogar</h1>
        <p class="sub">Descubre vajillas, juegos de té, copas, jarrones y flores artificiales. Cada pieza le da vida e identidad a tu hogar.</p>
        <div class="ctas"><a class="boton" href="tienda.html">Quiero ver cosas para el hogar</a></div>
      </div>
    </div>
  </section>
""" % {'fd': PORTADA_FOTO % '', 'fm': PORTADA_FOTO % '-m',
       'datos': (' data-video data-escritorio="%s" data-celular="%s"' % (PORTADA_VIDEO, PORTADA_VIDEO_M or PORTADA_VIDEO)) if PORTADA_VIDEO else '',
       'video': '\n        <video class="pv-video" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video>' if PORTADA_VIDEO else ''}

# 2b · Escena con scroll: va entre «Elige por tipo de pieza» (2) y «¿Qué te trae hoy?» (3). Texto del negocio (14/12/2026).
# La firma del manual («Hay objetos que no solo decoran. Cuentan historias.») pasó al cierre (14) para no perderla.
ESCENA_HTML = """  <section class="sec bod-sec" aria-labelledby="s2b">
    <p class="nota"><b>2b</b><span>Deseo: la visita de un domingo en familia, con piezas reales del inventario</span><span>CTA: ninguna, a pedido del negocio (14/12/2026): la sección emociona. Las categorías están en 2 y la venta por mayor en «¿Compras para un negocio?»</span><span>Movimiento: la visita y el pocillo. La escena queda fija bajo la cabecera (escritorio y celular): con la primera frase, tres señoras toman tinto en la sala, con el florero al fondo; al bajar, la cámara se acerca a la mesa de centro y pasa a un plano cercano, donde una mano baja un pocillo con tinto (segunda frase) y lo apoya en su plato, en primer plano; con el pocillo en la mesa, la tercera frase. Con «reducir movimiento» o sin el guion: la foto de la visita, quieta, con las tres frases</span><span>Peso: la foto de la visita %(peso_sala)s, diferida; el plano cercano, la mano y la sombra %(peso_plano)s, solo si hay movimiento y cuando la sección está cerca</span><span>Piezas: pocillos Jardín de Casa (PJH-403) en la mesa de centro, en la mano y en las manos de las señoras; al fondo, en la esquina, ánfora con borde dorado (PJH-51) con el ramo de flores abiertas crema con matices durazno (PJH-300-2)</span><span class="pendiente">[EJEMPLO: fotos hechas con IA (Codex) a partir de las fotos de esas piezas en el Drive del negocio. Se reemplazan por fotos propias: la sala con la visita y, desde un mismo trípode, el plano cercano de la mesa, una vez sin la mano y otra con la mano poniendo el pocillo]</span></p>
    <div class="bodegon" data-bodegon>
      <div class="bod-pin">
        <div class="bod-escena">
          <picture><source media="(max-width:959px)" srcset="%(m)s" width="900" height="900"><img class="bod-foto" src="%(d)s" width="1536" height="1024" alt="%(alt)s" loading="lazy" decoding="async"></picture>
          <div class="bod-capas" aria-hidden="true" data-capas="%(capas)s"></div>
        </div>
        <div class="bod-texto">
          <h2 id="s2b" class="bod-titulo">Descubre esas cosas que acompañan los domingos en familia</h2>
          <div class="bod-frases">
%(frases)s
          </div>
        </div>
      </div>
      <div class="bod-recorrido" aria-hidden="true"></div>
    </div>
  </section>
""" % {'d': HERO_FOTO % '', 'm': HERO_FOTO % '-m', 'capas': hero_capas(), 'alt': HERO_ALT,
       'peso_sala': PESO_SALA, 'peso_plano': PESO_PLANO,
       'frases': '\n'.join('            <p class="bod-frase">%s</p>' % f for f in FRASES)}

HERO_CSS = """/* 1 · Portada (13/12/2026). Foto de una mesa puesta (y, cuando se apruebe, su video en bucle sin sonido). No se mueve con
   el scroll. Celular: la foto en 4:5 a todo el ancho y el texto debajo, sobre el fondo claro. Escritorio: la foto llena la
   pantalla menos la cabecera (73 px) y el texto va a la izquierda sobre un velo claro solo donde está el texto. */
/* A todo el ancho: 100vw incluye la barra de desplazamiento; el guion la mide (--barra) y se resta. Mientras tanto, body
   recorta lo que sobra para que no aparezca un scroll lateral. */
body{overflow-x:clip}
.pv-sec,.bod-sec{padding:0;margin-inline:calc(50% - 50vw + var(--barra,0px) / 2)}
.pv{position:relative}
.pv-medio{position:relative;overflow:hidden;aspect-ratio:4/5;background:#E9E2D8}
.pv-medio picture,.pv-poster,.pv-video{position:absolute;inset:0;width:100%;height:100%;display:block;object-fit:cover}
.pv-video{opacity:0;transition:opacity 600ms var(--curva)}
.pv-en-marcha .pv-video{opacity:1}
.pv-texto{padding:var(--s5) var(--s4) var(--s7);max-width:40rem}
.pv-texto h1{font-size:clamp(2.25rem,8.6vw,3rem);line-height:1.04;letter-spacing:-.01em;text-wrap:balance}
.pv-texto .sub{margin-top:var(--s3);color:var(--cafe-humo);max-width:46ch;font-size:1.0625rem}
.pv-texto .ctas{display:flex;flex-wrap:wrap;gap:var(--s3);margin-top:var(--s5)}
@media (max-width:599px){.pv-texto .ctas .boton{flex:1 1 100%}}
/* Una sola vez, al cargar: la foto se asienta (de 1,05 a 1). Con «reducir movimiento», quieta */
@media (prefers-reduced-motion:no-preference){
  .pv-poster,.pv-video{animation:pv-asienta 2400ms cubic-bezier(.23,1,.32,1) both}   /* los dos a la vez: el video entra sin saltar */
  @keyframes pv-asienta{from{transform:scale(1.05)}}
}
@media (min-width:960px){
  .pv{--pv-h:max(560px,min(calc(100svh - 73px),62vw))}
  .pv-medio{aspect-ratio:auto;height:var(--pv-h)}
  .pv-medio::after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;
    background:linear-gradient(90deg,rgba(251,250,249,.92) 0,rgba(251,250,249,.78) 30%,rgba(251,250,249,0) 58%)}
  .pv-texto{position:absolute;z-index:2;top:50%;translate:0 -50%;left:max(var(--s4),calc(50vw - 600px + var(--s4)));padding:0;max-width:min(31rem,40vw)}
  .pv-texto h1{font-size:clamp(3rem,4.9vw,4.5rem)}
  .pv-texto .sub{color:var(--tinta);font-size:1.125rem}
}
@media (prefers-reduced-motion:reduce){.pv-video{transition:none}}

/* 2b · Escena con scroll «domingos en familia», a todo el ancho (14/12/2026; con la visita desde el 14/12/2026).
   Movimiento de autor: la visita y el pocillo. Tres señoras toman tinto en la sala, con el florero al fondo; al bajar, la
   cámara se acerca a la mesa de centro y, ya cerca, la toma ancha se funde con el plano cercano de la mesa (fundido de
   opacidad: solo aparece la capa de encima, así no hay un paso por transparente). En el plano cercano, una mano baja un
   pocillo con tinto y lo apoya en su plato, en primer plano; la sombra aparece cuando el plato toca la madera. Las frases van
   con la visita, con la mano que sirve y con el pocillo ya en la mesa. La escena queda fija bajo la cabecera, en escritorio y en celular. Solo transform, translate y opacity. Los
   tiempos están en TRAMOS (Python) y los mueve el guion. Sin el guion (JavaScript apagado, ?captura), si falla una capa o con
   «reducir movimiento»: la foto de la visita, quieta y sin fijar, con las tres frases.
   --bod-mesa es el centro de la mesa en la foto de la visita (hacia ahí entra la cámara) y --bod-taza el del pocillo en el
   plano cercano; salen del recorte de cada foto (escritorio: object-position 62% 62%; celular: recortes -m, el de la visita
   desde x = 636). --mano-desde deja la mano y el pocillo fuera del cuadro, arriba, mientras dura el fundido; de ahí bajan
   con el brazo, como quien sirve de pie: en escritorio casi en vertical, para que la mano entre al cuadro con el pocillo y el
   pocillo no flote solo (antes 40% -93%, en diagonal); en celular también casi en vertical, porque la mano queda en el borde
   derecho del recorte y en diagonal (72% -90%, reemplazado el 15/12/2026) el pocillo entraba solo y la mano después.
   (Reemplazado el 14/12/2026, a pedido del negocio: la escena empezaba en la sala vacía con «La sala se arregla antes de que
   suene el timbre.» y, por unas horas, terminaba saliendo de la mesa a la visita; en celular no se fijaba. Reemplazado el
   14/12/2026: antes el movimiento era la luz, de tarde a atardecer, sobre la misma sala, y antes un cambio de foco de la mesa
   al ánfora del frente; ver docs/estructura-inicio.md §4b.) */
.bod-escena{position:relative;overflow:hidden;aspect-ratio:1;background:#D9CDBF;--bod-mesa:32% 71%;--bod-taza:32% 70%;--mano-desde:10% -95%}
.bod-escena picture,.bod-foto,.bod-capas,.bod-capa,.bod-plano{position:absolute;inset:0;width:100%;height:100%;display:block}
.bod-foto,.bod-capa{object-fit:cover;object-position:50% 50%}
.bod-capas{opacity:0;transition:opacity 400ms var(--curva)}
.con-capas .bod-capas{opacity:1}
.bod-plano{opacity:0}   /* el plano cercano espera sobre la sala, invisible, hasta que la cámara llega a la mesa */
.bod-texto{padding:var(--s5) var(--s4) var(--s7);max-width:40rem}
.bod-texto h2.bod-titulo{font-size:clamp(2rem,8vw,2.75rem);line-height:1.08;letter-spacing:-.01em;text-wrap:balance}
.bod-frases{margin-top:var(--s5);padding-top:var(--s4);border-top:1px solid var(--perla)}
.bod-frase{margin:0;font:500 1.375rem/1.3 var(--titulo);color:var(--tinta);max-width:24ch;text-wrap:pretty}
.bod-frase+.bod-frase{margin-top:var(--s3)}
/* Un filete corto entre frase y frase (pedido del negocio el 20/12/2026), del mismo trazo que la línea de arriba: entra con
   la frase que sigue, porque es parte de ella. */
.bod-frase+.bod-frase::before{content:"";display:block;width:min(10rem,45%);height:1px;margin-bottom:var(--s3);background:var(--perla)}
/* Celular (15/12/2026): escena y frases van fijas juntas bajo la cabecera; con el texto más compacto caben enteras a 390 × 844
   (antes medían 859 px y la parte de arriba de la escena quedaba bajo la cabecera). En pantallas más bajas el guion achica la
   escena lo justo (ajustar). Las frases conservan su tamaño de letra: solo se quita aire y se deja la línea más larga. */
@media (max-width:959px){
  .bod-texto{padding:var(--s4) var(--s4) var(--s5)}
  .bod-frases{margin-top:var(--s4);padding-top:var(--s3)}
  .bod-frase{max-width:none}
  .bod-frase+.bod-frase{margin-top:var(--s2)}
  .bod-frase+.bod-frase::before{margin-bottom:var(--s2)}
}
.bod-sec{position:relative;z-index:2;overflow-x:clip}   /* clip, no hidden: no vuelve la sección contenedor de scroll */
.bod-pin{position:relative}
@media (min-width:960px){
  /* Alto de la foto: la pantalla menos la cabecera (73 px) */
  .bodegon{--bod-h:max(600px,calc(100svh - 73px))}   /* toda la pantalla bajo la cabecera: con el tope de 62vw quedaba una franja vacía a 1024 × 768 */
  .bod-pin{position:relative;height:var(--bod-h)}
  .bod-escena{position:absolute;inset:0;aspect-ratio:auto;--bod-mesa:60% 74%;--bod-taza:60% 70%;--mano-desde:8% -95%}
  .bod-foto,.bod-capa{object-position:62% 62%}
  .bod-escena::after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;
    background:linear-gradient(90deg,rgba(251,250,249,.9) 0,rgba(251,250,249,.74) 30%,rgba(251,250,249,0) 50%)}   /* el velo termina antes de la mesa: no lava los pocillos ni la mano */
  .bod-texto{position:absolute;z-index:2;top:50%;translate:0 -50%;left:max(var(--s4),calc(50vw - 600px + var(--s4)));padding:0;max-width:min(28rem,34vw)}   /* sobre la cortina y la pared: no tapa la mesa ni la mano */
  .bod-texto h2.bod-titulo{font-size:clamp(2.25rem,3.1vw,3.25rem)}
  .bod-frases{border-color:rgba(42,30,23,.3)}   /* .18 hasta el 20/12/2026: sobre la foto casi no se veía */
  .bod-frase+.bod-frase::before{background:rgba(42,30,23,.3)}
  .bod-frase{font-size:clamp(1.375rem,1.7vw,1.625rem)}
}
/* Movimiento (14/12/2026): lo arma el guion con TRAMOS, con la línea de tiempo del scroll (ViewTimeline) donde existe y,
   donde no (Firefox, iPhone antes de iOS 26), moviendo las mismas animaciones con el scroll. Aquí solo lo fijo y los
   orígenes. (Reemplazado el 14/12/2026: antes eran animaciones de CSS con animation-timeline, y sin él la escena quedaba
   quieta; en celular no se fijaba y la secuencia ocurría en media pantalla de scroll.) */
.bod-recorrido{display:none}
.con-mov .bod-recorrido{display:block;height:__RECORRIDO__}   /* recorrido de la escena fija */
.con-mov .bod-pin{position:sticky;top:73px}   /* el guion ajusta top a la cabecera y, en pantallas bajas, sube lo justo para ver el texto */
.bod-ancha{transform-origin:var(--bod-mesa)}   /* la cámara entra a la mesa */
.bod-plano{transform-origin:var(--bod-taza)}
"""

# 1: si hay video, arranca cuando la página terminó de cargar y se pausa fuera de la pantalla. Con «reducir movimiento», ahorro
# de datos o ?captura no arranca. 2b: carga las capas solo si se van a mover y cuando la sección está cerca; si una falla,
# queda la foto completa. Los tiempos salen de TRAMOS (arriba).
HERO_JS = '''<script>
(function () {
  var raiz = document.documentElement;
  // El ancho de la barra de desplazamiento se mide en el aviso del vigía (ResizeObserver), con la página ya maquetada, y se
  // escribe solo si cambia (20/12/2026): leer clientWidth al cargar obligaba a maquetar la página entera (~0,8 s en celular x4).
  // En celular la barra no ocupa ancho: vale 0px, como el respaldo del CSS, y la raíz no se toca.
  var puesta = '0px';
  function barra() { var v = (innerWidth - raiz.clientWidth) + 'px'; if (v !== puesta) { puesta = v; raiz.style.setProperty('--barra', v); } }
  if ('ResizeObserver' in window) new ResizeObserver(barra).observe(raiz); else { barra(); addEventListener('resize', barra); }
  var captura = /[?&]captura/.test(location.search);
  var cel = !matchMedia('(min-width: 960px)').matches;

  var c = document.querySelector('[data-video]');
  var quieto = matchMedia('(prefers-reduced-motion: reduce)').matches || !!(navigator.connection && navigator.connection.saveData);
  if (c && !captura && !quieto) {
    var v = c.querySelector('.pv-video'), visible = true, listo = false;
    var correr = function () {
      if (!v.getAttribute('src')) v.src = c.getAttribute(cel ? 'data-celular' : 'data-escritorio');
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    };
    v.addEventListener('playing', function () { c.classList.add('pv-en-marcha'); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) {
      visible = e[0].isIntersecting;
      if (!visible) { if (!v.paused) v.pause(); } else if (listo) correr();
    }, { threshold: 0.15 }).observe(c);
    var empezar = function () { listo = true; if (visible) correr(); };
    if (document.readyState === 'complete') empezar(); else addEventListener('load', empezar);
  }

  var b = document.querySelector('[data-bodegon]');
  if (!b || captura) return;
  if (!matchMedia('(prefers-reduced-motion: no-preference)').matches || !Element.prototype.animate) return;
  var caja = b.querySelector('.bod-capas'), lista = (caja && caja.getAttribute('data-capas') || '').split('|').filter(Boolean);
  if (!lista.length) return;
  var pin = b.querySelector('.bod-pin'), escena = b.querySelector('.bod-escena'), cab = document.querySelector('.cabecera');
  b.classList.add('con-mov');   // desde ya: recorrido, fijación y frases, sin esperar a las capas
  // Fija bajo la cabecera. En celular, si la escena y sus frases no caben, la escena se achica (hasta 60 % de su ancho) para que
  // se vean enteras; solo si aun así no caben, sube lo justo para que el texto se vea. (Reemplazado el 15/12/2026: antes solo
  // subía, y a 390 × 844 la parte de arriba de la escena quedaba bajo la cabecera.)
  var celu = matchMedia('(max-width: 959px)');
  var ajustar = function () {
    var alto = cab ? cab.offsetHeight : 0;
    escena.style.height = escena.style.aspectRatio = '';
    if (celu.matches) {
      var falta = pin.offsetHeight - (innerHeight - alto);
      if (falta > 0) { escena.style.aspectRatio = 'auto'; escena.style.height = Math.round(Math.max(escena.offsetWidth * .6, escena.offsetHeight - falta)) + 'px'; }
    }
    pin.style.top = Math.min(alto, innerHeight - pin.offsetHeight) + 'px';
  };
  // Medir obliga al navegador a maquetar toda la página. La escena está más abajo de la portada: se ajusta cuando se acerca
  // (a una pantalla de distancia) y no mientras la página carga (19/12/2026: hasta 1 s de maquetación forzada medida en
  // celular con CPU x4). Un cambio de tamaño o la llegada de las letras la dejan pendiente hasta entonces.
  var cerca = !('IntersectionObserver' in window), porAjustar = true, parado = false;
  var pedir = function () { porAjustar = true; if (cerca && !parado) { porAjustar = false; ajustar(); } };
  if (!cerca) new IntersectionObserver(function (e) { cerca = e[0].isIntersecting; if (cerca && porAjustar) pedir(); }, { rootMargin: '100% 0px' }).observe(b);
  pedir(); addEventListener('resize', pedir);
  if (document.fonts) document.fonts.ready.then(pedir);   // el alto del texto cambia cuando llegan las letras
  var TRAMOS = __TRAMOS__;
  var MOV = {
    frase: [{ opacity: 0, translate: '-8px 0' }, { opacity: 1, translate: '0 0' }],
    acerca: [{ transform: 'scale(1)' }, { transform: 'scale(1.7)' }],
    funde: [{ opacity: 0 }, { opacity: 1 }],
    sigue: [{ transform: 'scale(1)' }, { transform: 'scale(1.05)' }],
    mano: [{ translate: getComputedStyle(escena).getPropertyValue('--mano-desde').trim() }, { translate: '0 0' }]
  };
  // Con línea de tiempo del scroll, el navegador mueve todo; sin ella, cada animación queda en pausa y el scroll la lleva
  var vista = 'ViewTimeline' in window ? new ViewTimeline({ subject: b, axis: 'block' }) : null, manual = [];
  var pintar = function () {
    var r = b.getBoundingClientRect(), p = 100 * Math.min(1, Math.max(0, -r.top / Math.max(1, r.height - innerHeight)));
    manual.forEach(function (m) { m[0].currentTime = 1000 * Math.min(1, Math.max(0, (p - m[1]) / (m[2] - m[1]))); });
  };
  var animar = function (cuales) {
    TRAMOS.filter(cuales).forEach(function (t) {
      var el = b.querySelector(t[0]); if (!el) return;
      var op = { fill: 'both', easing: t[2] };
      if (vista) { op.timeline = vista; op.rangeStart = 'contain ' + t[3] + '%'; op.rangeEnd = 'contain ' + t[4] + '%'; }
      else op.duration = 1000;
      var a = el.animate(MOV[t[1]], op);
      if (!vista) { a.pause(); manual.push([a, t[3], t[4]]); }
    });
    if (!vista) pintar();
  };
  if (!vista) {
    var pend = false;
    addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(function () { pend = false; pintar(); }); } }, { passive: true });
    addEventListener('resize', pintar);
  }
  var esFrase = function (t) { return t[0].indexOf('.bod-frase') === 0; };
  animar(esFrase);
  // La toma ancha va sola; el plano cercano, la sombra y la mano van juntos en .bod-plano (se funden y se acercan a la vez)
  var plano = document.createElement('div'); plano.className = 'bod-plano';
  var capas = function () {
    Promise.all(lista.map(function (par) {
      var p = par.split(' '), img = new Image();
      img.className = 'bod-capa bod-' + p[0]; img.alt = ''; img.decoding = 'async';
      // En el tema de Shopify cada capa trae sus dos direcciones (computador y celular); en el prototipo, solo el nombre
      img.src = p[2] ? p[cel ? 2 : 1] : 'fotos/escenas/' + p[1] + (cel ? '-m' : '') + '.webp';
      (p[0] === 'ancha' ? caja : plano).appendChild(img);
      return img.decode();
    })).then(function () {
      caja.appendChild(plano);
      animar(function (t) { return !esFrase(t); });
      b.classList.add('con-capas');
    }).catch(function () {   // si una capa falla: la foto quieta, sin fijar y con las frases
      b.classList.remove('con-mov'); pin.style.top = ''; escena.style.height = escena.style.aspectRatio = '';
      removeEventListener('resize', pedir); parado = true;
      manual.length = 0;   // sin esto, el scroll volvía a mover las animaciones canceladas y las frases quedaban ocultas
      (b.getAnimations ? b.getAnimations({ subtree: true }) : []).forEach(function (a) { a.cancel(); });
    });
  };
  if (!('IntersectionObserver' in window)) return capas();
  var io = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { io.disconnect(); capas(); } }, { rootMargin: '600px 0px' });
  io.observe(b);
})();
</script>
'''

HERO_CSS = HERO_CSS.replace('__RECORRIDO__', RECORRIDO)
HERO_JS = HERO_JS.replace('__TRAMOS__', '[' + ', '.join('[%s]' % ', '.join("'%s'" % v if isinstance(v, str) else str(v) for v in t) for t in TRAMOS) + ']')

# ---------- 3 · ¿Qué te trae hoy? Arcos con una foto de fondo en cada uno (sube junto a las categorías desde el 07/12/2026) ----------
def colocar(forma, color, vidrio, cx, base, s):
    """Una pieza de arte.py (200 × 300, de pie en y = 286) con su base en (cx, base) y escala s, dentro de una escena."""
    x, y = cx - 100 * s, base - 286 * s
    return arte(forma, color, vidrio).replace('<svg class="arte"', '<svg x="%.1f" y="%.1f" width="%.1f" height="%.1f"' % (x, y, 200 * s, 300 * s), 1)


def escena(fondo, cuerpo):
    """Escena vertical de 300 × 450 que llena el arco. Lo importante va arriba: abajo va el texto."""
    return ('<svg viewBox="0 0 300 450" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">%s%s</svg>' % (fondo, cuerpo))


def degradado(nombre, a, b):
    return '<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs><rect width="300" height="450" fill="url(#%s)"/>' % (nombre, a, b, nombre)


ESCENAS = {
    # Una sala: ventana con luz, cuadro, sofá y una mesa auxiliar con flores
    'ideas': escena(degradado('fa-1', '#D8CABA', '#B9A48C'),
                    '<rect x="26" y="40" width="112" height="196" fill="#FFF7EA" fill-opacity=".38"/><path d="M82 40 V236 M26 138 H138" stroke="#FFF" stroke-opacity=".5" stroke-width="3"/>'
                    '<rect x="170" y="66" width="92" height="74" fill="#CDBBA5" stroke="#8A7360" stroke-width="4"/><path d="M182 128 Q216 86 250 128" fill="none" stroke="#8A7360" stroke-width="2"/>'
                    '<rect x="0" y="336" width="300" height="114" fill="#7A604B"/>'
                    '<rect x="-10" y="232" width="236" height="70" rx="20" fill="#EDE4D7"/><rect x="-16" y="286" width="250" height="56" rx="16" fill="#E2D6C6"/>'
                    '<ellipse cx="60" cy="262" rx="34" ry="24" fill="#C9B49A"/><ellipse cx="150" cy="262" rx="34" ry="24" fill="#9C8467"/>'
                    '<rect x="238" y="254" width="52" height="8" fill="#6E5642"/><rect x="260" y="262" width="6" height="74" fill="#6E5642"/>'
                    + colocar('flores', '#DDE6E8', True, 264, 254, .62)),
    # Una repisa con varias piezas: quien ya sabe qué busca
    'pieza': escena(degradado('fa-2', '#F1EBE2', '#DED3C4'),
                    '<rect x="0" y="196" width="300" height="9" fill="#C9B49A"/><rect x="0" y="205" width="300" height="6" fill="#000" fill-opacity=".06"/>'
                    '<rect x="0" y="318" width="300" height="9" fill="#C9B49A"/><rect x="0" y="327" width="300" height="6" fill="#000" fill-opacity=".06"/>'
                    + colocar('anfora', '#F1EEE8', False, 66, 196, .56) + colocar('alto', '#D9C7AE', False, 150, 196, .6)
                    + colocar('florero', '#DDE6E8', True, 232, 196, .62)
                    + colocar('figura', '#F4F2EE', False, 74, 318, .48) + colocar('tarro', '#6E7F68', False, 156, 318, .46)
                    + colocar('cuenco', '#D9C7AE', False, 236, 318, .5)),
    # Un regalo: caja abierta con papel de seda y una figura de porcelana
    'regalo': escena(degradado('fa-3', '#7B3A41', '#3E1A1F'),
                     '<radialGradient id="fa-3l" cx="50%" cy="30%" r="60%"><stop offset="0" stop-color="#F4D9A0" stop-opacity=".45"/><stop offset="1" stop-color="#F4D9A0" stop-opacity="0"/></radialGradient>'
                     '<rect width="300" height="450" fill="url(#fa-3l)"/>'
                     '<path d="M70 128 L150 100 L232 130 L150 156 Z" fill="#5E262D"/><path d="M146 100 V156" stroke="#F4D9A0" stroke-width="6"/>'
                     '<path d="M150 106 q-30 -34 6 -32 q16 4 14 28 q2 -24 18 -28 q36 -2 2 32" fill="none" stroke="#F4D9A0" stroke-width="5" stroke-linecap="round"/>'
                     '<path d="M92 198 L130 166 L176 192 L214 164 L232 206 Z" fill="#F7F2EA" fill-opacity=".92"/>'
                     + colocar('figura', '#F4F2EE', False, 154, 214, .5) +
                     '<rect x="80" y="206" width="140" height="104" fill="#F1E7D6"/><rect x="80" y="206" width="140" height="10" fill="#E2D3BB"/>'
                     '<path d="M150 206 V310" stroke="#722F37" stroke-width="12"/>'),
    # Precios especiales: piezas sobre una repisa, una con su etiqueta de precio rebajado
    'descuentos': escena(degradado('fa-5', '#EFE5D6', '#D8C7AE'),
                         '<rect x="0" y="262" width="300" height="10" fill="#B89B7C"/><rect x="0" y="272" width="300" height="178" fill="#9C8467"/>'
                         + colocar('cuenco', '#D9C7AE', False, 92, 264, .62) + colocar('esfera', '#F1EEE8', False, 208, 264, .6) +
                         '<path d="M126 196 Q150 150 186 128" fill="none" stroke="#5E4C42" stroke-width="1.5"/>'
                         '<g transform="rotate(-14 214 118)"><path d="M186 100 H244 L256 118 L244 136 H186 Z" fill="#722F37"/><circle cx="194" cy="118" r="4" fill="#EFE5D6"/>'
                         '<text x="222" y="124" text-anchor="middle" font-family="Jost, sans-serif" font-size="16" font-weight="500" fill="#FBFAF9">−20 %</text></g>'),
    # (escena anterior, ya sin uso en el inicio)
    'ayuda': escena(degradado('fa-4', '#EADFCB', '#D3C0A4'),
                    '<radialGradient id="fa-4l" cx="50%" cy="25%" r="55%"><stop offset="0" stop-color="#FFF8EC" stop-opacity=".8"/><stop offset="1" stop-color="#FFF8EC" stop-opacity="0"/></radialGradient>'
                    '<rect width="300" height="450" fill="url(#fa-4l)"/>'
                    '<rect x="0" y="282" width="300" height="10" fill="#9C8467"/><rect x="0" y="292" width="300" height="158" fill="#8A6E55"/>'
                    + colocar('cuenco', '#F1EEE8', False, 66, 284, .5) + colocar('panza', '#B8752A', True, 150, 284, .56)
                    + colocar('escultura', '#5B4632', False, 234, 284, .56)),
}

# (antetítulo, título, línea, CTA, destino, escena)
CAMINOS = [
    ('Inspiración', 'Busco ideas para mi casa', 'Sala, comedor, alcoba o entrada', 'Ver ideas por espacio', 'historias.html', 'ideas'),
    ('Búsqueda', 'Ya sé qué pieza quiero', 'Búscala por su nombre', 'Buscar una pieza', 'buscar.html', 'pieza'),
    ('Regalos', 'Busco un regalo', 'Por ocasión o por presupuesto', 'Ver regalos', 'coleccion-regalos.html', 'regalo'),
    ('Precios especiales', 'Busco precios especiales', 'Piezas rebajadas, con el precio anterior a la vista', 'Ver precios especiales', 'descuentos.html', 'descuentos'),
]
FLECHA_CTA = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
ARCOS_HTML = """  <section class="sec" aria-labelledby="s4">
    <p class="nota"><b>3</b><span>Consideración: según lo que busca</span><span>Un CTA por camino</span><span>Suave: la foto se acerca al pasar o enfocar; los arcos entran al bajar</span><span>4 fotos ≈ 50 KB c/u, diferidas · 0 KB de JavaScript</span></p>
    <h2 class="t" id="s4">¿Qué te trae hoy?</h2>
    <p class="apoyo">Elige por dónde empezar.</p>
    <div class="carrusel">
    <ul class="arcos arcos-foto pista" id="pista-motivos">
%s    </ul>
    __FLECHAS__
    </div>
    <p class="arcos-nota">Fotos por producir: %s</p>
  </section>
""" % (''.join(
    '      <li style="--i:%d"><a href="%s"><span class="arco"><span class="arco-img">%s</span><span class="arco-txt">'
    '<span class="arco-k">%s</span><span class="arco-t">%s</span><span class="arco-d">%s</span><span class="arco-cta">%s %s</span></span></span></a></li>\n'
    % (i, href, ESCENAS[esc], k, t, d, cta, FLECHA_CTA) for i, (k, t, d, cta, href, esc) in enumerate(CAMINOS)),
    '<span class="pendiente">[FOTO: sala con piezas de la tienda]</span> <span class="pendiente">[FOTO: repisa con piezas]</span> '
    '<span class="pendiente">[FOTO: regalo abierto con una figura]</span> <span class="pendiente">[FOTO: piezas con su etiqueta de precio especial]</span>')
ARCOS_HTML = ARCOS_HTML.replace('__FLECHAS__', _sitio.flechas('pista-motivos', 'opciones', 960))

ARCOS_CSS = '''/* 4 · ¿Qué te trae hoy? Arcos con la pieza saliendo del arco (team-showcase adaptado:
   enlaces reales, foco igual que el cursor, sin superponer en celular, tonos de la marca, entra al verse una vez) */
.arcos{list-style:none;margin:var(--s5) 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:var(--s5) var(--s3)}
.arcos a{display:flex;flex-direction:column;gap:var(--s3);text-decoration:none;color:var(--tinta)}
.arco{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;height:280px;padding:var(--s6) var(--s3) 0;border-radius:50% 50% 0 0;background:var(--tono);overflow:hidden;
  transition:transform 250ms cubic-bezier(.2,.7,.2,1),box-shadow 250ms}
.arco-t{font:600 1.25rem/1.15 var(--titulo);max-width:12ch}
.arco-d{margin-top:var(--s1);font-size:.8125rem;color:#5E4C42;max-width:18ch}
.arco-img{position:absolute;left:8%;right:8%;bottom:0;height:62%}
.arco-img svg{width:100%;height:100%;display:block}
.arco-cta{font-weight:500;font-size:.9375rem;text-decoration:underline;text-underline-offset:3px;text-align:center}
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){
  .arcos a:hover .arco{transform:translateY(-10px) scale(1.03);box-shadow:0 14px 28px rgba(49,38,32,.14)}
}
.arcos a:focus-visible{outline:none}
.arcos a:focus-visible .arco-cta{outline:2px solid var(--tinta);outline-offset:4px}
@media (prefers-reduced-motion:reduce){.arco{transition:none}.arcos a:hover .arco,.arcos a:focus-visible .arco{transform:none}}
/* Al entrar, los arcos de categorías llegan de lado y el último sobresale un momento: la sección recorta lo que sobra a lo
   ancho, con margen para el realce al pasar el cursor y el anillo de foco */
section:has(> .carrusel > .arcos){overflow-x:clip;overflow-clip-margin:var(--s4)}
@media (min-width:960px){
  .arcos{grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--s4);align-items:end}
  .arco{height:360px;padding-top:var(--s7)}
  .arco-t{font-size:1.5rem}
}

/* 5 · Arcos con foto: la foto llena el arco y el texto va abajo, sobre un degradado oscuro que asegura el contraste.
   Antetítulo en champaña, título en serif, línea corta y un botón píldora con flecha. Al pasar o enfocar, la foto se acerca. */
.arcos-foto .arco{height:340px;padding:0;justify-content:flex-end;background:#2C1F18;isolation:isolate}
.arcos-foto .arco-img{position:absolute;inset:0;left:0;right:0;height:auto}
.arcos-foto .arco-img svg{transition:transform 600ms cubic-bezier(.2,.7,.2,1)}
.arcos-foto .arco::after{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;
  background:linear-gradient(0deg,rgba(31,24,20,.9) 0,rgba(31,24,20,.72) 30%,rgba(31,24,20,.25) 52%,rgba(31,24,20,0) 66%)}
.arcos-foto .arco-txt{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center;gap:var(--s1);padding:0 var(--s4) var(--s5);color:var(--hueso)}
.arcos-foto .arco-k{font:500 .6875rem/1.3 var(--texto);letter-spacing:.16em;text-transform:uppercase;color:var(--champagne)}
/* Título y línea con alto fijo de dos renglones: los cuatro arcos quedan alineados aunque el texto sea más corto o más largo */
.arcos-foto .arco-t{display:flex;align-items:flex-end;justify-content:center;min-height:2.2em;font-size:1.5rem;line-height:1.1;color:var(--hueso);max-width:13ch;text-wrap:balance}
.arcos-foto .arco-d{margin-top:2px;min-height:2.8em;font-size:.8125rem;line-height:1.4;color:var(--oatmeal);max-width:22ch;text-wrap:balance}
.arcos-foto .arco-cta{margin-top:var(--s3);display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:40px;padding:6px var(--s4);
  border:1.5px solid rgba(251,250,249,.8);border-radius:2px;font:500 .9375rem/1.2 var(--texto);letter-spacing:.005em;color:var(--hueso);text-decoration:none;
  transition:background-color 200ms,color 200ms}
.arcos-foto .arco-cta svg{flex:none;width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){.arcos-foto a:hover .arco-img svg{transform:scale(1.06)}}
.arcos-foto a:hover .arco-cta,.arcos-foto a:focus-visible .arco-cta{background:var(--hueso);color:var(--tinta);border-color:var(--hueso)}
.arcos-foto a:focus-visible .arco-cta{outline:none}
.arcos-foto a:focus-visible .arco{outline:2px solid var(--tinta);outline-offset:4px}
.arcos-nota{margin-top:var(--s4);display:flex;flex-wrap:wrap;gap:var(--s1) var(--s2);font-size:.8125rem}
/* Celular: pasan de lado, como los arcos de la sección 2; dentro del carrusel no se animan */
@media (max-width:959px){
  .arcos-foto{display:flex;gap:var(--s3);overflow-x:auto;scroll-snap-type:x mandatory;margin:var(--s5) calc(var(--s4) * -1) 0;padding:var(--s4) var(--s4) var(--s2);scroll-padding:0 var(--s4);overscroll-behavior-x:contain}
  .arcos-foto li{flex:0 0 72%;scroll-snap-align:start;animation:none}
  .arcos-foto .arco{height:330px}
  /* Las flechas van en la parte alta del arco (la foto), no a media altura: ahí empieza el texto del arco vecino */
  #pista-motivos ~ .flechas{--fl-centro:106px}
}
@media (prefers-reduced-motion:reduce){.arcos-foto .arco-img svg,.arcos-foto .arco-cta{transition:none}.arcos-foto a:hover .arco-img svg,.arcos-foto a:focus-visible .arco-img svg{transform:none}}
@media (min-width:960px){
  .arcos-foto .arco{height:400px;padding:0}
  .arcos-foto .arco-t{font-size:1.625rem}
}

'''

# ---------- 6 · Categorías por tipo, como en el video ----------
CATS = [('Porcelanas y figuras', 'Figuras y piezas para la repisa', 'Ver porcelanas', 'porcelanas.html', ('figura', '#F4F2EE', False)),
        ('Jarrones y recipientes', 'Para flores, ramas o solos', 'Ver jarrones', 'categoria.html', ('anfora', '#D9C7AE', False)),
        ('Flores artificiales', 'Ramos que no se marchitan', 'Ver flores', 'flores-artificiales.html', ('flores', '#E8E2D8', True)),
        ('Mesa', 'Vajillas, copas y accesorios para servir', 'Ver la mesa', 'mesa.html', ('copa', '#DDE6E8', True)),
        ('Centros de mesa', 'Para el centro del comedor', 'Ver centros de mesa', 'centros-de-mesa.html', ('centro', '#D9C7AE', False)),
        ('Esculturas pequeñas', 'Formas para la mesa de centro', 'Ver esculturas', 'esculturas.html', ('escultura', '#5B4632', False)),
        ('Decoraciones del hogar', 'Relojes y objetos para cada rincón', 'Ver decoración', 'decoracion.html', ('esfera', '#F4F2EE', False)),
        ('Candelabros y portavelas', 'Luz para la mesa y repisas', 'Ver candelabros', 'candelabros.html', ('vela', '#DDE6E8', True)),
        ('Navidad y pesebres', 'Pesebres, faroles y bolas de nieve', 'Ver Navidad', 'navidad.html', ('esfera', '#7A2E36', False)),
        ('Bolsos y sombrillas', 'Para llevar todos los días', 'Ver bolsos y sombrillas', 'bolsos-y-sombrillas.html', ('bolso', '#6E7F68', False))]
TONOS_CAT = ['#E8DCC6', '#E4D7CC', '#E9E3DC', '#F1E4C9', '#DDD5CA', '#EAD9CF', '#E6E0D4', '#E4DDD2', '#EBDAD6', '#DFE3DA']
VITRINA_HTML = '''  <section class="sec" aria-labelledby="s6">
    <p class="nota"><b>2</b><span>Consideración: por tipo de pieza</span><span>CTA: uno por categoría · «Ver todo» al pie, lleva a la tienda</span><span>Una sola fila que se desliza de lado, con flechas, también en escritorio (20/12/2026)</span><span>Con el scroll (escritorio): los arcos llegan de lado, uno tras otro; se levantan al pasar o enfocar</span></p>
    <div class="cab-vitrina">
      <div><h2 class="t" id="s6">Elige por tipo de pieza</h2>
      <p class="apoyo">En cada una puedes buscar por material, color y tamaño.</p></div>
    </div>
    <div class="carrusel">
    <ul class="arcos arcos-cat pista" id="pista-categorias">
%s    </ul>
    __FLECHAS__
    </div>
    <p class="ver-todo"><a href="tienda.html">Ver todos los artículos</a></p>
  </section>
''' % ''.join(
    '      <li style="--tono:%s;--i:%d"><a href="%s"><span class="arco"><span class="arco-t">%s</span><span class="arco-d">%s</span><span class="arco-img">%s</span></span><span class="arco-cta">%s</span></a></li>\n'
    % (TONOS_CAT[i], i, href, n, d, arte(*dib), cta) for i, (n, d, cta, href, dib) in enumerate(CATS))

VITRINA_HTML = VITRINA_HTML.replace('__FLECHAS__', _sitio.flechas('pista-categorias', 'categorías'))

VITRINA_CSS = '''/* 6 · Categorías por tipo con los arcos de la 4. Diez arcos (20/12/2026: llegaron del inventario Candelabros y
   portavelas, Navidad y pesebres, y Bolsos y sombrillas) en una sola fila que se desliza de lado, con flechas, en celular
   y en escritorio (pedido del negocio el 20/12/2026; antes, en escritorio, eran dos filas de cinco). En escritorio se ven
   cinco y un borde del sexto, para que se note que hay más. En celular no se anima (en un carrusel la entrada ligada al
   scroll no avanza). */
.cab-vitrina{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:var(--s2) var(--s5)}
.arcos-cat{display:flex;gap:var(--s3);overflow-x:auto;scroll-snap-type:x mandatory;margin:var(--s5) calc(var(--s4) * -1) 0;padding:var(--s4) var(--s4) var(--s2);scroll-padding:0 var(--s4);overscroll-behavior-x:contain}
.arcos-cat li{flex:0 0 44%;scroll-snap-align:start}
/* Flechas de los arcos (20/12/2026): van sobre el papel y no sobre una foto. La tinta translúcida de las demás galerías
   se veía gris turbio aquí y, en escritorio, la sección (overflow-x:clip) cortaba la mitad de la flecha que salía del
   borde. Van dentro del borde, en papel con filete, como un botón secundario; al pasar el cursor se llenan de tinta. */
#pista-categorias ~ .flechas button.flecha{background:var(--hueso);border-color:var(--perla);color:var(--tinta);box-shadow:0 2px 10px rgba(49,38,32,.12);-webkit-backdrop-filter:none;backdrop-filter:none}
#pista-categorias ~ .flechas button.flecha svg{filter:none}
@media (hover:hover){#pista-categorias ~ .flechas button.flecha:hover{background:var(--tinta);border-color:var(--tinta);color:var(--hueso)}}
@media (max-width:959px){.arcos-cat li{animation:none}}
.arcos-cat .arco{height:280px;padding-top:var(--s5)}
/* El texto arriba y la pieza en el espacio que queda debajo: la pieza nunca tapa el título ni la línea,
   aunque ocupen dos renglones (el 13/12/2026 se tapaban en pantallas medianas) */
.arcos-cat .arco-img{position:relative;left:auto;right:auto;bottom:auto;flex:1 1 0;min-height:0;width:84%;height:auto;margin-top:var(--s2)}
.arcos-cat .arco-img .recorte-img,.arcos-cat .arco-img svg{position:absolute;inset:0;width:100%;height:100%}
/* Al pie: «Ver todo», centrado. En reposo solo una línea de bajo contraste (el texto sí tiene contraste pleno);
   al pasar el puntero o enfocar con teclado se llena de color sólido. En pantallas táctiles, el relleno se ve al tocar */
.ver-todo{display:flex;justify-content:center;margin:var(--s6) 0 0}
.ver-todo a{display:inline-flex;align-items:center;justify-content:center;min-height:48px;min-width:200px;padding:0 var(--s6);font:500 1rem/1.25 var(--texto);letter-spacing:.005em;text-decoration:none;color:var(--tinta);background:transparent;border:1px solid var(--perla);border-radius:2px;transition:background-color var(--dur) var(--curva),border-color var(--dur) var(--curva),color var(--dur) var(--curva)}
@media (hover:hover){.ver-todo a:hover{background:var(--tinta);border-color:var(--tinta);color:var(--hueso)}}
.ver-todo a:focus-visible,.ver-todo a:active{background:var(--tinta);border-color:var(--tinta);color:var(--hueso)}
@media (prefers-reduced-motion:reduce){.ver-todo a{transition:none}}
.arcos-cat .arco-t{font-size:1.125rem}
@media (min-width:960px){
  .arcos-cat{margin:var(--s5) 0 0;padding:var(--s4) 0 var(--s2);scroll-padding:0}
  .arcos-cat li{flex:0 0 calc((100% - 5 * var(--s3)) / 5.35)}
  #pista-categorias ~ .flechas{--fl-centro:176px}
  .arcos-cat .arco{height:320px;padding:var(--s6) var(--s2) 0}
  .arcos-cat .arco-t{font-size:1.125rem}
  .arcos-cat .arco-d{font-size:.75rem}
  .arcos-cat .arco-img{width:90%}
  .arcos-cat .arco-cta{font-size:.875rem}
}

'''

VITRINA_JS = ''  # las flechas del diseño anterior ya no se usan


# ---------- 9 · Historias: rejilla de image-gallery ----------
GUIAS = [('Costumbres', 'El pesebre en casa', 'historia-pesebre.html', '#5E262D', ('figura', '#F4F2EE', False)),
         ('Costumbres', 'Cómo poner la mesa para recibir', 'historia.html', '#CFC5B8', ('centro', '#D9C7AE', False)),
         ('Origen', 'La forma del ánfora en el jarrón de hoy', 'historia-anfora.html', '#D9C7AE', ('anfora', '#F1EEE8', False)),
         ('Por comenzar', 'El primer jarrón de una casa', 'historia-primer-jarron.html', '#E8DCC6', ('panza', '#B8752A', True))]
FLECHA = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
GUIAS_HTML = '''  <section class="sec" aria-labelledby="s9">
    <p class="nota"><b>11</b><span>Confianza y búsqueda: contenido de la marca</span><span>CTA: Leer la guía · Ver todas las guías de diseño</span><span>Suave: la foto se oscurece y aparece «Leer la guía» al pasar o enfocar</span><span>4 fotos ≈ 40 KB, diferidas · 0 KB de JavaScript</span></p>
    <header class="guias-cab">
      <h2 class="t" id="s9">Historias</h2>
      <p class="apoyo">Guías para poner la mesa, empezar una casa y conocer de dónde viene cada forma.</p>
    </header>
    <ul class="guias">
%s    </ul>
    <p class="guias-pie"><a class="boton sec2" href="historias.html">Ver todas las guías de diseño</a></p>
  </section>
''' % ''.join(
    '      <li><a href="%s" style="--tono:%s"><span class="g-img">%s</span><span class="g-txt"><span class="g-tipo">%s</span>'
    '<span class="g-t">%s</span><span class="pendiente">[GUÍA PENDIENTE]</span><span class="g-mas">Leer la guía %s</span></span></a></li>\n'
    % (href, tono, arte(*dib), tipo, t, FLECHA) for tipo, t, href, tono, dib in GUIAS)

GUIAS_CSS = '''/* 9 · Historias: rejilla de image-gallery. Tarjetas cuadradas con la foto; al pasar el cursor o al enfocar se oscurecen
   y aparece «Leer la guía». El tipo y el título se ven siempre (en celular no hay cursor) y toda la tarjeta es el enlace. */
.guias-cab{text-align:center;max-width:48rem;margin-inline:auto}
.guias-cab .apoyo{margin-inline:auto}
.guias{list-style:none;margin:var(--s6) 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:var(--s3)}
.guias a{position:relative;display:block;aspect-ratio:1/1;border-radius:8px;overflow:hidden;background:var(--tono);color:var(--hueso);text-decoration:none}
.g-img{position:absolute;inset:0}
.g-img svg{position:absolute;left:22%;right:22%;top:5%;width:56%;height:58%;transition:transform 300ms cubic-bezier(.2,.7,.2,1)}
.guias a::after{content:"";position:absolute;inset:0;background:rgba(31,24,20,.5);opacity:0;transition:opacity 300ms}
.g-txt{position:absolute;inset:0;z-index:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:flex-start;gap:2px;padding:var(--s3);
  background:linear-gradient(0deg,rgba(31,24,20,.84) 0,rgba(31,24,20,.62) 40%,rgba(31,24,20,0) 68%)}
.g-tipo{font:500 .6875rem/1.3 var(--texto);letter-spacing:.14em;text-transform:uppercase;color:var(--champagne)}
.g-t{font:600 1.125rem/1.15 var(--titulo)}
.g-txt .pendiente{margin-top:2px;font-size:.6875rem}
.g-mas{display:inline-flex;align-items:center;gap:4px;margin-top:var(--s1);font-size:.8125rem;color:rgba(251,250,249,.85);opacity:0;transform:translateY(4px);transition:opacity 300ms,transform 300ms}
.g-mas svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.guias a:hover::after,.guias a:focus-visible::after{opacity:1}
.guias a:hover .g-mas,.guias a:focus-visible .g-mas{opacity:1;transform:none}
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){.guias a:hover .g-img svg{transform:scale(1.04)}}
.guias a:focus-visible{outline:2px solid var(--tinta);outline-offset:3px}
@media (hover:none){.g-mas{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.guias a::after,.g-mas,.g-img svg{transition:none}}
.guias-pie{text-align:center;margin-top:var(--s6)}
@media (min-width:960px){
  .guias{display:flex;flex-wrap:wrap;justify-content:center;gap:var(--s4);max-width:64rem;margin-inline:auto}
  .guias li{width:224px}
  .g-txt{padding:var(--s4)}
  .g-t{font-size:1.25rem}
}

'''


def bloque(texto, nombre, nuevo, ini_viejo, fin_viejo, css=False):
    """Pone `nuevo` entre los marcadores de `nombre`. Si aún no existen, reemplaza desde ini_viejo hasta fin_viejo.
    (Las secciones 7 y su guion se definen más abajo, antes de usarse.)"""
    a, b = ('/* %s:ini */' % nombre, '/* %s:fin */' % nombre) if css else ('<!-- %s:ini -->' % nombre, '<!-- %s:fin -->' % nombre)
    envuelto = a + '\n' + nuevo + b + '\n'
    if a in texto:
        i, j = texto.index(a), texto.index(b) + len(b) + 1
    else:
        i, j = texto.index(ini_viejo), texto.index(fin_viejo)
    return texto[:i] + envuelto + texto[j:]


# ---------- 7 · Estantería: piezas en repisas, viajan a su ficha y se agregan al carrito desde aquí ----------
# Mismo marco 2:3 que los dibujos de arte.py y la base en la misma línea (286 de 300): así se apoya en la repisa
# igual que las demás piezas. Con el marco anterior (40 40 120 200) la lámpara salía más alta y bajaba su repisa (13/12/2026).
LAMPARA_ARTE = ('<svg class="arte" viewBox="24 14.6 152 228" aria-hidden="true" focusable="false">'
                '<defs><radialGradient id="lampara-s"><stop offset="0" stop-color="#000" stop-opacity=".3"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>'
                '<ellipse cx="100" cy="233" rx="22" ry="4.5" fill="url(#lampara-s)"/>'
                '<path d="M92 232 H108 L112 224 Q124 200 116 176 Q110 160 104 150 H96 Q90 160 84 176 Q76 200 88 224 Z" fill="#EFE6DA" stroke="#C9B9A6"/>'
                '<rect x="98" y="126" width="4" height="26" fill="#3B2A20"/><path d="M68 128 L84 68 H116 L132 128 Z" fill="#EDE7DE" stroke="#B9AFA3"/></svg>')
# nombre, material, precio, precio antes, sello, ficha, dibujo
ESTANTE = [('Jarrón de cerámica blanca con asas', 'Cerámica', 189900, None, True, 'ficha-producto.html', arte('anfora', '#F1EEE8')),
           ('Lámpara de mesa con base de cerámica', 'Cerámica', 249900, None, False, 'ficha-lampara.html', LAMPARA_ARTE),
           ('Juego de 6 copas de vino', 'Vidrio', 149900, None, False, 'pieza-juego-de-6-copas-de-vino.html', arte('copa', '#DDE6E8', True)),
           ('Recipiente pequeño de cerámica', 'Cerámica', 79900, 99900, False, 'pieza-recipiente-pequeno-de-ceramica.html', arte('cuenco', '#D9C7AE'))]


def pesos(n):
    return '$' + format(n, ',').replace(',', '.')


def tarjeta_estante(nombre, material, precio, antes, sello, href, dibujo):
    e = estado_pieza(nombre)  # el catálogo manda
    antes, agotada = e['antes'] or antes, e['agotada']
    precio_html = '<strong>%s</strong>' % pesos(precio)
    if antes and not agotada:
        precio_html = ('<strong>%s</strong><s><span class="sr">Antes </span>%s</s><span class="oferta">−%d %%</span>'
                       % (pesos(precio), pesos(antes), round((antes - precio) * 100 / antes)))
    chips = ('<span class="chip-estado chip-oferta" aria-hidden="true">Precio especial</span>' if antes and not agotada else '') \
        + ('<span class="chip-estado chip-pocas" aria-hidden="true">Quedan pocas</span>' if e['pocas'] else '') \
        + ('<span class="chip-estado chip-agotada">Agotada</span>' if agotada else '')
    abajo = ('<span class="pocas-txt">%s</span>' % texto_unidades(e['unidades']) if e['pocas'] and not agotada else '')
    boton = ('<a class="agregar" href="%s#aviso-llegada">Avisarme cuando llegue</a>' % href if agotada else
             '<button type="button" class="agregar" data-nombre="%s" data-precio="%d"%s>Agregar al carrito</button>' % (nombre, precio, ' data-unidades="%d"' % e['unidades'] if e['pocas'] else ''))
    fav = (('<button type="button" class="fav" data-fav="%s" data-nombre="%s" aria-pressed="false" aria-label="Guardar %s en favoritos"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">' + _sitio.CORAZON + '</svg></button>') % (href, nombre, nombre))
    return ('        <li class="tarjeta%s"><a href="%s"><span class="foto">%s%s%s</span><h3>%s</h3><span class="meta">%s</span><span class="precio">%s</span>%s</a>%s%s</li>\n'
            % (' agotada' if agotada else '', href, '<span class="sello">Exclusivo</span>' if sello else '', '<span class="chips">%s</span>' % chips if chips else '', dibujo,
               nombre, material, precio_html, abajo, fav, boton))


# ---------- 4 · Lo nuevo: galería con scroll vertical. Foto quieta a la izquierda, piezas que pasan a la derecha ----------
from catalogo import NUEVAS, clave as clave_cat
NUEVO = [('Ave de porcelana azul', 94900, 'pieza-ave-de-porcelana-azul.html', ('figura', '#C9D6E3'), False),
         ('Jarrón de vidrio ámbar', 129900, 'pieza-jarron-de-vidrio-ambar.html', ('panza', '#B8752A', True), False),
         ('Centro de mesa con flores', 129900, 'pieza-centro-de-mesa-con-flores.html', ('centro', '#D9C7AE'), True),
         ('Cuenco para servir', 69900, 'pieza-cuenco-para-servir.html', ('cuenco', '#D9C7AE'), False),
         ('Ave de porcelana blanca', 89900, 'pieza-ave-de-porcelana-blanca.html', ('figura', '#F4F2EE'), True),
         ('Bandeja con florero', 99900, 'pieza-bandeja-con-florero.html', ('flores', '#DDE6E8', True), False)]
assert [clave_cat(n) for n, *_ in NUEVO] == NUEVAS, 'Lo nuevo del inicio debe coincidir con catalogo.NUEVAS'
EN_INICIO = 4  # en celular, la cuadrícula del inicio muestra solo las 4 más recientes; el resto está en lo-nuevo.html
# En escritorio van todas las de NUEVAS, en una columna con scroll vertical propio, del alto de la foto (15/12/2026, a pedido
# del negocio: «Las de la derecha deben tener un scroll vertical interno»). Antes: las 4 más recientes en 2 × 2, sin scroll propio


def tarjeta_nueva(nombre, precio, href, dibujo, sello, mas=False):
    e = estado_pieza(nombre)  # el catálogo manda: oferta, quedan pocas, agotada
    antes, agotada = e['antes'], e['agotada']
    precio_html = '<strong>%s</strong>' % pesos(precio)
    if antes and not agotada:
        precio_html += '<s><span class="sr">Antes </span>%s</s><span class="oferta">−%d %%</span>' % (pesos(antes), round((antes - precio) * 100 / antes))
    chips = ('<span class="chip-estado chip-oferta" aria-hidden="true">Precio especial</span>' if antes and not agotada else '') \
        + ('<span class="chip-estado chip-pocas" aria-hidden="true">Quedan pocas</span>' if e['pocas'] else '') \
        + ('<span class="chip-estado chip-agotada">Agotada</span>' if agotada else '')
    abajo = ('<span class="agotado-txt"><b>Suscríbete</b> para que te avisemos cuando llegue</span>' if agotada else
             '<span class="pocas-txt">%s</span>' % texto_unidades(e['unidades']) if e['pocas'] else '')
    fav = (('<button type="button" class="fav" data-fav="%s" data-nombre="%s" aria-pressed="false" aria-label="Guardar %s en favoritos"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">' + _sitio.CORAZON + '</svg></button>') % (href, nombre, nombre))
    return ('        <li class="nueva%s"><a href="%s%s"><span class="nuevo-foto">%s%s%s</span><h3>%s</h3><span class="nuevo-precio">%s</span>%s</a>%s</li>\n'
            % ((' agotada' if agotada else '') + (' nueva-mas' if mas else ''), href, '#aviso-llegada' if agotada else '',
               '<span class="sello">Exclusivo</span>' if sello else '', '<span class="chips">%s</span>' % chips if chips else '',
               arte(*dibujo), nombre, precio_html, abajo, fav))


# La foto: [FOTO] las piezas nuevas juntas en una casa. En el prototipo, sus dibujos sobre una mesa
ESCENA_NUEVO = [(('panza', '#B8752A', True), 9, 46), (('centro', '#D9C7AE'), 33, 28), (('figura', '#C9D6E3'), 58, 30), (('flores', '#DDE6E8', True), 75, 40)]
ESCENA_NUEVO_HTML = ''.join('<span class="pz" style="left:%d%%;height:%d%%">%s</span>' % (x, h, arte(*dib)) for dib, x, h in ESCENA_NUEVO)

NUEVO_HTML = """  <section class="sec sec-nuevo" aria-labelledby="s-nuevo">
    <p class="nota"><b>4</b><span>Consideración: lo nuevo</span><span>CTA: Lo quiero todo (sobre la foto, lleva a Lo nuevo) · una por pieza</span><span>Suave: la pieza se acerca un poco al pasar o enfocar</span><span>Escritorio: las piezas van en una columna con scroll vertical propio, del alto de la foto (todas las nuevas); celular: las 4 más recientes debajo de la foto, sin scroll propio</span><span>1 foto ≈ 120 KB + 6 recortes ≈ 25 KB c/u (4 en celular), diferidos · 0 KB de JavaScript</span></p>
    <div class="cab-nuevo">
      <h2 class="t" id="s-nuevo">Lo nuevo</h2>
      <p class="apoyo">Las piezas que acaban de llegar a la tienda. <span class="pendiente">[POR CONFIRMAR: cada cuánto llegan piezas nuevas]</span></p>
    </div>
    <div class="nuevo">
      <div class="nuevo-escena">
        <span class="pendiente nuevo-foto-nota">[FOTO: las piezas nuevas juntas, puestas en una casa]</span>
        <span class="mesa" aria-hidden="true"></span>%s
        <a class="nuevo-cta" href="lo-nuevo.html" aria-label="Lo quiero todo: ver todo lo nuevo">Lo quiero todo</a>
      </div>
      <ul class="nuevo-lista">
%s      </ul>
    </div>
  </section>
""" % (ESCENA_NUEVO_HTML, ''.join(tarjeta_nueva(*x, mas=i >= EN_INICIO) for i, x in enumerate(NUEVO)))

NUEVO_CSS = """/* 3 · Lo nuevo: títulos centrados; debajo, una foto grande con «Lo quiero todo» y las piezas más recientes (2 por fila).
   Escritorio (15/12/2026, a pedido del negocio): la foto a la izquierda y, a la derecha, todas las piezas nuevas en una columna
   con scroll vertical propio, del alto de la foto; la sección cabe en una pantalla. La barra de scroll se ve (delgada) y la
   última fila queda cortada en el borde: así se nota que hay más. Al llegar al final, la rueda sigue bajando la página
   (overscroll-behavior normal: no atrapa). Celular: la foto arriba y las 4 más recientes debajo, sin scroll propio (un scroll
   dentro de otro, con el dedo, atrapa la página). Sin JavaScript.
   (Reemplazado el 15/12/2026: en escritorio, las 4 más recientes en 2 × 2 y la foto del mismo alto que la cuadrícula.) */
.nueva-mas{display:none}
.cab-nuevo{text-align:center}
.cab-nuevo .apoyo{margin-inline:auto}
.nuevo{display:grid;gap:var(--s5);margin-top:var(--s5)}
.nuevo-escena{position:relative;aspect-ratio:1;overflow:hidden;border-radius:4px;background:linear-gradient(180deg,#E9DCC8 0%,#DCCBB3 72%,#CDB89C 100%)}
.nuevo-escena .mesa{position:absolute;left:0;right:0;bottom:0;height:24%;background:linear-gradient(180deg,#6B5240,#4A3628);box-shadow:0 -1px 0 #7E644F}
.nuevo-escena .pz{position:absolute;bottom:21%;display:block;aspect-ratio:2/3}
.nuevo-escena .pz .arte{display:block;width:100%;height:100%}
.nuevo-foto-nota{position:absolute;left:var(--s3);top:var(--s3);z-index:2}
.nuevo-cta{position:absolute;right:var(--s4);bottom:var(--s4);z-index:2;display:inline-flex;align-items:center;min-height:48px;padding:0 var(--s5);background:var(--hueso);color:var(--tinta);border:1px solid var(--hueso);font:500 1rem/1.25 var(--texto);letter-spacing:.005em;text-decoration:none;transition:background-color var(--dur) var(--curva),color var(--dur) var(--curva),border-color var(--dur) var(--curva)}
@media (hover:hover){.nuevo-cta:hover{background:var(--tinta);border-color:var(--tinta);color:var(--hueso)}}
.nuevo-cta:focus-visible,.nuevo-cta:active{background:var(--tinta);border-color:var(--tinta);color:var(--hueso);outline-color:var(--hueso)}
.nuevo-lista{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s5) var(--s3)}
.nueva{position:relative}
.nueva:has(.fav) .chips{top:60px}
.nueva a{display:block;text-decoration:none;color:inherit}
.nuevo-foto{position:relative;display:flex;align-items:flex-end;justify-content:center;aspect-ratio:4/5;padding:0 var(--s2) 10%;overflow:hidden;border-radius:4px;background:#F6F4F1}
.sec-nuevo .nueva .nuevo-foto{background:var(--placa)}
.nuevo-foto .arte{position:relative;z-index:1;display:block;height:84%;width:auto;max-width:100%;transition:transform 400ms var(--curva)}
.nuevo-foto .chips{top:var(--s2);right:var(--s2);margin:0}
.nuevo-foto .sello{position:absolute;left:var(--s2);top:var(--s2);z-index:2;font:500 .75rem/1.4 var(--texto);letter-spacing:.1em;text-transform:uppercase;background:var(--hueso);border:1px solid var(--tinta);padding:2px 6px;border-radius:2px}
.nueva h3{margin-top:var(--s3);font:600 1.25rem/1.2 var(--titulo)}
.nuevo-precio{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px var(--s2);margin-top:var(--s1);font-variant-numeric:tabular-nums}
.nuevo-precio strong{font-weight:600;font-size:1.0625rem;color:var(--tinta)}
.nuevo-precio s{font-size:.9375rem;color:var(--cafe-humo)}
.nuevo-precio .oferta{font-size:.875rem;font-weight:500;color:var(--borgona)}
.nueva .pocas-txt,.nueva .agotado-txt{display:block;margin-top:2px;font-size:.875rem}
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){.nueva a:hover .arte{transform:scale(1.05)}}
.nueva a:focus-visible{outline:2px solid var(--tinta);outline-offset:4px}
.nueva.agotada .arte{opacity:.5;filter:grayscale(.6)}
@media (min-width:960px){
  .nuevo{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:var(--s7);align-items:stretch;height:clamp(34rem,calc(100svh - 12rem),50rem)}
  .nuevo-escena{aspect-ratio:auto;height:100%;min-height:0}
  /* el relleno de 6 px deja ver el contorno del foco (outline-offset 4 px) en los bordes; el margen negativo lo compensa */
  .nuevo-lista{gap:var(--s6) var(--s4);align-content:start;height:calc(100% + 12px);margin:-6px 0 -6px -6px;padding:6px var(--s3) 6px 6px;overflow-y:auto;scrollbar-width:thin;scrollbar-color:var(--cafe-humo) transparent;scrollbar-gutter:stable}
  .nueva-mas{display:block}
}
@media (prefers-reduced-motion:reduce){.nuevo-foto .arte,.nuevo-cta{transition:none}.nueva a:hover .arte,.nueva a:focus-visible .arte{transform:none}}

"""


ESTANTE_HTML = '''  <section class="sec sec-estante" aria-labelledby="s7">
    <p class="nota"><b>9</b><span>Decisión: ver la pieza y llevarla</span><span>CTA: Agregar al carrito · Ver toda la selección</span><span>Suave: la pieza viaja a su ficha</span><span>4 recortes ≈ 25 KB · ≈ 2 KB de JavaScript</span></p>
    <div class="cab-estante">
      <div><h2 class="t" id="s7">Piezas de la selección</h2>
      <p class="apoyo">Mírala de cerca, ponla en tu carrito y recíbala en tu ciudad.</p></div>
      <a class="enlace" href="categoria.html">Ver toda la selección</a>
    </div>
    <ul class="rejilla estanteria">
%s    </ul>
    <div class="aviso-carrito" hidden><span></span><a href="carrito.html">Ver el carrito</a></div>
    <p class="sr" role="status" id="estado-estante"></p>
    <p class="envio-meta">Envío gratis desde %s <span class="pendiente">[POR CONFIRMAR: cobertura]</span></p>
  </section>
''' % (''.join(tarjeta_estante(*x) for x in ESTANTE), pesos(_sitio.ENVIO_GRATIS))

ESTANTE_CSS = '''/* 7 · Estantería: las piezas en repisas, como en las categorías. Al tocar una, viaja a su ficha (View Transitions);
   «Agregar al carrito» la guarda sin salir del inicio y dice cuánto falta para el envío gratis. */
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.cab-estante{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:var(--s2) var(--s5)}
.sec-estante .rejilla{--hueco:var(--s3);list-style:none;margin:var(--s6) 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s7) var(--hueco)}
.sec-estante .tarjeta{display:flex;flex-direction:column;text-align:center}
.sec-estante .tarjeta>a{flex:1;display:flex;flex-direction:column;text-decoration:none;color:var(--tinta)}
.sec-estante .foto{position:relative;display:flex;align-items:flex-end;justify-content:center;aspect-ratio:4/5;min-height:0;padding:var(--s3) var(--s2) 0;background:none;font-size:inherit}
/* min-height:0: el recuadro mide lo que dice su proporción y el dibujo se ajusta a él; sin esto, un dibujo más alto estira
   su tarjeta y su repisa queda más abajo que las vecinas */
/* Placa de dirección de arte (solo «Lo nuevo»; en el estante la pieza se apoya en la repisa): fondo cálido y sombra de contacto */
.sec-nuevo .nuevo-foto::before{content:"";position:absolute;left:20%;width:60%;bottom:calc(10% - 9px);height:18px;z-index:0;pointer-events:none;background:radial-gradient(closest-side,rgba(49,38,32,.22),transparent)}
/* La repisa: una tabla de madera clara con sombra, continua entre piezas vecinas */
.sec-estante .foto::after{content:"";position:absolute;left:calc(var(--hueco) / -2 - 1px);right:calc(var(--hueco) / -2 - 1px);top:100%;height:16px;
  background:linear-gradient(to bottom,#E2DDD6 0,#FBFAF9 8px,#fff 8px,#E7E2DB 16px);box-shadow:0 1px 0 rgba(49,38,32,.06),0 20px 22px -14px rgba(49,38,32,.36)}
.sec-estante .arte{position:relative;z-index:1;display:block;height:100%;width:auto;max-width:100%;translate:0 7px;transition:translate var(--dur) var(--curva)}
.sec-estante .tarjeta a:hover .arte{translate:0 3px}
.sec-estante .sello{position:absolute;left:0;top:0;z-index:2;font:500 .75rem/1.4 var(--texto);letter-spacing:.1em;text-transform:uppercase;background:var(--hueso);border:1px solid var(--tinta);padding:2px 6px;border-radius:2px}
.sec-estante h3{margin-top:calc(16px + var(--s4));font-size:1.25rem;line-height:1.2}
.sec-estante .tarjeta a:hover h3{text-decoration:underline;text-underline-offset:3px}
.sec-estante .meta{display:block;font-size:.9375rem;color:var(--cafe-humo);margin-top:2px}
.sec-estante .precio{display:flex;flex-wrap:wrap;justify-content:center;align-items:baseline;gap:2px var(--s2);margin-top:var(--s1);font-variant-numeric:tabular-nums}
.sec-estante .precio strong{font-weight:600;font-size:1.0625rem}
.sec-estante .precio s{font-size:.9375rem;color:var(--cafe-humo)}
.sec-estante .oferta{font-size:.875rem;font-weight:500;color:var(--hueso);background:var(--borgona);padding:4px 9px;border-radius:2px}
/* Estados de la pieza (catálogo único): oferta, quedan pocas, agotada. Iguales a los de la tienda y la ficha */
span.chips{position:absolute;right:var(--s2);top:var(--s2);z-index:2;display:flex;flex-direction:column;align-items:flex-end;gap:4px}
.chip-estado{font:500 .8125rem/1.3 var(--texto);padding:4px 9px;border-radius:2px;white-space:nowrap}
.chip-oferta{background:var(--borgona);color:var(--hueso)}
.chip-pocas{background:#F7EAD6;color:#8A4F0E;border:1px solid #E2C9A6}
.chip-agotada{background:#E6E3DF;color:#5F5953;border:1px solid #BBB2A8}
.pocas-txt{display:block;font-size:.8125rem;color:#7A5A1E;margin-top:2px}
.agotado-txt{display:block;font-size:.8125rem;color:#8E2B33;margin-top:2px}
.sec-estante .chips{top:0;right:0}
.sec-estante .tarjeta.agotada .arte{opacity:.5;filter:grayscale(.6)}
a.agregar{display:inline-flex;align-items:center;justify-content:center;text-decoration:none}
.agregar{margin-top:var(--s3);min-height:44px;padding:0 var(--s3);border:1px solid var(--tinta);border-radius:2px;background:transparent;color:var(--tinta);font:500 .9375rem/1.2 var(--texto);letter-spacing:.005em;cursor:pointer;transition:background-color var(--dur) var(--curva),color var(--dur) var(--curva)}
.agregar:hover{background:var(--oatmeal)}
.agregar.lista{background:var(--tinta);color:var(--hueso)}
.aviso-carrito{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:var(--s2) var(--s4);margin-top:var(--s6);padding:var(--s3) var(--s4);background:var(--suave);border-left:3px solid var(--tinta)}
.aviso-carrito[hidden]{display:none}
.aviso-carrito a{display:inline-flex;align-items:center;min-height:44px;font-weight:500}
.envio-meta{margin-top:var(--s4);text-align:center;font-size:.875rem;color:var(--cafe-humo)}
@view-transition{navigation:auto}
::view-transition-group(pieza){animation-duration:550ms;animation-timing-function:cubic-bezier(.2,.7,.2,1)}
::view-transition-old(pieza),::view-transition-new(pieza){width:100%;height:100%;object-fit:contain}
@media (prefers-reduced-motion:reduce){@view-transition{navigation:none}.sec-estante .arte,.agregar{transition:none}}
@media (min-width:640px){.sec-estante .rejilla{--hueco:var(--s4)}}
@media (min-width:960px){.sec-estante .rejilla{--hueco:var(--s5);grid-template-columns:repeat(4,minmax(0,1fr))}}

'''

ESTANTE_CABEZA = '''<script>
/* Al volver de una ficha, la pieza regresa a su lugar en la repisa */
addEventListener('pagereveal', e => {
  if (e.viewTransition) { e.viewTransition.ready.catch(() => {}); e.viewTransition.finished.catch(() => {}); }   // si el navegador cancela la transición, no es un error
  const de = window.navigation && navigation.activation && navigation.activation.from;
  if (!e.viewTransition || !de) return;
  const archivo = de.url.split('/').pop().split(/[?#]/)[0];
  if (!/^(pieza-|ficha-|lampara-)/.test(archivo)) return;
  const arte = document.querySelector('.sec-estante .tarjeta a[href="' + archivo + '"] .arte'); if (!arte) return;
  arte.style.viewTransitionName = 'pieza';
  const limpiar = () => arte.style.viewTransitionName = '';
  e.viewTransition.finished.then(limpiar, limpiar);
});
</script>
'''

ESTANTE_JS = '''<script>
// Sección 7: la pieza tocada es la que viaja a su ficha; «Agregar al carrito» la guarda en el mismo carrito de la ficha y del pago
(() => {
  const sec = document.querySelector('.sec-estante'); if (!sec) return;
  const aviso = sec.querySelector('.aviso-carrito'), estado = document.getElementById('estado-estante');
  sec.addEventListener('click', e => {
    const a = e.target.closest('.tarjeta a');
    if (a) {
      sec.querySelectorAll('.arte').forEach(x => x.style.viewTransitionName = '');
      const arte = a.querySelector('.arte'); if (arte) arte.style.viewTransitionName = 'pieza';
      return;
    }
    const b = e.target.closest('.agregar'); if (!b) return;
    const C = window.hqhCarrito, item = { nombre: b.dataset.nombre, variante: '', precio: +b.dataset.precio, cantidad: 1 };
    // Con pocas unidades, no deja agregar más de las que hay (el carrito común avisa a la cabecera)
    const tope = +b.dataset.unidades || Infinity, carro = C.sumar(item, tope);
    if (!carro) {
      const aviso_tope = `Ya tienes en el carrito ${tope === 1 ? 'la única unidad que queda' : `las ${tope} unidades que quedan`} de ${item.nombre}.`;
      aviso.querySelector('span').textContent = aviso_tope; aviso.hidden = false; estado.textContent = aviso_tope; return;
    }
    const n = C.piezas(carro);
    const texto = `Agregó ${item.nombre}. ${n} ${n === 1 ? 'pieza' : 'piezas'} en el carrito. ${C.avisoEnvio(C.subtotal(carro))}`;
    b.textContent = 'Agregada'; b.classList.add('lista');
    clearTimeout(b.t); b.t = setTimeout(() => { b.textContent = 'Agregar al carrito'; b.classList.remove('lista'); }, 1300);
    aviso.querySelector('span').textContent = texto; aviso.hidden = false;
    estado.textContent = texto;
  });
})();
</script>
'''

# ---------- 8 · Materiales: calidad que se ve de cerca ----------
import random
_r = random.Random(7)  # siempre las mismas motas
MOTAS = ''.join('<circle cx="%d" cy="%d" r="%.1f" fill="%s" fill-opacity="%.2f"/>'
                % (_r.randint(0, 800), _r.randint(0, 450), _r.uniform(.8, 2.6), _r.choice(['#7A6650', '#5B4632', '#9C8467']), _r.uniform(.35, .8))
                for _ in range(260))
TEXTURAS = {
    'porcelana': ('<defs><linearGradient id="mt-pf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F7F5F1"/><stop offset="1" stop-color="#DCD5CB"/></linearGradient>'
                  '<radialGradient id="mt-pb" cx="62%" cy="36%" r="60%"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#F1EEE8"/><stop offset="1" stop-color="#CBC2B6"/></radialGradient></defs>'
                  '<rect width="800" height="450" fill="url(#mt-pf)"/>'
                  '<path d="M240 470 C 290 260, 420 110, 650 84 C 770 70, 850 120, 870 170 L 870 470 Z" fill="url(#mt-pb)"/>'
                  '<path d="M330 470 C 372 300, 474 186, 660 146" fill="none" stroke="#FFFFFF" stroke-width="12" stroke-opacity=".85" stroke-linecap="round"/>'
                  '<path d="M240 470 C 290 268, 418 118, 646 90" fill="none" stroke="#A99C8D" stroke-opacity=".4" stroke-width="2"/>'),
    'ceramica': ('<defs><linearGradient id="mt-cf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E3D4BE"/><stop offset="1" stop-color="#C9B49A"/></linearGradient></defs>'
                 '<rect width="800" height="450" fill="url(#mt-cf)"/>' + MOTAS +
                 '<path d="M-20 360 C 200 300, 520 300, 820 380" fill="none" stroke="#F4ECDF" stroke-width="10" stroke-opacity=".7"/>'),
    'vidrio': ('<defs><linearGradient id="mt-vf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4B382B"/><stop offset="1" stop-color="#2C1F18"/></linearGradient>'
               '<radialGradient id="mt-va" cx="45%" cy="45%" r="60%"><stop offset="0" stop-color="#F2C27C"/><stop offset=".6" stop-color="#C98A3A"/><stop offset="1" stop-color="#8E5A22"/></radialGradient></defs>'
               '<rect width="800" height="450" fill="url(#mt-vf)"/>'
               '<ellipse cx="400" cy="250" rx="300" ry="230" fill="url(#mt-va)" fill-opacity=".85"/>'
               '<path d="M150 210 C 210 90, 360 40, 520 60" fill="none" stroke="#FFF6E6" stroke-width="7" stroke-opacity=".75" stroke-linecap="round"/>'
               '<ellipse cx="560" cy="300" rx="60" ry="22" fill="#FFF6E6" fill-opacity=".25" transform="rotate(-20 560 300)"/>'),
    'tela': ('<defs><linearGradient id="mt-tf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6ECE6"/><stop offset="1" stop-color="#E9D6CC"/></linearGradient>'
             '<radialGradient id="mt-tp" cx="50%" cy="30%" r="70%"><stop offset="0" stop-color="#F7E4DD"/><stop offset="1" stop-color="#D9A9A0"/></radialGradient>'
             '<radialGradient id="mt-tc" cx="50%" cy="30%" r="70%"><stop offset="0" stop-color="#FBEBC8"/><stop offset="1" stop-color="#E2BE7E"/></radialGradient></defs>'
             '<rect width="800" height="450" fill="url(#mt-tf)"/>'
             + ''.join('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="url(#%s)" transform="rotate(%d %d %d)"/>' % (x, y, rx, ry, g, a, x, y)
                       for x, y, rx, ry, g, a in [(250, 260, 210, 120, 'mt-tp', -24), (520, 230, 230, 130, 'mt-tc', 18), (390, 380, 220, 110, 'mt-tp', 4), (660, 400, 190, 100, 'mt-tp', -12)])
             + '<path d="M140 250 C 240 230, 330 250, 420 290 M430 220 C 520 200, 610 210, 700 250 M300 380 C 380 370, 450 380, 520 400" fill="none" stroke="#FFFFFF" stroke-opacity=".5" stroke-width="3"/>'),
}
MATERIALES = [('porcelana', 'Porcelana', 'Esmalte liso, de brillo suave.', 'Ver piezas de porcelana', 'porcelanas.html', True),
              ('ceramica', 'Cerámica', 'Más gruesa, con una textura que se siente al tacto.', 'Ver piezas de cerámica', 'categoria.html', False),
              ('vidrio', 'Vidrio', 'Soplado y liso, transparente o en ámbar, como los jarrones.', 'Ver piezas de vidrio', 'decoracion.html', False),
              ('cristal', 'Cristal', 'Tallado en facetas que reparten la luz, como las copas.', 'Ver cristalería', 'mesa-cristaleria.html', False)]
def mat_img(clave):
    """La foto de detalle del material (fotos/escenas/mat-<clave>) o, si no hay, su textura dibujada."""
    ruta = fotos._local('escenas', 'mat-' + clave)
    if ruta:
        return '<img src="%s" alt="" loading="lazy" decoding="async" data-clave="mat-%s" data-escena>' % (ruta, clave)
    return ('<svg viewBox="0 0 800 450" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">%s</svg>'
            % (TEXTURAS.get(clave) or TEXTURAS['vidrio']))  # el cristal usa la textura del vidrio


MAT_HTML = '''  <section class="sec sec-mat" aria-labelledby="s-mat">
    <p class="nota"><b>10</b><span>Deseo y confianza: el material</span><span>CTA: uno por material</span><span>Con el scroll: al bajar, cada foto se acerca al material</span><span>4 fotos de detalle ≈ 60 KB c/u, diferidas · 0 KB de JavaScript</span></p>
    <div class="mat">
      <div class="mat-txt">
        <h2 class="t" id="s-mat">Calidad que se ve de cerca</h2>
        <p class="apoyo">Mira de cerca el esmalte, el vidrio soplado y las facetas del cristal antes de elegir.</p>
        <p class="mat-nota">El material exacto de cada pieza está en su ficha. <span class="pendiente">[EJEMPLO: fotos de detalle generadas con IA; se cambian por las de las piezas reales]</span></p>
      </div>
%s    </div>
  </section>
''' % ''.join(
    '      <a class="mat-t%s" href="%s"><span class="mat-img">%s</span>'
    '<span class="mat-cap"><span class="mat-n">%s</span><span class="mat-d">%s</span><span class="mat-cta">%s</span></span></a>\n'
    % (' grande' if grande else '', href, mat_img(clave), n, d, cta) for clave, n, d, cta, href, grande in MATERIALES)

MAT_CSS = '''/* 8 · Materiales: fotos de detalle de cada material, como «Materials and details» del video.
   Texto a la izquierda, porcelana grande a la derecha y los otros tres debajo. Paralaje suave solo con transform. */
.mat{display:grid;gap:var(--s3)}
.mat-txt{padding-bottom:var(--s3)}
.mat-nota{margin-top:var(--s3);font-size:.875rem;color:#5E4C42}
.mat-t{position:relative;display:block;overflow:clip;border-radius:8px;aspect-ratio:16/10;text-decoration:none;color:var(--tinta);background:var(--suave)}
.mat-img{position:absolute;inset:-8% 0;display:block}
.mat-img svg,.mat-img img{width:100%;height:100%;display:block;object-fit:cover}
.mat-cap{position:absolute;left:var(--s3);right:var(--s3);bottom:var(--s3);max-width:300px;display:flex;flex-direction:column;gap:2px;padding:var(--s3);background:var(--hueso);border-radius:6px;box-shadow:0 8px 20px rgba(20,14,10,.16)}
.mat-n{font:600 1.25rem/1.15 var(--titulo)}
.mat-d{font-size:.875rem;color:#5E4C42}
.mat-cta{margin-top:var(--s1);font-size:.875rem;font-weight:500;text-decoration:underline;text-underline-offset:3px}
.mat-t:hover .mat-cta{text-decoration-thickness:2px}
.mat-t:focus-visible{outline:2px solid var(--tinta);outline-offset:3px}
@supports (animation-timeline:view()){
  @media (prefers-reduced-motion:no-preference){
    /* overflow:clip y no hidden: hidden convierte la tarjeta en contenedor de scroll y el paralaje no avanzaría */
    /* «De cerca»: al bajar, la foto se acerca al material (zoom ligado al scroll) */
    .mat-img{animation:acercar linear both;animation-timeline:view();animation-range:cover 0% cover 100%}
    @keyframes acercar{from{transform:scale(1.02)}to{transform:scale(1.18)}}
  }
}
@media (min-width:640px){
  .mat{grid-template-columns:1fr 1fr}
  .mat-txt,.mat-t.grande{grid-column:1 / -1}
  .mat-t{aspect-ratio:4/3}
  .mat-t:last-child{grid-column:1 / -1;aspect-ratio:16/7}
}
@media (min-width:960px){
  .mat{grid-template-columns:repeat(3,1fr)}
  .mat-txt{grid-column:1;grid-row:1;align-self:center;padding:0 var(--s5) 0 0}
  .mat-t.grande{grid-column:2 / 4;grid-row:1;aspect-ratio:16/9}
  .mat-t,.mat-t:last-child{grid-column:auto;aspect-ratio:4/3}
}

'''


# ---------- 5 · Testimonios: tarjetas que pasan solas (infinite-moving-cards, adaptado) ----------
# Reseñas DE EJEMPLO para el diseño: el inicio solo las publica cuando sean reales y con permiso.
# (estrellas, título, texto, pieza, ficha, ciudad, nombre)
RESENAS = [
    (5, 'Llegó entera y bien empacada', 'Pedí el jarrón con asas para Medellín. Venía en caja, con papel de seda, y es igual al de la foto.',
     'Jarrón de cerámica blanca con asas', 'ficha-producto.html', 'Medellín', 'Carolina R.'),
    (5, 'La mesa quedó lista para la visita', 'Compré la vajilla blanca y las copas. Combinan entre sí y no tuve que buscar nada más.',
     'Vajilla de 16 piezas blanca', 'pieza-vajilla-de-16-piezas-blanca.html', 'Bogotá', 'Andrés P.'),
    (3, 'Una copa llegó despicada', 'La caja venía golpeada y una de las seis copas tenía el borde despicado. Me la cambiaron, pero tardó más de lo que esperaba.',
     'Juego de 6 copas de vino', 'pieza-juego-de-6-copas-de-vino.html', 'Barranquilla', 'Felipe S.'),
    (4, 'Bonita, más pequeña de lo que imaginé', 'La escultura es preciosa, pero la imaginaba más grande. Las medidas estaban en la ficha; debí mirarlas mejor.',
     'Escultura curva blanca', 'pieza-escultura-curva-blanca.html', 'Cali', 'Mariana G.'),
    (5, 'Llegó bien hasta Pereira', 'La mandé directo a la casa de mi mamá como regalo de Navidad y le llegó bien embalada.',
     'Ave de porcelana blanca', 'pieza-ave-de-porcelana-blanca.html', 'Pereira', 'Juliana T.'),
    (5, 'Nadie cree que sean de tela', 'Llevo meses con el ramo en la entrada y sigue igual. Todos preguntan si son naturales.',
     'Ramo de flores rosa y champaña', 'pieza-ramo-de-flores-rosa-y-champana.html', 'Bucaramanga', 'Diana C.'),
]


# En el inicio, solo reseñas de 3 estrellas o más. Las de 1 y 2 no se esconden: siguen en la ficha de cada pieza,
# con la respuesta de la tienda [POR CONFIRMAR: política de reseñas]
MIN_ESTRELLAS = 3
RESENAS_INICIO = [r for r in RESENAS if r[0] >= MIN_ESTRELLAS]


def tarjeta_resena(n, titulo, texto, pieza, href, ciudad, nombre):
    respuesta = ('<p class="testi-resp"><b>Respuesta de la tienda:</b> <span class="pendiente">[RESPUESTA REAL PENDIENTE]</span></p>' if n <= 3 else '')
    return ('        <li class="testi-t"><span class="testi-estrellas" role="img" aria-label="%d de 5 estrellas">%s<span class="vacias">%s</span></span>'
            '<h3 class="testi-titulo">%s</h3><p class="testi-texto">%s</p>%s'
            '<p class="testi-tags"><a href="%s">%s</a><span>%s</span></p>'
            '<p class="testi-nombre">%s <span class="pendiente">[RESEÑA REAL PENDIENTE]</span></p></li>\n'
            % (n, '★' * n, '★' * (5 - n), titulo, texto, respuesta, href, pieza, ciudad, nombre))


# Las reseñas van quietas (decisión D1 del 07/12/2026): se pasan con las flechas comunes o deslizando
TESTI_HTML = """  <section class="sec sec-testi" aria-labelledby="s-testi">
    <p class="nota"><b>5</b><span>Confianza: lo que dicen otros clientes</span><span>CTA: la pieza de cada reseña</span><span>Pasan solas, despacio y sin fin; se detienen con el cursor, el foco o el dedo, y quedan quietas si se pidió menos movimiento</span><span>0 imágenes · usa la galería común del sitio</span></p>
    <div class="testi-cab">
      <div><h2 class="t" id="s-testi">Lo que dicen quienes ya compraron</h2>
      <p class="apoyo">Una muestra de lo que dicen quienes ya compraron. En la ficha de cada pieza están todas sus reseñas. <span class="pendiente">[POR CONFIRMAR: política de reseñas]</span></p></div>
    </div>
    <p class="testi-aviso pendiente">[Reseñas de ejemplo para el diseño. Esta sección se publica solo con reseñas reales y con permiso de quien las escribe.]</p>
    <div class="testi carrusel">
      <ul class="testi-pista pista" id="pista-resenas" data-bucle data-pasa-solo>
%s      </ul>
      %s
    </div>
  </section>
""" % (''.join(tarjeta_resena(*r) for r in RESENAS_INICIO), _sitio.flechas('pista-resenas', 'reseñas'))

TESTI_CSS = """/* 3 · Testimonios: una fila de notas sin fin que pasa sola, despacio (sitio.py · flechas(), data-bucle y data-pasa-solo).
   El 07/12/2026 se dejó quieta (D1) y ese mismo día el negocio pidió que volviera a moverse, sin botón de pausa: se
   detiene con el cursor encima, con el foco dentro, al tocarla y fuera de pantalla, y queda quieta con movimiento reducido. */
.testi-cab{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:var(--s3) var(--s5)}
.testi-aviso{margin-top:var(--s3)}
.testi{margin:var(--s5) calc(var(--s4) * -1) 0;--fl-x:4px}
.testi-pista{display:flex;gap:var(--s4);margin:0;padding:var(--s2) var(--s4) var(--s3);list-style:none;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 var(--s4);overscroll-behavior-x:contain}
/* Cada opinión es una nota sobre papel suave: canto recto, sin borde ni sombra flotante; estrellas en el dorado del manual */
.testi-t{flex:0 0 auto;width:min(20rem,calc(100vw - 4rem));scroll-snap-align:start;display:flex;flex-direction:column;gap:var(--s2);padding:var(--s5);background:var(--suave);border-radius:2px;transition:background-color 200ms ease-out}
.testi-t:hover{background:var(--oatmeal)}
.testi-estrellas{font-size:1.0625rem;letter-spacing:2px;color:#A8823E}
.testi-estrellas .vacias{color:var(--perla)}
.testi-titulo{font:600 1.25rem/1.2 var(--titulo)}
.testi-texto{font-size:.9375rem;line-height:1.55;color:#5E4C42}
.testi-resp{font-size:.875rem;color:#5E4C42;padding:var(--s2) var(--s3);background:var(--hueso);border-radius:2px}
html:not(.ver-notas) .testi-resp:has(.pendiente){display:none}   /* sin respuesta real, no se muestra el rótulo solo */
.testi-tags{display:flex;flex-wrap:wrap;gap:6px var(--s3)}
.testi-tags a,.testi-tags span{display:inline-flex;align-items:center;min-height:24px;padding:0;border:0;background:none;font-size:.875rem;color:#5E4C42;text-decoration:none}.testi-tags a{display:inline-flex;align-items:center;min-height:44px;color:var(--tinta);text-decoration:underline;text-underline-offset:2px}   /* enlace a la pieza: 44 px de alto para tocar (11/12/2026) */
.testi-tags a:focus-visible{outline:2px solid var(--tinta);outline-offset:2px}
.testi-nombre{margin-top:auto;padding-top:var(--s2);font-size:.875rem;font-weight:500}
.testi-nombre .pendiente{font-weight:400;font-size:.6875rem}
@media (prefers-reduced-motion:reduce){.testi-t{transition:none}}
/* Las notas son texto, no fotos: en celular y tableta una flecha encima taparía palabras, así que el par va debajo de la
   fila, a la derecha, con el mismo círculo. Sobre el papel liso no hay foto que se transparente: el círculo va más lleno
   para verse del mismo tono que sobre una foto y mantener el contraste del chevrón (más de 3:1), en todos los anchos.
   Desde 960 px hay margen a los lados y vuelven a flotar a media altura. */
.testi button.flecha{background:rgba(49,38,32,.72)}
@media (hover:hover){.testi button.flecha:hover{background:rgba(49,38,32,.88)}}
@media (max-width:959.98px){.testi .flechas{position:static;display:flex;justify-content:flex-end;gap:var(--s3);padding:0 var(--s4)}
  .testi .flechas .flecha{position:relative;top:auto;left:auto;right:auto;margin-top:0}
  /* El par va pegado al borde derecho: las dos etiquetas crecen hacia la izquierda para no salirse de la pantalla */
  .testi .flechas .flecha .flecha-tip{left:auto;right:0}}
/* Escritorio: las flechas salen 22 px del carrusel, pero nunca más allá del borde de la pantalla (de 960 a ~1060 px se salían) */
@media (min-width:960px){.testi{margin:var(--s5) 0 0;--fl-x:max(-22px, calc((100% - 100vw + var(--barra,0px)) / 2 + 4px))}.testi-pista{padding-inline:0;scroll-padding:0}}

"""

TESTI_JS = ''   # flechas, bucle y paso solo van en el guion común del sitio (sitio.py · FLECHAS_JS)


# ---------- 14 · Cierre: invitar a recorrer la tienda (no de temporada) ----------
ESTANTES = []
for fila, base in enumerate((176, 344, 512)):
    piezas = [('anfora', '#F1EEE8', False), ('copa', '#C9934E', True), ('figura', '#F4F2EE', False), ('panza', '#B8752A', True), ('escultura', '#5B4632', False),
              ('flores', '#E8E2D8', True), ('tarro', '#6E7F68', False), ('alto', '#D9C7AE', False), ('cuenco', '#F4F2EE', False), ('esfera', '#D9C7AE', False)]
    for k in range(7):
        forma, color, vidrio = piezas[(k * 3 + fila * 2) % len(piezas)]
        ESTANTES.append(colocar(forma, color, vidrio, 110 + k * 165 + (fila % 2) * 40, base, .5 if forma in ('alto', 'flores') else .56))
REPISAS = ''.join('<rect x="0" y="%d" width="1200" height="10" fill="#7A604B"/><rect x="0" y="%d" width="1200" height="8" fill="#000" fill-opacity=".25"/>' % (y, y + 10) for y in (176, 344, 512))
ESCENA_CIERRE = ('<svg viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
                 '<defs><linearGradient id="ci-p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4B382B"/><stop offset="1" stop-color="#2A1E17"/></linearGradient></defs>'
                 '<rect width="1200" height="600" fill="url(#ci-p)"/>' + REPISAS + ''.join(ESTANTES) + '</svg>')
CIERRE_HTML = """  <section class="sec sec-capitulo sec-cierre" aria-labelledby="s-cierre">
    <p class="nota"><b>14</b><span>Acción: entrar a la tienda</span><span>CTA: Ver todos los artículos</span><span>Con el scroll: al llegar, la foto se abre del marco al ancho completo y se queda</span><span>1 foto ≈ 150 KB, diferida · 0 KB de JavaScript</span></p>
    <div class="cierre2">
      <div class="cierre2-img">%s</div>
      <div class="cierre2-txt">
        <p class="cierre2-firma">Hay objetos que no solo decoran. Cuentan historias.</p>
        <h2 id="s-cierre">Recorre la tienda, pieza por pieza</h2>
        <p class="cierre2-sub">Porcelanas, jarrones, vajillas, flores artificiales y lámparas para decorar tu casa, con envío a todo Colombia.</p>
        <a class="boton grande" href="tienda.html">Ver todos los artículos</a>
      </div>
    </div>
    <p class="cierre2-nota"><span class="pendiente">[FOTO a todo el ancho: repisas con piezas reales de la tienda. En producción va como &lt;img&gt; con texto alternativo y carga diferida]</span></p>
  </section>
""" % ESCENA_CIERRE

CIERRE_CSS = """/* 14 · Cierre: repisas llenas de piezas a todo el ancho (el «estante» de la tienda) y una sola acción grande.
   Sin frases de confianza debajo: envío, embalaje y pago se dicen una sola vez, en «Antes de comprar» (07/12/2026).
   El velo oscuro del centro asegura el contraste del texto. */
/* Pantalla completa (19/12/2026, el negocio: «esta debe ser full screen»): todo el ancho y todo el alto bajo la cabecera,
   como la portada. La sección pierde su aire de arriba y de abajo para que la foto no quede entre franjas claras */
.sec-cierre{padding-block:0}
.cierre2{position:relative;overflow:hidden;margin:0 calc(50% - 50vw + var(--barra,0px) / 2);min-height:max(520px,calc(100svh - 64px));display:grid;place-items:center;background:#2A1E17;color:var(--hueso);text-align:center}
.cierre2-img{position:absolute;inset:0}
.cierre2-img svg{width:100%;height:100%;display:block}
.cierre2::after{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 62% 72% at 50% 50%,rgba(31,24,20,.9) 0,rgba(31,24,20,.74) 55%,rgba(31,24,20,.5) 100%)}
.cierre2-txt{position:relative;z-index:1;display:grid;justify-items:center;gap:var(--s3);padding:var(--s8) var(--s4);max-width:46rem}
.cierre2 .ante{color:var(--champagne)}
.cierre2 h2{max-width:14ch}
/* La firma del manual de marca (estaba en la escena 2b hasta el 14/12/2026) */
.cierre2-firma{font:500 clamp(1.125rem,2.2vw,1.375rem)/1.3 var(--titulo);color:var(--oatmeal);max-width:32ch}
.cierre2-sub{color:var(--oatmeal);max-width:46ch}
.cierre2 .boton.grande{margin-top:var(--s3)}
.cierre2 .boton.grande:hover{background:var(--oatmeal);border-color:var(--oatmeal)}
.cierre2 :focus-visible{outline-color:var(--champagne)}
.cierre2-nota{margin-top:var(--s3)}
@media (min-width:960px){.cierre2{min-height:max(580px,calc(100svh - 73px))}}

"""

t = io.open(ARCHIVO, encoding='utf-8').read()
# Tokens de movimiento que usan la galería y la estantería
_raiz = t[t.index(':root{'):t.index('}', t.index(':root{'))]   # el bloque de tokens (el primer <style> ahora es el de las letras)
if '--curva:' not in _raiz:
    t = t.replace('  --titulo:"Cormorant Garamond"', '  --dur:200ms; --curva:cubic-bezier(.2,.7,.2,1);\n  --titulo:"Cormorant Garamond"', 1)
t = bloque(t, 'estante', ESTANTE_CSS, '/* 7 · Estantería */', '/* 8 · Nosotros */', css=True)
t = bloque(t, 'estante', ESTANTE_HTML, '  <!-- 7 -->\n', '  <!-- 8 -->')
t = bloque(t, 'estante-cabeza', ESTANTE_CABEZA, '</head>', '</head>')
t = bloque(t, 'estante-js', ESTANTE_JS, '</body>', '</body>')
t = t.replace('  .estante{grid-template-columns:repeat(4,1fr)}\n', '')  # regla del diseño anterior
t = bloque(t, 'hero', HERO_CSS, '/* 1 · Hero 3D */', '/* 2 · Lo que se pregunta */', css=True)
t = bloque(t, 'arcos', ARCOS_CSS, '/* 4 · ¿Qué te trae hoy? */', '/* 5 · Galería', css=True)
t = bloque(t, 'vitrina', VITRINA_CSS, '/* 6 · Categorías por tipo */', '/* 7 · Estantería */', css=True)
t = bloque(t, 'hero', HERO_HTML, '  <!-- 1 -->\n', '  <!-- 2 -->')
t = bloque(t, 'hero-js', HERO_JS, '</body>', '</body>')
t = bloque(t, 'arcos', ARCOS_HTML, '  <!-- 4 -->\n', '  <!-- 5 -->')
t = bloque(t, 'escena', ESCENA_HTML, '<!-- arcos:ini -->', '<!-- arcos:ini -->')   # 2b: entre 2 (vitrina) y 3 (arcos)
t = bloque(t, 'vitrina', VITRINA_HTML, '  <!-- 6 -->\n', '  <!-- 7 -->')
t = bloque(t, 'vitrina-js', VITRINA_JS, '</body>', '</body>')
t = bloque(t, 'nuevo', NUEVO_CSS, '/* testimonios:ini */', '/* testimonios:ini */', css=True)
t = bloque(t, 'nuevo', NUEVO_HTML, '<!-- testimonios:ini -->', '<!-- testimonios:ini -->')
t = bloque(t, 'guias', GUIAS_CSS, '/* 9 · Historias */', '.faq-t{', css=True)
t = bloque(t, 'guias', GUIAS_HTML, '  <!-- 9 -->\n', '  <!-- 10 -->')
t = t.replace('  .historias{grid-template-columns:repeat(3,1fr)}\n', '')  # regla del diseño anterior
t = bloque(t, 'materiales', MAT_CSS, '/* materiales:ini */', '/* materiales:fin */', css=True)
t = bloque(t, 'materiales', MAT_HTML, '<!-- materiales:ini -->', '<!-- materiales:fin -->')
t = bloque(t, 'testimonios', TESTI_CSS, '/* testimonios:ini */', '/* testimonios:fin */', css=True)
t = bloque(t, 'testimonios', TESTI_HTML, '<!-- testimonios:ini -->', '<!-- testimonios:fin -->')
t = bloque(t, 'testimonios-js', TESTI_JS, '</body>', '</body>')
t = bloque(t, 'cierre', CIERRE_CSS, '/* 12 · Cierre */', '/* 12 · Cierre */', css=True)
t = bloque(t, 'cierre', CIERRE_HTML, '  <!-- 14 -->\n', '  <footer class="pie"')

# Entradas del inicio (skill emil:animate; 12/12/2026, rehechas el 13/12/2026). El negocio vio que lo que subía al bajar
# hacía ver la página dañada (13/12/2026), y tenía razón:
#  · Las fotos grandes (lo nuevo, temporada, nosotros) se descubrían de abajo arriba con un recorte y una curva que arranca
#    despacio: a los 210 ms solo se veía el 9 % de la foto y el resto era un hueco vacío, como una imagen que no cargó.
#    Ahora el marco y la foto se ven siempre completos; al verse por primera vez la foto solo se asienta (escala 1,05 a 1).
#  · Los arcos (¿Qué te trae hoy? y Explorar por motivo) iban ligados al scroll, inclinados y transparentes: si uno dejaba
#    de bajar a mitad de camino quedaban torcidos y a medio aparecer (opacidad 0,25 a 0,53 medida). Son enlaces que se
#    usan, así que ahora entran una sola vez al verse, en 0,6 s con salida fuerte, subiendo 16 px sin inclinarse, con un
#    escalonado corto (0, 60, 110 y 150 ms), y terminan aunque se deje de bajar. En escritorio los de categorías llegan
#    24 px de lado.
# Nada se esconde si el guion no corre: en ?captura, sin IntersectionObserver o sin guion todo se ve quieto. Con «reducir
# movimiento» los arcos solo aparecen con un fundido corto y las fotos no se mueven.
REVELA_CSS = """/* Entradas del inicio: una sola vez, al verse; no van ligadas al scroll */
@media (prefers-reduced-motion:no-preference){
  /* Fotos grandes: el marco y la foto se ven siempre completos; la foto se asienta */
  .entra-on .revela .foto-img{transition:scale 1200ms var(--curva-sale)}
  .entra-on .revela:not(.visto) .foto-img{scale:1.05}
  /* Arcos: entran juntos con un escalonado corto y terminan aunque se deje de bajar */
  .entra-on .arcos li{transition:opacity 500ms var(--curva-sale),transform 600ms var(--curva-sale)}
  .entra-on .arcos:not(.visto) li{opacity:0;transform:translateY(16px)}
  .entra-on .arcos li:nth-child(2){transition-delay:60ms}
  .entra-on .arcos li:nth-child(3){transition-delay:110ms}
  .entra-on .arcos li:nth-child(4){transition-delay:150ms}
  @media (min-width:960px){.entra-on .arcos-cat:not(.visto) li{transform:translateX(24px)}}
}
@media (prefers-reduced-motion:reduce){
  .entra-on .arcos li{transition:opacity 300ms var(--curva-sale)}
  .entra-on .arcos:not(.visto) li{opacity:0}
}
"""
REVELA_JS = """<script>
(function () {
  if (/[?&]captura/.test(location.search) || !('IntersectionObserver' in window)) return;
  var fotos = [].slice.call(document.querySelectorAll('.nuevo-escena:has(> .escena-img), .foto.con-foto'));
  var arcos = [].slice.call(document.querySelectorAll('.arcos'));
  if (!fotos.length && !arcos.length) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('visto'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -10% 0px' });
  fotos.forEach(function (f) { f.classList.add('revela'); io.observe(f); });
  arcos.forEach(function (l) { io.observe(l); });
  document.documentElement.classList.add('entra-on');
})();
</script>
"""
t = bloque(t, 'revela', REVELA_CSS, '/* testimonios:ini */', '/* testimonios:ini */', css=True)
t = bloque(t, 'revela-js', REVELA_JS, '</body>', '</body>')

# ---------- Escenas con el scroll (13/12/2026, scroll-craft) ----------
# El negocio pidió más efecto de scroll en el inicio. Cada sección se mueve distinto y ninguna repite el movimiento
# de la anterior: 1 capas fijadas (el pico) · 6 profundidad · 8 los tres niveles se encienden en orden ·
# 10 el material se acerca · 14 la foto se abre al ancho completo. Solo CSS (animation-timeline); con movimiento reducido
# o sin soporte, todo queda quieto, completo y legible. Los arcos (2 y 3) ya no van ligados al scroll: ver «Entradas».
ESCENAS_CSS = """/* Escenas con el scroll del inicio: un movimiento distinto por sección, ligado al scroll y sin JavaScript */
@supports (animation-timeline:view()){
  @media (prefers-reduced-motion:no-preference){
    /* 6 · Temporada: profundidad; la foto se desliza más despacio que su marco */
    .temporada .foto{overflow:clip;view-timeline:--temporada block}
    .temporada .foto-img{animation:profundidad linear both;animation-timeline:--temporada;animation-range:cover 0% cover 100%}
    @keyframes profundidad{from{transform:translateY(-5%) scale(1.12)}to{transform:translateY(5%) scale(1.12)}}
    /* 8 · La marca: Hecho, Diseño e Historia se encienden en orden; a media pantalla ya están los tres completos */
    .niveles{view-timeline:--niveles block}
    .niveles li{animation:nivel linear both;animation-timeline:--niveles;animation-range:cover 12% cover 30%}
    .niveles li:nth-child(2){animation-range:cover 18% cover 36%}
    .niveles li:nth-child(3){animation-range:cover 24% cover 42%}
    @keyframes nivel{from{opacity:.2;transform:translateX(-18px)}}
    /* 14 · Cierre: la foto se abre del marco al ancho completo al llegar, y se queda abierta */
    .cierre2{view-timeline:--cierre block;animation:cierre-abre linear both;animation-timeline:--cierre;animation-range:entry 0% cover 45%}
    @keyframes cierre-abre{from{clip-path:inset(0 7% round 14px)}to{clip-path:inset(0 0 round 0)}}
    .cierre2-img .foto-img{animation:cierre-foto linear both;animation-timeline:--cierre;animation-range:entry 0% cover 50%}
    @keyframes cierre-foto{from{transform:scale(1.12)}}
  }
}
"""
t = bloque(t, 'escenas', ESCENAS_CSS, '/* testimonios:ini */', '/* testimonios:ini */', css=True)
# ---------- Global · Modal de bienvenida (variante D, elegida el 23/11/2026) ----------
# Reglas: una sola vez, desde la segunda página de la visita, a los 20 s o al bajar la mitad (lo que pase primero);
# en computador también al ir a salir de la pestaña. No vuelve en 14 días si se cierra, ni nunca si ya se suscribió.
# No aparece en carrito, pago, Mi cuenta ni ayuda: en el tema solo se carga en las páginas de catálogo e inicio.
BIENVENIDA_CSS = """/* Modal de bienvenida (variante D). Prefijo bv- para no chocar con el inicio */
html:has(.bv[open]){overflow:hidden}
.bv{--error:#8E2B33;--error-fondo:#F5E3E4;border:0;padding:0;width:calc(100% - 32px);max-width:480px;max-height:calc(100dvh - 32px);overflow:auto;border-radius:12px;background:var(--hueso);color:var(--tinta);box-shadow:0 24px 64px rgba(30,20,14,.35)}
.bv::backdrop{background:rgba(49,38,32,.56)}
.bv[open]{animation:bv-entra 260ms var(--curva)}
@keyframes bv-entra{from{opacity:0;transform:translateY(14px)}}
.bv-cerrar{position:absolute;top:var(--s2);right:var(--s2);z-index:3;width:44px;height:44px;display:grid;place-items:center;border:0;border-radius:50%;background:rgba(251,250,249,.92);color:var(--tinta);cursor:pointer}
.bv-cerrar svg{width:18px;height:18px;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;fill:none}
/* Foto de una sala puesta (19/12/2026, el negocio: «la imagen de arriba es un dibujo»). Celular y tableta: franja arriba */
.bv-foto{position:relative;height:144px;overflow:hidden;background:var(--oatmeal)}
.bv-foto img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 64%}
.bv-cuerpo{padding:var(--s5);text-align:center}
.bv-titulo{margin-top:var(--s2);font-size:1.875rem;line-height:1.1}
.bv-linea{margin-top:var(--s2);color:var(--cafe-humo)}
/* Paso 2: ya suscrito, el título y la línea del paso 1 se van; manda «Listo, ya te llegarán…» */
.bv[data-suscrito="1"] :is(.bv-titulo,.bv-linea){display:none}
.bv-linea strong{color:var(--tinta);font-weight:500}
.bv-form{margin-top:var(--s5);text-align:left}
.bv-campo{margin-bottom:var(--s4)}
.bv-campo label{display:block;font-weight:500;margin-bottom:var(--s1)}
.bv-campo label small{font-weight:400;font-size:.9375rem;color:var(--cafe-humo)}
.bv-campo input{width:100%;min-height:48px;padding:var(--s3) var(--s4);font:inherit;color:var(--tinta);background:#fff;border:1px solid var(--cafe-humo);border-radius:2px}
.bv-campo [aria-invalid=true]{border-color:var(--error);box-shadow:inset 0 0 0 1px var(--error)}
.bv-ayuda{display:block;margin-top:var(--s1);font-size:.9375rem;color:var(--cafe-humo)}
/* Sin el aviso largo de datos (19/12/2026, el negocio: «quita esto de la modal»): queda solo el enlace a la política */
.bv-politica{margin:0 0 var(--s3);font-size:.9375rem;line-height:1.5;color:var(--cafe-humo)}
.bv-politica a{color:inherit;text-decoration:underline;text-underline-offset:3px}
.bv-casilla{display:flex;gap:var(--s3);align-items:flex-start;min-height:44px;padding:var(--s1) 0;cursor:pointer}
.bv-casilla input{flex:none;width:22px;height:22px;margin:1px 0 0;accent-color:var(--tinta)}
.bv-error{display:flex;gap:var(--s2);margin:var(--s1) 0 var(--s2);padding:var(--s2) var(--s3);font-size:.9375rem;color:var(--error);background:var(--error-fondo);border-radius:2px}
.bv-error::before{content:"!";flex:none;width:18px;height:18px;display:grid;place-content:center;font-weight:500;font-size:.75rem;border:1.5px solid currentColor;border-radius:50%}
.bv-acciones{display:grid;gap:var(--s3);margin-top:var(--s4)}
.bv-boton{display:inline-flex;align-items:center;justify-content:center;width:100%;min-height:52px;padding:0 var(--s5);font:500 1rem/1.25 var(--texto);letter-spacing:.005em;border-radius:2px;border:1px solid var(--tinta);background:var(--tinta);color:var(--hueso);cursor:pointer;transition:background-color var(--dur) var(--curva)}
.bv-boton:hover{background:#3E322B}
/* «Ahora no»: del mismo tamaño que el principal y con borde, para que se reconozca como botón */
.bv-boton.sec{background:transparent;color:var(--tinta);border:2px solid var(--tinta)}
.bv-boton.sec:hover{background:var(--suave)}
.bv-chica{font-size:.9375rem;color:var(--cafe-humo);text-align:center}
.bv-listo h3{font-size:1.75rem;line-height:1.15}
.bv-listo p{margin-top:var(--s2)}
/* Paso 2 (ya suscrito): nombre y empresa opcionales; los botones quedan como los del paso 1 */
.bv-mas{margin-top:var(--s5);padding-top:var(--s4);border-top:1px solid var(--perla);text-align:left}
.bv-mas-t{font-weight:500;margin-bottom:var(--s3)}
/* [PROTOTIPO] botón para abrirlo sin esperar las reglas */
.bv-proto{position:fixed;left:var(--s3);top:148px;z-index:40;min-height:44px;padding:0 var(--s4);font:500 .8125rem/1 var(--texto);color:var(--info);background:var(--info-fondo);border:1px solid var(--info);border-radius:999px;cursor:pointer}
/* Desde 760 px: foto a la izquierda y formulario a la derecha, con los dos campos y los dos botones en una fila,
   para que la ventana quepa en una pantalla de portátil sin cortarse. Si aun así no cabe, solo el formulario se desplaza */
@media (min-width:760px){
  .bv{width:min(920px,100% - 48px);max-width:none}
  .bv[open]{display:grid;grid-template-columns:minmax(0,38fr) minmax(0,62fr);overflow:hidden}
  .bv-foto{height:auto}
  .bv-foto img{position:absolute;inset:0;object-position:80% 50%}
  .bv-cuerpo{max-height:calc(100dvh - 32px);overflow-y:auto;overscroll-behavior:contain;padding:var(--s6) var(--s6) var(--s5);text-align:left}
  .bv-titulo{margin-top:0;padding-right:var(--s7)}
  .bv-campos{display:grid;grid-template-columns:1fr 1fr;gap:0 var(--s3)}
  .bv-acciones{grid-template-columns:minmax(0,1fr) auto;align-items:center}
  .bv-boton.sec{width:auto}
  .bv-chica{grid-column:1/-1;text-align:left}
}
@media (max-width:639px){
  .bv{width:100%;max-width:100%;margin:auto 0 0;max-height:92dvh;border-radius:16px 16px 0 0}
  .bv[open]{animation:bv-sube 300ms var(--curva)}
  @keyframes bv-sube{from{transform:translateY(100%)}}
}
@media (prefers-reduced-motion:reduce){.bv[open]{animation:none}.bv-boton{transition:none}}

"""

BIENVENIDA_HTML = """<dialog class="bv" id="bienvenida" aria-labelledby="bv-t" aria-describedby="bv-d">
  <button type="button" class="bv-cerrar" data-bv-cerrar aria-label="Cerrar"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
  <div class="bv-foto"><img src="fotos/escenas/sala-escena-m.webp" alt="" width="900" height="900" loading="lazy" decoding="async"></div>
  <div class="bv-cuerpo">
    <h2 class="bv-titulo" id="bv-t">Precios especiales solo para suscriptores</h2>
    <p class="bv-linea" id="bv-d">Y te avisamos cuando lleguen piezas nuevas.</p>
    <form class="bv-form" novalidate>
      <div class="bv-campos">
      <div class="bv-campo"><label for="bv-correo">Correo electrónico</label>
        <input id="bv-correo" name="correo" type="email" autocomplete="email" inputmode="email" spellcheck="false" autocapitalize="off" aria-describedby="bv-e-correo"><div id="bv-e-correo" role="alert"></div></div>
      <div class="bv-campo"><label for="bv-celular">Celular para WhatsApp</label>
        <input id="bv-celular" name="celular" type="tel" autocomplete="tel-national" inputmode="tel" aria-describedby="bv-e-celular"><div id="bv-e-celular" role="alert"></div></div>
      </div>
      <p class="bv-politica">Mira cómo tratamos tus datos en la <a href="politica-de-datos.html">Política de tratamiento de datos personales</a>.</p>
      <label class="bv-casilla"><input type="checkbox" id="bv-novedades-correo" name="novedades-correo" aria-describedby="bv-e-datos"><span>Quiero recibir novedades y ofertas de Historias que Habitan por correo. Puedo retirarme con el enlace de cada mensaje.</span></label>
      <label class="bv-casilla"><input type="checkbox" id="bv-novedades-wa" name="novedades-wa" aria-describedby="bv-e-datos"><span>Quiero recibir novedades y ofertas de Historias que Habitan por WhatsApp. Puedo responder «No quiero recibir novedades».</span></label>
      <div id="bv-e-datos" role="alert"></div>
      <div class="bv-acciones">
        <button type="submit" class="bv-boton">Quiero los precios especiales</button>
        <button type="button" class="bv-boton sec" data-bv-cerrar>Ahora no</button>
        <p class="bv-chica">Puedes darte de baja cuando quieras.</p>
      </div>
    </form>
    <div class="bv-listo" hidden>
      <h3 tabindex="-1">Listo, ya te llegarán los precios especiales</h3>
      <p data-bv="mensaje"></p>
      <form class="bv-mas" novalidate>
        <p class="bv-mas-t">Si quieres, cuéntanos un poco más</p>
        <div class="bv-campo"><label for="bv-nombre">Tu nombre <small>(opcional)</small></label>
          <input id="bv-nombre" name="nombre" type="text" autocomplete="given-name"></div>
        <div class="bv-campo"><label for="bv-empresa">Empresa <small>(opcional)</small></label>
          <input id="bv-empresa" name="empresa" type="text" autocomplete="organization" aria-describedby="bv-a-empresa"><span class="bv-ayuda" id="bv-a-empresa">Si compras para un negocio, así te contamos también los precios al por mayor.</span></div>
        <div class="bv-acciones">
          <button type="submit" class="bv-boton">Guardar</button>
          <button type="button" class="bv-boton sec" data-bv-cerrar>Seguir mirando</button>
        </div>
      </form>
      <p><span class="pendiente">[PROTOTIPO: no se envía nada]</span></p>
    </div>
  </div>
</dialog>
<button type="button" class="bv-proto" id="bv-proto">[PROTOTIPO] Ver el modal de bienvenida</button>
<script>
/* Modal de bienvenida. Reglas de aparición: ver docs/handoff-desarrollo.md */
(() => {
  const d = document.getElementById('bienvenida'); if (!d || !d.showModal) return;
  // ?captura (capturas y auditorías) esconde el modal con CSS; abrirlo igual dejaría la página inerte detrás de algo invisible
  if (new URLSearchParams(location.search).has('captura')) return;
  const f = d.querySelector('form'), listo = d.querySelector('.bv-listo'), mas = d.querySelector('.bv-mas');
  const CLAVE = 'hqh-bienvenida', DIAS = 14, SEGUNDOS = 20;   // [POR CONFIRMAR con prueba A/B]
  const evento = (e, x = {}) => (window.dataLayer = window.dataLayer || []).push({ event: e, variante: 'D', ...x });
  const leer = () => { try { return JSON.parse(localStorage.getItem(CLAVE)); } catch (e) { return null; } };
  const guardar = v => { try { localStorage.setItem(CLAVE, JSON.stringify(v)); } catch (e) {} };
  // Páginas vistas en esta visita: el modal espera a la segunda (así no tapa la página al llegar desde un buscador)
  let paginas = 1; try { paginas = +(sessionStorage.getItem('hqh-paginas') || 0) + 1; sessionStorage.setItem('hqh-paginas', paginas); } catch (e) {}
  const est = leer();
  const bloqueado = !!(est && (est.suscrito || (est.cerrado && Date.now() - est.cerrado < DIAS * 864e5)));

  function reiniciar() {
    f.reset(); mas.reset(); f.hidden = false; listo.hidden = true; d.dataset.suscrito = '';
    f.querySelectorAll('[role=alert]').forEach(e => e.replaceChildren());
    f.querySelectorAll('[aria-invalid]').forEach(e => e.removeAttribute('aria-invalid'));
  }
  function abrir(motivo) {
    if (d.open || document.querySelector('dialog[open]')) return;
    reiniciar(); d.showModal(); evento('modal_bienvenida_ver', { motivo });
  }
  d.addEventListener('click', e => { if (e.target === d) d.close('fuera'); else if (e.target.closest('[data-bv-cerrar]')) d.close('cerrar'); });
  d.addEventListener('close', () => {
    if (d.dataset.suscrito) return;
    guardar({ cerrado: Date.now() }); evento('modal_bienvenida_cerrar', { como: d.returnValue || 'esc' });
  });

  if (!bloqueado && paginas >= 2) {
    let hecho = false;
    const disparar = motivo => {
      if (hecho) return;
      const a = document.activeElement;
      if (a && a.matches('input, textarea, select')) return void setTimeout(() => disparar(motivo), 5000);   // no interrumpe a quien escribe
      hecho = true; limpiar(); abrir(motivo);
    };
    const t = setTimeout(() => disparar('tiempo'), SEGUNDOS * 1000);
    const alBajar = () => { if (scrollY + innerHeight >= document.documentElement.scrollHeight * 0.5) disparar('mitad'); };
    const alSalir = e => { if (e.clientY <= 0 && !e.relatedTarget) disparar('salida'); };
    const limpiar = () => { clearTimeout(t); removeEventListener('scroll', alBajar); document.removeEventListener('mouseout', alSalir); };
    addEventListener('scroll', alBajar, { passive: true });
    if (matchMedia('(pointer: fine)').matches) document.addEventListener('mouseout', alSalir);
  }

  /* Validación junto a cada campo; el foco va al primero que falte, en el orden en que se ven */
  const $ = id => document.getElementById(id);
  function marcar(id, m) {
    const caja = $('bv-e-' + id), campo = $('bv-' + id);
    caja.replaceChildren();
    if (m) { const p = document.createElement('p'); p.className = 'bv-error'; p.textContent = m; caja.append(p); }
    if (campo && campo.type !== 'checkbox') campo.setAttribute('aria-invalid', m ? 'true' : 'false');
  }
  f.addEventListener('change', e => { if (/^bv-novedades-/.test(e.target.id)) { marcar('datos', ''); marcar(e.target.id.endsWith('correo') ? 'correo' : 'celular', ''); } });
  f.addEventListener('submit', e => {
    e.preventDefault();
    const el = f.elements, correo = el.correo.value.trim(), cel = el.celular.value.replace(/\\D/g, '').replace(/^57(?=3\\d{9}$)/, '');
    const cC = el['novedades-correo'].checked, cW = el['novedades-wa'].checked;   // un canal con dato pero sin su casilla no se guarda
    const fallas = [
      ['correo', !cC ? '' : !correo ? 'Escribe tu correo para avisarte.' : /^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(correo) ? '' : 'Revisa el correo: le falta la @ o el dominio.'],
      ['celular', !cW ? '' : !cel ? 'Escribe tu celular: diez dígitos que empiecen por 3.' : /^3\\d{9}$/.test(cel) ? '' : 'Escribe un celular de diez dígitos que empiece por 3. Ejemplo: 300 123 4567.'],
      ['datos', cC || cW ? '' : 'Marca cómo quieres recibir las novedades: por correo, por WhatsApp o por los dos.'],
    ];
    fallas.forEach(([id, m]) => marcar(id, m));
    const primera = fallas.find(([, m]) => m);
    if (primera) return $('bv-' + (primera[0] === 'datos' ? 'novedades-correo' : primera[0])).focus();
    d.dataset.suscrito = '1'; guardar({ suscrito: true, fecha: Date.now() });   // [PROTOTIPO] en producción lo guarda la plataforma
    evento('suscripcion_bienvenida', { beneficio: 'precios_especiales' });
    const donde = [cC && `a ${correo}`, cW && `por WhatsApp al ${cel.replace(/(\\d{3})(\\d{3})(\\d{4})/, '$1 $2 $3')}`].filter(Boolean);
    listo.querySelector('[data-bv=mensaje]').textContent = `Te escribiremos ${donde.join(' y ')}.`;
    f.hidden = true; listo.hidden = false; listo.querySelector('h3').focus();
  });
  // Paso 2: nombre y empresa son opcionales; solo se cuenta si los dejó, nunca el texto
  mas.addEventListener('submit', e => {
    e.preventDefault();
    evento('suscripcion_datos', { nombre: !!mas.elements.nombre.value.trim(), negocio: !!mas.elements.empresa.value.trim() });
    d.close('guardar');
  });

  document.getElementById('bv-proto').addEventListener('click', () => abrir('prototipo'));
})();
</script>
"""
t = bloque(t, 'bienvenida', BIENVENIDA_CSS, '/* testimonios:ini */', '/* testimonios:ini */', css=True)
t = bloque(t, 'bienvenida', BIENVENIDA_HTML, '</body>', '</body>')
# ---------- Sitio: la misma cabecera, menú y pie de todas las páginas (herramientas/sitio.py) ----------
_dir = os.path.dirname(ARCHIVO)
_base_css = io.open(os.path.join(_dir, 'base.css'), encoding='utf-8').read()
_base_js = io.open(os.path.join(_dir, 'base.js'), encoding='utf-8').read()
t = bloque(t, 'sitio', _sitio.css_base(_base_css) + _sitio.SITIO_CSS, '</style>\n<!-- estante-cabeza:ini -->', '</style>\n<!-- estante-cabeza:ini -->', css=True)
_proto = '<div class="proto" role="region" aria-label="Nota del prototipo">'
t = bloque(t, 'cabecera-sitio', _sitio.cabecera(), _proto, _proto)
t = bloque(t, 'pie-sitio', '</main>\n' + _sitio.FOOTER + _sitio.EXTRAS + '<script>\n' + _base_js + '\n' + _sitio.SITIO_JS + '</script>\n',
           '  <footer class="pie" aria-label="Pie de página (resumen)">', '<!-- vitrina-js:ini -->')
if '<main class="ancho">' in t:
    t = t.replace('<main class="ancho">', '<main class="ancho" id="contenido">', 1)
io.open(ARCHIVO, 'w', encoding='utf-8', newline='\n').write(t)
ids = re.findall(r' id="([^"]+)"', t)
print('inicio.html', len(t) // 1024, 'KB · ids repetidos:', sorted({i for i in ids if ids.count(i) > 1}) or 'ninguno')

# Alta fidelidad: fotos en lugar de los dibujos de marcador (herramientas/fotos.py)
import alta_fidelidad
alta_fidelidad.correr(os.path.dirname(os.path.abspath(ARCHIVO)))
