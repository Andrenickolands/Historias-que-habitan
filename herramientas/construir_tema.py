"""Tema de Shopify de Historias que Habitan, armado a partir de los prototipos (18/12/2026).

Uso:  py -3 herramientas/construir_tema.py [carpeta de salida, por defecto «tema»]
Antes: py -3 herramientas/construir_todo.py prototipos (el tema lee las páginas ya construidas).

Qué hace:
1. Copia las fuentes del tema escritas a mano (herramientas/tema/: layout, secciones de la tienda, fragmentos, plantillas, ajustes,
   textos y guiones).
2. Saca los estilos de los prototipos a assets/ (los mismos de las páginas: base y sitio, páginas, categoría, inicio y ficha).
3. Copia las fotos, el logo y los videos a assets/ con un prefijo por carpeta (assets/ de Shopify no admite subcarpetas).
4. Convierte cada sección del inicio y el contenido de las páginas de información en secciones de Shopify. Cada texto visible
   queda como un ajuste con el texto del prototipo de valor inicial, y cada foto como un selector de imagen que, vacío, muestra la
   foto del prototipo. Así todo se cambia desde Tienda online → Personalizar, sin tocar código (CLAUDE.md).
   Las listas de piezas del inicio (Lo nuevo y la estantería) salen de una colección elegida en la sección.
5. Quita las notas del prototipo (.nota, .pendiente, .proto): no son para el cliente.

La salida (tema/) es generada: no se edita a mano. Se cambia aquí, en herramientas/tema/ o en los prototipos, y se reconstruye.
"""
import html
import io
import json
import os
import re
import shutil
import sys
from html.parser import HTMLParser

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
PROTO = os.path.join(RAIZ, 'prototipos')
FUENTE = os.path.join(AQUI, 'tema')
sys.path.insert(0, AQUI)
import sitio  # noqa: E402

AVISO = '{%- comment -%} Generado por herramientas/construir_tema.py a partir de prototipos/@@. No se edita a mano. {%- endcomment -%}\n'


def leer(ruta):
    return io.open(ruta, encoding='utf-8').read()


def escribir(ruta, texto):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    io.open(ruta, 'w', encoding='utf-8', newline='\n').write(texto)


# ---------------------------------------------------------------- Enlaces del prototipo → direcciones de Shopify
# Las colecciones y páginas deben crearse con estos identificadores (handle). Fuente: docs/shopify-modelo-de-contenido.md.
COLECCIONES = {
    'tienda': 'all', 'categoria': 'jarrones-y-recipientes', 'porcelanas': 'porcelanas-y-figuras', 'flores-artificiales': 'flores-artificiales',
    'mesa': 'mesa', 'mesa-vajillas': 'vajillas', 'mesa-cristaleria': 'cristaleria', 'mesa-accesorios': 'accesorios-de-mesa',
    'centros-de-mesa': 'centros-de-mesa', 'esculturas': 'esculturas-pequenas', 'decoracion': 'decoraciones-del-hogar',
    'candelabros': 'candelabros-y-portavelas', 'navidad': 'navidad-y-pesebres', 'bolsos-y-sombrillas': 'bolsos-y-sombrillas',
    'lamparas': 'lamparas', 'lo-nuevo': 'lo-nuevo', 'descuentos': 'precios-especiales', 'coleccion': 'la-mesa-que-recibe',
    'coleccion-primer-hogar': 'primer-hogar', 'coleccion-protagonistas': 'protagonistas', 'coleccion-regalos': 'regalos',
    'lampara-2': 'lamparas', 'lampara-3': 'lamparas', 'lampara-4': 'lamparas', 'lampara-5': 'lamparas', 'lampara-6': 'lamparas',
}
PAGINAS = ['nosotros', 'envios', 'cambios-y-garantia', 'pieza-rota', 'preguntas', 'por-mayor', 'seguimiento', 'quiz-orientacion',
           'politica-de-cookies']
FIJAS = {
    'inicio': '/', 'carrito': '/cart', 'pago': '/checkout', 'buscar': '/search', 'cuenta': '/account', 'favoritos': '/pages/favoritos',
    'colecciones': '/collections', 'galeria-colecciones': '/collections', 'historias': '/blogs/historias',
    'terminos': '/policies/terms-of-service', 'politica-de-datos': '/policies/privacy-policy',
    'ficha-producto': '/products/jarron-de-ceramica-blanca-con-asas', 'ficha-lampara': '/products/lampara-de-mesa-con-base-de-ceramica',
    'historia': '/blogs/historias', '404': '/',
}


def ruta(href):
    """Dirección de Shopify para un enlace del prototipo. Lo que no es una página del prototipo queda igual."""
    if not href or href.startswith(('#', 'http', 'mailto:', 'tel:', '/', '{')):
        return href
    m = re.match(r'([\w-]+)\.html(.*)$', href)
    if not m:
        return href
    nombre, resto = m.groups()
    if nombre in FIJAS:
        destino = FIJAS[nombre]
    elif nombre in COLECCIONES:
        destino = '/collections/' + COLECCIONES[nombre]
    elif nombre in PAGINAS:
        destino = '/pages/' + nombre
    elif nombre.startswith('pieza-'):
        destino = '/products/' + nombre[6:]
    elif nombre.startswith('historia-'):
        destino = '/blogs/historias/' + nombre[9:]
    else:
        destino = '/'
    if resto.startswith('?'):
        # ?para=negocio lleva al quiz directo a la rama del negocio («Solicitar cotización»); ?ejemplo, ?notas y ?captura
        # son solo del prototipo y se quitan
        consulta, _, ancla = resto[1:].partition('#')
        utiles = '&'.join(q for q in consulta.split('&') if q and q.split('=')[0] not in ('ejemplo', 'notas', 'captura'))
        resto = ('?' + utiles if utiles else '') + ('#' + ancla if ancla else '')
    return destino + resto


def rutas_en_guion(js):
    """Las direcciones y fotos del prototipo escritas dentro de un guion ('mesa.html') pasan a las de Shopify, y los enlaces que
    el prototipo marcaba como «todavía no existe» (data-proto, los que no terminan en .html) ya existen en la tienda."""
    js = re.sub(r"(['\"])([\w-]+\.html(?:[?#][^'\"]*)?)\1", lambda m: m.group(1) + ruta(m.group(2)) + m.group(1), js)
    # Fotos con la ruta del prototipo ('fotos/escenas/arco-ideas.webp') → su dirección en assets/ (el guion va dentro de la sección)
    def foto_asset(m):
        nombre = nombre_asset(m.group(2))
        return m.group(1) + '{{ "%s" | asset_url }}' % nombre + m.group(1) if nombre else m.group(0)
    js = re.sub(r"(['\"])((?:fotos/[\w-]+|marca)/[\w.-]+)\1", foto_asset, js)
    return re.sub(r"'data-proto': ![\w.]+\.endsWith\('\.html'\)", "'data-proto': false", js)


# ---------------------------------------------------------------- Fotos y logo → assets/
# Los videos no van en assets/ (18/12/2026): Shopify no asegura que acepte .mp4 ahí. Van en Contenido > Archivos.
# Si en el editor no se elige ninguno, la portada usa los del prototipo (VIDEO_PREDETERMINADO, más abajo).
CARPETAS = (('fotos/escenas', 'escena-'), ('fotos/recortes', 'recorte-'), ('fotos/piezas', 'pieza-'), ('marca', 'marca-'),
            ('letras', 'letra-'))


def medidas(src):
    """Ancho y alto en píxeles de una foto del prototipo (webp, png, jpg o svg), para los atributos width y height: reservan
    su lugar mientras carga. None si no es un archivo del prototipo o no se puede leer."""
    ruta = os.path.join(PROTO, src.split('?')[0].split('#')[0])
    if not os.path.isfile(ruta):
        return None
    with open(ruta, 'rb') as f:
        b = f.read(65536)
    try:
        if b[:4] == b'RIFF' and b[8:12] == b'WEBP':
            k = b[12:16]
            if k == b'VP8X':
                return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
            if k == b'VP8 ':
                return int.from_bytes(b[26:28], 'little') & 0x3fff, int.from_bytes(b[28:30], 'little') & 0x3fff
            if k == b'VP8L':
                v = int.from_bytes(b[21:25], 'little')
                return (v & 0x3fff) + 1, ((v >> 14) & 0x3fff) + 1
        if b[:8] == b'\x89PNG\r\n\x1a\n':
            return int.from_bytes(b[16:20], 'big'), int.from_bytes(b[20:24], 'big')
        if b[:2] == b'\xff\xd8':
            i = 2
            while i + 9 < len(b):
                if b[i] != 0xff:
                    i += 1
                    continue
                m = b[i + 1]
                if m in (0xc0, 0xc1, 0xc2):
                    return int.from_bytes(b[i + 7:i + 9], 'big'), int.from_bytes(b[i + 5:i + 7], 'big')
                i += 2 + int.from_bytes(b[i + 2:i + 4], 'big')
        if ruta.endswith('.svg'):
            s = b.decode('utf-8', 'ignore')
            caja = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', s)
            if caja:
                return round(float(caja.group(1))), round(float(caja.group(2)))
    except (ValueError, IndexError):
        pass
    return None


def nombre_asset(src):
    for carpeta, prefijo in CARPETAS:
        if src.startswith(carpeta + '/'):
            return prefijo + src[len(carpeta) + 1:]
    return None


def capas_tema(valor):
    """data-capas del bodegón: «ancha sala-visita|cerca sala-cerca» pasa a «ancha <foto> <foto de celular>|…» con las
    direcciones de assets/. El guion del inicio usa esas direcciones cuando vienen (en el prototipo arma fotos/escenas/…)."""
    fuera = []
    for par in valor.split('|'):
        if not par.strip():
            continue
        rol, nombre = par.split()
        urls = []
        for sufijo in ('', '-m'):
            src = 'fotos/escenas/%s%s.webp' % (nombre, sufijo)
            if not os.path.isfile(os.path.join(PROTO, src)):
                raise SystemExit('Falta la capa del bodegón ' + src)
            urls.append("{{ '%s' | asset_url }}" % nombre_asset(src))
        fuera.append(' '.join([rol] + urls))
    return '|'.join(fuera)


# Video de la portada: dos ajustes de video (computador y celular). De cada video se toma la versión MP4 más ancha que no
# pase de 1920 px (celular: 1080 px); si ninguna cumple, la primera MP4. Sin video no se escribe data-video y queda la foto.
VIDEO_AJUSTES = [
    {'type': 'header', 'content': 'Video de la portada'},
    {'type': 'video', 'id': 'video', 'label': 'Video para computador',
     'info': 'Horizontal 16:9 (1920 × 1080), sin sonido, de 8 a 15 segundos. Se sube en Contenido > Archivos. Si queda vacío, se ve el video del prototipo (portada.mp4).'},
    {'type': 'video', 'id': 'video_celular', 'label': 'Video para celular',
     'info': 'Vertical 4:5 (720 × 900). Si queda vacío, el celular usa el de computador.'},
]
VIDEO_LIQUID = '''{%- liquid
  assign video_cel = section.settings.video
  if section.settings.video_celular
    assign video_cel = section.settings.video_celular
  endif
  assign url_video = ''
  assign ancho = 0
  for f in section.settings.video.sources
    if f.mime_type == 'video/mp4'
      if url_video == blank
        assign url_video = f.url
      endif
      if f.width <= 1920 and f.width > ancho
        assign url_video = f.url
        assign ancho = f.width
      endif
    endif
  endfor
  assign url_video_cel = ''
  assign ancho = 0
  for f in video_cel.sources
    if f.mime_type == 'video/mp4'
      if url_video_cel == blank
        assign url_video_cel = f.url
      endif
      if f.width <= 1080 and f.width > ancho
        assign url_video_cel = f.url
        assign ancho = f.width
      endif
    endif
  endfor
  if url_video == blank
    assign url_video = url_video_cel
  endif
  if url_video == blank
    assign url_video = '@@VIDEO_ESCRITORIO@@'
    assign url_video_cel = '@@VIDEO_CELULAR@@'
  endif
-%}
'''
# Video del prototipo cuando el editor no tiene ninguno elegido (el negocio, 19/12/2026: «se supone que el video de la
# portada es el del prototipo»). Son portada.mp4 (1080p) y portada-m.mp4 (720 × 900) subidos a Contenido > Archivos de
# hq1p0m-hi el 19/12/2026; si se borran de Archivos, la portada se queda con la foto (el video solo se muestra cuando arranca).
VIDEO_PREDETERMINADO = (
    'https://cdn.shopify.com/videos/c/vp/771797f277c24266a63bfcc05c77cb15/'
    '771797f277c24266a63bfcc05c77cb15.HD-1080p-2.5Mbps-105849867.mp4',
    'https://cdn.shopify.com/videos/c/vp/df48151068724b019b1eacd03b79e4c6/'
    'df48151068724b019b1eacd03b79e4c6.HD-720p-1.6Mbps-105849868.mp4',
)
VIDEO_LIQUID = (VIDEO_LIQUID.replace('@@VIDEO_ESCRITORIO@@', VIDEO_PREDETERMINADO[0])
                .replace('@@VIDEO_CELULAR@@', VIDEO_PREDETERMINADO[1]))
VIDEO_ATRIBUTOS = ('{%- if url_video != blank %} data-video data-escritorio="{{ url_video | escape }}"'
                   ' data-celular="{{ url_video_cel | escape }}"{% endif -%}')


def copiar_recursos(salida):
    n = 0
    for carpeta, prefijo in CARPETAS:
        origen = os.path.join(PROTO, carpeta)
        if not os.path.isdir(origen):
            continue
        for f in sorted(os.listdir(origen)):
            p = os.path.join(origen, f)
            if os.path.isfile(p):
                shutil.copyfile(p, os.path.join(salida, 'assets', prefijo + f))
                n += 1
    return n


# ---------------------------------------------------------------- Estilos y guiones de los prototipos
def bloques(pagina, que='style'):
    s = leer(os.path.join(PROTO, pagina))
    # Las letras de la cabeza no van en los CSS: el tema las pone con snippets/letras.liquid (y correrían las posiciones [0], [1])
    s = re.sub(re.escape(sitio.LETRAS_INI) + '.*?' + re.escape(sitio.LETRAS_FIN), '', s, flags=re.S)
    if que == 'style':
        return re.findall(r'<style[^>]*>(.*?)</style>', s, re.S)
    return re.findall(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', s, re.S)


def sin_marcas_proto(css):
    """Las reglas del prototipo que no aplican en la tienda (notas, avisos de prototipo) se dejan: no estorban y no se ven."""
    return css


def estilos(salida):
    a = os.path.join(salida, 'assets')
    base = bloques('tienda.html')[0]                                   # base.css + sitio.py (cabecera, menú, pie, galerías)
    escribir(os.path.join(a, 'hqh-base.css'), '/* Generado desde prototipos/tienda.html: base.css y SITIO_CSS */\n' + base + TEMA_CSS)
    escribir(os.path.join(a, 'hqh-categoria.css'), '/* Generado desde prototipos/tienda.html */\n' + bloques('tienda.html')[1])
    escribir(os.path.join(a, 'hqh-paginas.css'), '/* Generado desde prototipos/nosotros.html (estilos de páginas, carrito y cuenta) */\n'
             + bloques('nosotros.html')[1])
    escribir(os.path.join(a, 'hqh-inicio.css'), '/* Generado desde prototipos/inicio.html */\n' + '\n'.join(bloques('inicio.html')) + TEMA_CSS)
    escribir(os.path.join(a, 'hqh-ficha.css'), '/* Generado desde prototipos/ficha-producto.html */\n' + bloques('ficha-producto.html')[0] + TEMA_CSS)
    # El cuestionario es una página hecha a mano y completa: su primer bloque de estilos trae los tokens, su propia cabecera
    # y los estilos del cuestionario. Antes se saltaba entero y la página salía sin estilos en la tienda (19/12/2026,
    # el negocio: «la página de cotización se ve mal»). Ahora se toman sus estilos propios, encerrados en .quiz-pagina
    q = bloques('quiz-orientacion.html')
    escribir(os.path.join(a, 'hqh-quiz.css'), '/* Generado desde prototipos/quiz-orientacion.html: estilos propios del cuestionario */\n'
             + css_quiz(q[0]) + '\n' + '\n'.join(q[1:]))


# ---------------------------------------------------------------- Estilos del cuestionario
QUIZ_CAJA = 'quiz-pagina'   # envoltura de la sección (en el prototipo el cuestionario vive directo en <main>)
# Reglas del prototipo que el tema ya tiene o que chocarían con la cabecera y el pie de la tienda
QUIZ_FUERA = re.compile(r'^(:root|\*|html|body|a|:focus-visible|\.salto(:focus)?|\.oculto-visual|\.cabecera|\.marca|\.ayuda'
                        r'|\.pendiente|\.aviso-datos( a)?|\.wa-flotante.*)$')
QUIZ_SIN_CAJA = re.compile(r'^\.aviso$')   # el aviso flotante se agrega al <body>, fuera de la envoltura


def _reglas_css(css):
    """(encabezado, cuerpo) de cada regla de primer nivel; el cuerpo de un @media trae sus propias reglas."""
    salida, i = [], 0
    while True:
        j = css.find('{', i)
        if j < 0:
            return salida
        nivel, k = 1, j + 1
        while nivel:
            nivel += {'{': 1, '}': -1}.get(css[k], 0)
            k += 1
        salida.append((css[i:j].strip(), css[j + 1:k - 1]))
        i = k


def _selectores(encabezado):
    partes, nivel, actual = [], 0, ''
    for c in encabezado:
        nivel += {'(': 1, ')': -1}.get(c, 0)
        if c == ',' and not nivel:
            partes.append(actual.strip()); actual = ''
        else:
            actual += c
    return partes + [actual.strip()]


def css_quiz(css):
    """Estilos propios del cuestionario, encerrados en .quiz-pagina para que no toquen la cabecera ni el pie."""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)

    def caja(sel):
        if QUIZ_SIN_CAJA.match(sel):
            return sel
        if sel == 'main' or sel.startswith('main.'):
            return '.' + QUIZ_CAJA + sel[4:]
        return '.%s %s' % (QUIZ_CAJA, sel[5:] if sel.startswith('main ') else sel)

    def pasar(css):
        fuera = []
        for encabezado, cuerpo in _reglas_css(css):
            if encabezado.startswith('@keyframes'):
                fuera.append('%s{%s}' % (encabezado, cuerpo))
            elif encabezado.startswith('@'):
                dentro = pasar(cuerpo)
                if dentro:
                    fuera.append('%s{\n%s\n}' % (encabezado, dentro))
            else:
                sels = [s for s in _selectores(encabezado) if not QUIZ_FUERA.match(s)]
                if sels:
                    fuera.append('%s{%s}' % (','.join(caja(s) for s in sels), cuerpo.strip()))
        return '\n'.join(fuera)

    # En celular la barra de botones queda fija abajo: el botón de WhatsApp sube para no taparla (como en el prototipo)
    return pasar(css) + '\n@media (max-width:719px){.wa-flotante{bottom:calc(96px + env(safe-area-inset-bottom))}}\n'


# Lo que la tienda necesita además de los estilos del prototipo: notas ocultas siempre, formularios de Shopify y paginación
TEMA_CSS = r'''
/* ===== Tema de Shopify (herramientas/construir_tema.py) ===== */
.nota,.pendiente,.proto,.solo-proto{display:none!important}
.mini img{display:block;width:100%;height:100%;object-fit:cover}   /* foto de la pieza en la hoja del carrito (20/12/2026) */
.paginacion{display:flex;flex-wrap:wrap;gap:var(--s2);justify-content:center;margin:var(--s6) 0;list-style:none;padding:0}
.paginacion a,.paginacion span{display:inline-grid;place-content:center;min-width:44px;min-height:44px;padding:0 var(--s3);border:1px solid var(--perla);border-radius:2px;text-decoration:none}
.paginacion [aria-current]{background:var(--tinta);color:var(--hueso);border-color:var(--tinta)}
.errores-form{background:var(--error-fondo);color:var(--error);padding:var(--s3) var(--s4);border-radius:2px;margin:0 0 var(--s4)}
.errores-form ul{margin:var(--s2) 0 0;padding-left:var(--s5)}
.texto-shopify{max-width:72ch;line-height:1.65}
.texto-shopify h2,.texto-shopify h3{margin:var(--s6) 0 var(--s3)}
.texto-shopify p,.texto-shopify ul,.texto-shopify ol,.texto-shopify table{margin:0 0 var(--s4)}
.texto-shopify table{border-collapse:collapse;width:100%}
.texto-shopify th,.texto-shopify td{border-bottom:1px solid var(--perla);padding:var(--s2);text-align:left;vertical-align:top}
.cuenta-tienda{max-width:560px;margin:var(--s6) auto}
.cuenta-tienda .campo{display:grid;gap:var(--s1);margin:0 0 var(--s4)}
.cuenta-tienda input,.cuenta-tienda select{font:inherit;min-height:48px;padding:0 var(--s3);border:1px solid var(--piedra);border-radius:2px;background:#fff;color:var(--tinta)}
.tabla-pedidos{width:100%;border-collapse:collapse;margin:var(--s4) 0}
.tabla-pedidos th,.tabla-pedidos td{padding:var(--s3) var(--s2);border-bottom:1px solid var(--perla);text-align:left}
'''


# ---------------------------------------------------------------- Conversión de HTML a sección de Shopify
VACIOS = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}
FIJO = {'script', 'style', 'svg', 'title', 'option', 'textarea', 'template', 'noscript', 'code'}
QUITAR = {'nota', 'pendiente', 'proto', 'solo-proto'}
LETRA = re.compile(r'[A-Za-zÁÉÍÓÚÑáéíóúñü0-9]')


def atributos(attrs):
    fuera = []
    for k, v in attrs:
        if v is None:
            fuera.append(' ' + k)
        elif '{{' in v or '{%' in v:
            fuera.append(' %s="%s"' % (k, v))
        else:
            fuera.append(' %s="%s"' % (k, html.escape(v, quote=True)))
    return ''.join(fuera)


class Conversor(HTMLParser):
    """Recorre un trozo de HTML del prototipo y lo devuelve como Liquid con ajustes para cada texto y cada foto."""

    def __init__(self, prefijo=''):
        super().__init__(convert_charrefs=True)
        self.fuera, self.ajustes, self.pila = [], [], []
        self.quitar = 0          # profundidad dentro de un elemento que se quita
        self.fijo = 0            # dentro de script, style o svg
        self.n_txt = self.n_img = 0
        self.prefijo = prefijo
        self.titulo = None

    # -- ajustes
    def texto(self, t):
        self.n_txt += 1
        id_ = 't%d' % self.n_txt
        limpio = re.sub(r'\s+', ' ', t).strip()
        if re.fullmatch(r'\[[^\]]*[a-záéíóú][^\]]*\]', limpio):
            limpio = limpio[1:-1]          # nombres de ejemplo entre corchetes: el cliente los lee sin ellos (ALTA_JS del prototipo)
        etiqueta = 'Texto %d: %s' % (self.n_txt, limpio[:34] + ('…' if len(limpio) > 34 else ''))
        self.ajustes.append({'type': 'textarea' if len(limpio) > 90 else 'text', 'id': id_, 'label': etiqueta, 'default': limpio})
        if self.titulo is None and self.pila and self.pila[-1][0] in ('h1', 'h2'):
            self.titulo = limpio
        return '{{ section.settings.%s | escape }}' % id_

    def foto(self, src, alt):
        self.n_img += 1
        id_ = 'foto%d' % self.n_img
        self.ajustes.append({'type': 'image_picker', 'id': id_, 'label': 'Foto %d' % self.n_img,
                             'info': 'Vacía, se ve la foto del prototipo (%s).' % src.split('/')[-1][:40]})
        local = nombre_asset(src)
        respaldo = "{{ '%s' | asset_url }}" % local if local else html.escape(src, quote=True)
        return (('{%%- if section.settings.%s -%%}{{ section.settings.%s | image_url: width: 1800 }}{%%- else -%%}%s{%%- endif -%%}' % (id_, id_, respaldo)),
                ('{%%- if section.settings.%s.alt != blank -%%}{{ section.settings.%s.alt | escape }}{%%- else -%%}%s{%%- endif -%%}'
                 % (id_, id_, html.escape(alt or '', quote=True))), id_, medidas(src) if local else None)

    @staticmethod
    def medidas_foto(id_, wh, a):
        """Atributos de rendimiento de una foto del editor (19/12/2026). Con foto elegida: srcset con los anchos que tenga
        (snippets/foto-srcset), para que el navegador pida al CDN de Shopify el tamaño que se ve según «sizes» y no siempre
        1800 px; ancho y alto de la foto. Sin foto: ancho y alto del archivo del prototipo. Devuelve (pares, extra)."""
        s = 'section.settings.' + id_
        tamanos = '' if a.get('sizes') else (' sizes="auto, 100vw"' if a.get('loading') == 'lazy' else ' sizes="100vw"')
        extra = '{%%- if %s %%} srcset="{%%- render \'foto-srcset\', foto: %s -%%}"%s{%% endif -%%}' % (s, s, tamanos)
        if 'width' in a or 'height' in a:
            return [], extra
        if wh:
            return [('width', '{%%- if %s -%%}{{ %s.width }}{%%- else -%%}%d{%%- endif -%%}' % (s, s, wh[0])),
                    ('height', '{%%- if %s -%%}{{ %s.height }}{%%- else -%%}%d{%%- endif -%%}' % (s, s, wh[1]))], extra
        # Respaldo remoto (foto de banco): sin medidas conocidas; las pone la foto propia cuando se elige
        return [], extra.replace('{% endif -%}', ' width="{{ %s.width }}" height="{{ %s.height }}"{%% endif -%%}' % (s, s))

    # -- recorrido
    def handle_starttag(self, tag, attrs, vacio=False):
        clases = set((dict(attrs).get('class') or '').split())
        if self.quitar or (clases & QUITAR):
            if tag not in VACIOS and not vacio:
                self.quitar += 1
            return
        if tag in FIJO:
            self.fijo += tag not in VACIOS and not vacio
        a = dict(attrs)
        nuevos, extra, sin_foto = [], '', None
        # Foto de celular de un <picture> (dirección de arte: recorte 4:5 de la portada, 20/12/2026). Antes se perdía su srcset
        # y el celular bajaba la foto 16:9 de escritorio. Va con el archivo del prototipo y solo mientras la sección no tenga foto
        # propia: con foto elegida manda el srcset de esa foto (la <img> que sigue es la foto N+1 de la sección).
        if tag == 'source' and a.get('srcset') and a.get('media') and not self.fijo:
            sin_foto = 'foto%d' % (self.n_img + 1)
        if 'data-video' in a:       # portada: el video sale de los ajustes de video, no de videos/ del prototipo
            self.fuera.append(VIDEO_LIQUID)
            self.ajustes.extend(VIDEO_AJUSTES)
            extra = VIDEO_ATRIBUTOS
        for k, v in attrs:
            if extra and k in ('data-video', 'data-escritorio', 'data-celular'):
                continue
            if k == 'href' and v:
                v = ruta(v)
            elif k == 'data-capas' and v:
                v = capas_tema(v)
            elif k in ('src', 'poster') and v and tag in ('img', 'source', 'video') and not v.startswith('{'):
                if tag == 'img' and not self.fijo:
                    src, alt, id_, wh = self.foto(v, a.get('alt'))
                    nuevos.append(('src', src))
                    nuevos.append(('alt', alt))
                    pares, mas = self.medidas_foto(id_, wh, a)
                    nuevos.extend(pares)
                    extra += mas
                    continue
                local = nombre_asset(v)
                if local:
                    v = "{{ '%s' | asset_url }}" % local
            elif k == 'alt' and tag == 'img' and not self.fijo:
                continue            # lo pone foto()
            elif k == 'srcset' and sin_foto:
                v = ', '.join(' '.join([("{{ '%s' | asset_url }}" % nombre_asset(c.split()[0])) if nombre_asset(c.split()[0]) else c.split()[0]] + c.split()[1:])
                              for c in v.split(','))
            elif k in ('srcset', 'data-ref', 'data-clave'):
                continue
            elif k == 'action' and v:
                v = ruta(v)
            nuevos.append((k, v))
        etiqueta = '<%s%s%s%s>' % (tag, atributos(nuevos), extra, ' /' if vacio and self.fijo else '')
        if sin_foto:
            etiqueta = '{%%- unless section.settings.%s -%%}%s{%%- endunless -%%}' % (sin_foto, etiqueta)
        self.fuera.append(etiqueta)
        if tag not in VACIOS and not vacio:
            self.pila.append((tag, clases))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs, vacio=True)

    def handle_endtag(self, tag):
        if self.quitar:
            if tag not in VACIOS:
                self.quitar -= 1
            return
        if tag in VACIOS:
            return
        while self.pila:
            t, _ = self.pila.pop()
            if t == tag:
                break
        if tag in FIJO and self.fijo:
            self.fijo -= 1
        self.fuera.append('</%s>' % tag)

    def handle_data(self, data):
        if self.quitar:
            return
        if self.fijo or not LETRA.search(data):
            self.fuera.append(data if self.fijo else html.escape(data, quote=False))
            return
        izq = data[:len(data) - len(data.lstrip())]
        der = data[len(data.rstrip()):]
        self.fuera.append(izq + self.texto(data) + der)

    def handle_comment(self, data):
        pass

    def resultado(self):
        return ''.join(self.fuera)


# ---------------------------------------------------------------- Listas de piezas → productos de una colección
LISTA_PIEZAS = re.compile(r'(<ul class="[^"]*\b(?P<cl>nuevo-lista|estanteria)\b[^"]*"[^>]*>)(?P<cuerpo>.*?)(</ul>)', re.S)


def listas_de_piezas(trozo):
    """Cambia la lista de piezas de ejemplo por un marcador; después se pone el bucle de la colección elegida."""
    encontradas = []

    def cambiar(m):
        estilo = 'nueva' if m.group('cl') == 'nuevo-lista' else 'estante'
        n = len(re.findall(r'<li class="(?:nueva|tarjeta)', m.group('cuerpo')))
        encontradas.append((estilo, n))
        return m.group(1) + '@@PIEZAS%d@@' % (len(encontradas) - 1) + m.group(4)
    return LISTA_PIEZAS.sub(cambiar, trozo), encontradas


def bucle_piezas(i, estilo, n):
    return ('{%%- assign col = section.settings.coleccion%d -%%}{%%- if col == blank -%%}{%%- assign col = collections[\'%s\'] -%%}{%%- endif -%%}'
            '{%%- for product in col.products limit: section.settings.cuantas%d -%%}'
            '{%%- render \'tarjeta\', product: product, estilo: \'%s\', posicion: forloop.index -%%}'
            '{%%- else -%%}<li class="vacia-coleccion">Elija una colección con piezas en Personalizar.</li>{%%- endfor -%%}'
            % (i, 'lo-nuevo' if estilo == 'nueva' else 'seleccion-del-inicio', i, estilo)), [
        {'type': 'collection', 'id': 'coleccion%d' % i, 'label': 'Colección de las piezas',
         'info': 'Vacía, se usa la colección «%s».' % ('lo-nuevo' if estilo == 'nueva' else 'seleccion-del-inicio')},
        {'type': 'range', 'id': 'cuantas%d' % i, 'label': 'Cuántas piezas', 'min': 2, 'max': 24, 'step': 1, 'default': max(4, min(24, n))}]


# Nombre de la sección en el editor de Shopify (máximo 25 caracteres). Sin esta tabla sale el título cortado
# («Decoración y regalos para»), y el negocio no encontraba la portada (19/12/2026: «no encuentro la sección»).
NOMBRES_EDITOR = {
    'Decoración y regalos para': 'Portada con video',
    'Descubra esas cosas que': 'Bodegón con scroll',
    'Lo que dicen quienes': 'Testimonios',
    'Regalos que se guardan': 'Banda de temporada',
    'Mire cada colección': 'Galería de colecciones',
    'Calidad que se ve': 'Materiales',
    'Recorra la tienda': 'Cierre del inicio',
    'Precios especiales solo': 'Ventana de bienvenida',
}


def a_seccion(trozo, nombre, origen, envoltura=None, extra_css=None, guion=''):
    """Una sección de Shopify a partir de un trozo de HTML del prototipo."""
    trozo, listas = listas_de_piezas(trozo)
    c = Conversor()
    c.feed(trozo)
    c.close()
    cuerpo = c.resultado()
    ajustes = list(c.ajustes)
    for i, (estilo, n) in enumerate(listas):
        liquid, aj = bucle_piezas(i, estilo, n)
        cuerpo = cuerpo.replace('@@PIEZAS%d@@' % i, liquid)
        ajustes = aj + ajustes
    if envoltura:
        cuerpo = envoltura[0] + cuerpo + envoltura[1]
    titulo = (c.titulo or nombre).replace('¿', '').replace('?', '')
    for inicio_titulo, corto in NOMBRES_EDITOR.items():
        if titulo.startswith(inicio_titulo):
            titulo = corto
    esquema = {'name': (titulo[:25]).strip(), 'settings': ajustes}
    if nombre.startswith('inicio-'):
        esquema['presets'] = [{'name': (titulo[:25]).strip()}]
        esquema['enabled_on'] = {'templates': ['index']}
    if len(json.dumps(esquema, ensure_ascii=False)) > 120000:
        raise SystemExit('La sección %s quedó demasiado grande para Shopify' % nombre)
    return (AVISO.replace('@@', origen) + cuerpo.strip() + '\n' + guion
            + '\n{% schema %}\n' + json.dumps(esquema, ensure_ascii=False, indent=2) + '\n{% endschema %}\n'), len(ajustes)


# ---------------------------------------------------------------- Inicio
def inicio(salida):
    s = leer(os.path.join(PROTO, 'inicio.html'))
    main = re.search(r'<main[^>]*>(.*?)</main>', s, re.S).group(1)
    partes = re.findall(r'(<section class="sec.*?</section>)', main, re.S)
    orden, resumen = {}, []
    for k, trozo in enumerate(partes, 1):
        ident = re.search(r'aria-labelledby="([^"]+)"', trozo).group(1)
        nombre = 'inicio-%02d' % k
        liquid, n = a_seccion(trozo, nombre, 'inicio.html (sección %s)' % ident)
        escribir(os.path.join(salida, 'sections', nombre + '.liquid'), liquid)
        orden[nombre] = {'type': nombre, 'settings': {}}
        resumen.append((nombre, n))
    plantilla = {'sections': orden, 'order': list(orden)}
    escribir(os.path.join(salida, 'templates', 'index.json'), json.dumps(plantilla, ensure_ascii=False, indent=2) + '\n')
    # Guiones propios del inicio (sin el carrito y el sitio comunes, que ya carga el tema)
    propios = [g for g in bloques('inicio.html', 'script') if 'carrito-comun' not in g and not re.search(r'window\.hqhCarrito\s*=', g)
               and 'Sitio: cuenta, carrito, favoritos' not in g and 'const WHATSAPP' not in g]
    js = '\n;\n'.join(g.strip() for g in propios)
    # El modal de bienvenida guarda la suscripción en Shopify (hqh-carrito.js · hqhSuscribir); el botón de prueba del prototipo no existe
    marca = "d.dataset.suscrito = '1'; guardar({ suscrito: true, fecha: Date.now() });"
    assert marca in js, 'cambió el guion del modal de bienvenida'
    js = js.replace(marca, marca + " if (window.hqhSuscribir) hqhSuscribir({ correo, conCorreo: cC, celular: cel, wa: cW, lugar: 'bienvenida' });")
    js = js.replace("document.getElementById('bv-proto').addEventListener", "document.getElementById('bv-proto')?.addEventListener")
    escribir(os.path.join(salida, 'assets', 'hqh-inicio.js'), '/* Generado desde prototipos/inicio.html: guiones propios del inicio */\n' + js + '\n')
    # El modal de bienvenida va en el tema (sección del grupo del pie), desde el mismo marcado
    m = re.search(r'(<dialog class="bv".*?</dialog>)', s, re.S)
    if m:
        liquid, n = a_seccion(m.group(1), 'bienvenida', 'inicio.html (modal de bienvenida)',
                              envoltura=('{%- if template.name == \'index\' and section.settings.activo -%}\n', '\n{%- endif -%}'))
        liquid = liquid.replace('"settings": [', '"settings": [\n    {"type": "checkbox", "id": "activo", "label": "Mostrar el modal de bienvenida", "default": true},', 1)
        escribir(os.path.join(salida, 'sections', 'bienvenida.liquid'), liquid)
        resumen.append(('bienvenida', n))
    return resumen


# ---------------------------------------------------------------- Páginas de información
# La copia de prototipos/base.js que llevan las páginas (su comportamiento ya está en hqh-sitio.js) se reconoce por su primera
# línea. Antes se reconocía por «const WHATSAPP», y eso dejaba fuera el guion del quiz, que declara su propio número: el quiz
# salía en blanco en la tienda (19/12/2026, el negocio: «solicitar cotización está en blanco»).
BASE_JS = 'comportamiento compartido de inicio y categoría'


def paginas(salida):
    resumen = []
    for nombre in PAGINAS:
        archivo = os.path.join(PROTO, nombre + '.html')
        if not os.path.exists(archivo):
            continue
        s = leer(archivo)
        main = re.search(r'<main([^>]*)>(.*?)</main>', s, re.S)
        clase = re.search(r'class="([^"]*)"', main.group(1))
        envoltura = ('<div class="%s">\n' % (QUIZ_CAJA if nombre == 'quiz-orientacion' else clase.group(1) if clase else 'ancho'), '\n</div>')
        # Guiones propios de la página (los comunes ya van en el tema)
        propios = [g for g in bloques(nombre + '.html', 'script') if 'carrito-comun' not in g and not re.search(r'window\.hqhCarrito\s*=', g)
                   and 'Sitio: cuenta, carrito, favoritos' not in g and BASE_JS not in g and 'Alta fidelidad' not in g]
        guion = ''.join('<script>\n%s\n</script>\n' % rutas_en_guion(g.strip()) for g in propios)
        liquid, n = a_seccion(main.group(2), 'pagina-' + nombre, nombre + '.html', envoltura=envoltura, guion=guion)
        escribir(os.path.join(salida, 'sections', 'pagina-%s.liquid' % nombre), liquid)
        plantilla = {'sections': {'principal': {'type': 'pagina-' + nombre, 'settings': {}}}, 'order': ['principal']}
        escribir(os.path.join(salida, 'templates', 'page.%s.json' % nombre), json.dumps(plantilla, ensure_ascii=False, indent=2) + '\n')
        resumen.append(('pagina-' + nombre, n))
    return resumen


# ---------------------------------------------------------------- Fuentes escritas a mano
def copiar_fuente(salida):
    for base, _, archivos in os.walk(FUENTE):
        for f in archivos:
            origen = os.path.join(base, f)
            destino = os.path.join(salida, os.path.relpath(origen, FUENTE))
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            texto = leer(origen)
            # Valores que tienen su única fuente en sitio.py
            texto = (texto.replace('__FLECHAS_JS__', sitio.FLECHAS_JS)
                          .replace('__ENVIO_GRATIS__', str(sitio.ENVIO_GRATIS))
                          .replace('__NOMBRE_LEGAL__', sitio.NOMBRE_LEGAL)
                          .replace('__NIT__', sitio.NIT)
                          .replace('__DIRECCION__', sitio.DIRECCION))
            escribir(destino, texto)


def sin_rutas_del_prototipo(salida):
    """Una foto o video con la ruta del prototipo (fotos/…, videos/…, marca/…) no existe en Shopify: la tienda pediría
    /fotos/… y recibiría un 404. Así pasó el 18/12/2026 con el video de la portada; desde entonces la construcción se detiene."""
    malas = []
    for carpeta in ('layout', 'sections', 'snippets', 'templates', 'assets'):
        for f in sorted(os.listdir(os.path.join(salida, carpeta))):
            if not f.endswith(('.liquid', '.json', '.css')):
                continue
            for m in re.finditer(r'''["'(=](?:\.\./)*(?:fotos|videos|marca|letras)/[^"')\s]*''', leer(os.path.join(salida, carpeta, f))):
                malas.append('%s/%s: %s' % (carpeta, f, m.group(0)[1:]))
    if malas:
        raise SystemExit('Rutas del prototipo que Shopify no encuentra:\n  ' + '\n  '.join(malas))


def main():
    salida = os.path.join(RAIZ, sys.argv[1] if len(sys.argv) > 1 else 'tema')
    for d in ('assets', 'config', 'layout', 'locales', 'sections', 'snippets', 'templates'):
        p = os.path.join(salida, d)
        if os.path.isdir(p):
            shutil.rmtree(p)
        os.makedirs(p)
    copiar_fuente(salida)
    n = copiar_recursos(salida)
    escribir(os.path.join(salida, 'snippets', 'letras.liquid'),   # las letras del manual desde assets/ (sitio.py · LETRAS)
             '{%- comment -%} Generado por construir_tema.py desde sitio.py · LETRAS {%- endcomment -%}\n'
             + sitio.letras(lambda a: "{{ 'letra-%s' | asset_url }}" % a,
                            lambda a: "{{ 'letra-%s' | asset_url | preload_tag: as: 'font', type: 'font/woff2' }}" % a) + '\n')
    estilos(salida)
    r = inicio(salida) + paginas(salida)
    sin_rutas_del_prototipo(salida)
    for nombre, k in r:
        print('  %-28s %3d ajustes' % (nombre, k))
    print('listo: tema en %s (%d fotos y logos)' % (os.path.relpath(salida, RAIZ), n))


if __name__ == '__main__':
    main()
