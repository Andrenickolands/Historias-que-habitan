"""Pasada de alta fidelidad: pone fotos (fotos.py) donde las páginas ya construidas tienen dibujos de marcador o recuadros [FOTO].

Se corre sola al final de construir_paginas.py, galeria_colecciones.py e inicio_secciones.py, y también a mano:
    python herramientas/alta_fidelidad.py prototipos
Es idempotente: una segunda pasada no cambia nada. Lo que no tiene foto conocida se queda con su dibujo.

Qué hace en cada página:
- Cada dibujo de pieza (<svg class="arte">) dentro de un enlace a una ficha o a una categoría pasa a ser su foto.
- La galería de cada ficha: foto principal, la pieza en un ambiente, el detalle y la escala.
- El inicio: la escena de Lo nuevo, la temporada, Nosotros y el cierre a todo el ancho.
- Las notas «[FOTO: …]» que ya tienen foto quedan marcadas para ocultarse en la vista para el cliente.
- Las letras: el bloque de sitio.LETRAS en la cabeza, en lugar del enlace a Google Fonts.
"""
import glob
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fotos  # noqa: E402
from sitio import poner_letras  # noqa: E402  letras servidas desde la tienda, en todas las páginas

SVG_ARTE = re.compile(r'<svg class="arte"[^>]*>.*?</svg>', re.S)
HREF = re.compile(r'<a\s[^>]*?href="([^"#?]*)')


def destino(href):
    """(clave, escena) de un enlace, o None."""
    if not href:
        return None
    archivo = href.rsplit('/', 1)[-1]
    clave = fotos.clave_de_pagina(archivo)
    if clave and fotos.fuente(clave):
        return clave, False
    esc = fotos.DESTINO_ESCENA.get(archivo)
    if esc and fotos.fuente(esc, True):
        return esc, True
    return None


def href_de(html, pos):
    """El href del enlace que contiene la posición; si no hay, el primer enlace a una pieza que viene después
    (los paneles de la galería del inicio dibujan la pieza antes de su enlace)."""
    a = html.rfind('<a ', 0, pos)
    if a != -1 and html.rfind('</a>', 0, pos) < a:
        m = HREF.match(html, a)
        if m:
            return m.group(1)
    siguiente = html.find('<svg class="arte"', pos + 10)
    tramo = html[pos:siguiente if siguiente != -1 else pos + 2500][:2500]
    m = re.search(r'href="((?:pieza-[^"#?]+|ficha-producto|ficha-lampara|lampara-\d)\.html)', tramo)
    return m.group(1) if m else None


def ambiente(clave):
    if any(k in clave for k in ('copa', 'plato', 'vajilla', 'cuenco', 'azucarera', 'bandeja')):
        return 'ambiente-mesa'
    if any(k in clave for k in ('flor', 'ramo', 'arreglo', 'centro')):
        return 'ambiente-flores'
    return 'ambiente-sala'


LUGAR = {'ambiente-sala': 'En la sala', 'ambiente-mesa': 'En el comedor', 'ambiente-flores': 'En una mesa con flores', 'ambiente-repisa': 'En una repisa'}


def otro_ambiente(clave):
    """Un segundo lugar donde vive la pieza, distinto del primero."""
    return {'ambiente-mesa': 'ambiente-flores'}.get(ambiente(clave), 'ambiente-mesa')


def con_lugar(escena, alt, sizes):
    """Foto de ambiente con un rótulo corto del lugar (sala, comedor, repisa)."""
    foto = fotos.img(escena, alt, escena=True, sizes=sizes)
    return foto + ('<span class="foto-lugar">%s</span>' % LUGAR[escena] if foto and escena in LUGAR else '')


def blog_foto(html):
    """La foto de la entrada del blog que acompaña a la historia de la pieza."""
    def una(m):
        escena = fotos.DESTINO_ESCENA.get(m.group(1))
        foto = fotos.img(escena, '', escena=True, sizes='(min-width: 960px) 30vw, 120px') if escena else ''
        return '<span class="blog-foto" data-escena-de="%s">%s</span>' % (m.group(1), foto or '[FOTO DE LA HISTORIA]')
    return re.sub(r'<span class="blog-foto" data-escena-de="([^"]+)">\[FOTO DE LA HISTORIA\]</span>', una, html)


def galeria_ficha(html, archivo):
    """Ficha: la primera foto es la pieza; después, un ambiente, el detalle, otro ambiente y la escala (en una repisa)."""
    clave = fotos.clave_de_pagina(archivo)
    if not clave or not fotos.fuente(clave):
        return html
    nombre = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S)
    alt = re.sub(r'<[^>]+>', '', nombre.group(1)).strip().strip('[]') if nombre else ''
    grande = '(min-width: 960px) 50vw, 100vw'
    # 1 · La foto principal (antes: el dibujo sobre la repisa)
    html = re.sub(r'<li class="con-arte">.*?</li>',
                  lambda m: '<li class="con-foto">%s</li>' % fotos.img(clave, alt, sizes=grande, carga='eager', extra=' fetchpriority="high"'),
                  html, count=1, flags=re.S)
    # 2 a 5 · Un ambiente, el detalle, otro ambiente y la escala
    reemplazos = [
        ('En un ambiente', lambda: con_lugar(ambiente(clave), '%s en un ambiente' % alt, grande)),
        ('Detalle del acabado', lambda: fotos.img(clave, 'Detalle del acabado de %s' % alt, clase='foto-img foto-detalle', sizes=grande)),
        ('En otro ambiente', lambda: con_lugar(otro_ambiente(clave), '%s en otro ambiente' % alt, grande)),
        ('Escala, junto a un objeto conocido', lambda: con_lugar('ambiente-repisa', '%s junto a otros objetos, para ver su tamaño' % alt, grande)),
    ]
    for texto, hacer in reemplazos:
        html = html.replace('<li>[FOTO DEL PRODUCTO]<br>%s</li>' % texto, '<li class="con-foto">%s</li>' % hacer(), 1)
    return html


FOTOS_FICHA = re.compile(r'<ul class="fotos pista[^>]*id="fotos"[^>]*>(.*?)</ul>', re.S)
MINIS = re.compile(r'<ul class="miniaturas pista" id="miniaturas" aria-label="Elegir una foto">.*?</ul>', re.S)
ATRIB = lambda tag, nombre: (re.search(r'\s%s="([^"]*)"' % nombre, tag) or [None, ''])[1]


def miniaturas(html):
    """Ficha: una miniatura por foto de #fotos, en el mismo orden, y el contador «1 / N». Se rehace en cada pasada
    (así sigue a las fotos que se acaban de poner o refrescar). En Shopify: un {% for media in product.media %}."""
    lista, caja = FOTOS_FICHA.search(html), MINIS.search(html)
    if not lista or not caja:
        return html
    items = re.findall(r'<li\b[^>]*>(.*?)</li>', lista.group(1), re.S)
    total = len(items)
    botones = []
    for i, c in enumerate(items):
        img, svg = re.search(r'<img\b[^>]*>', c), re.search(r'<svg\b[^>]*>.*?</svg>', c, re.S)
        if img:   # la misma foto en tamaño chico: con srcset y sizes de 80 px el navegador baja la versión de 400 px
            srcset = ATRIB(img.group(0), 'srcset')
            # si la foto grande es un detalle recortado de otra (clase foto-detalle), la miniatura lleva el mismo recorte
            detalle = ' foto-detalle' if 'foto-detalle' in (ATRIB(img.group(0), 'class') or '') else ''
            dentro = '<img class="mini-img%s" src="%s"%s sizes="80px" alt="" loading="lazy" decoding="async">' % (
                detalle, ATRIB(img.group(0), 'src'), ' srcset="%s"' % srcset if srcset else '')
        elif svg:   # el dibujo de la pieza (o de la lámpara), con sus id propios para no repetirlos en la página
            pre = 'mini%d-' % (i + 1)
            dentro = re.sub(r'\bid="([^"]+)"', lambda m: 'id="%s%s"' % (pre, m.group(1)), svg.group(0))
            dentro = re.sub(r'(url\(#|href="#)([^")]+)', lambda m: m.group(1) + pre + m.group(2), dentro)
            dentro = re.sub(r'^<svg(?: class="[^"]*")?', '<svg class="mini-arte"', dentro, count=1)
        else:   # aún sin foto: el número de la foto
            dentro = '<span class="mini-num" aria-hidden="true">%d</span>' % (i + 1)
        # El nombre es corto («Foto 3 de 5»): la descripción de cada foto ya la dice la foto grande, no se repite
        botones.append('<li><button type="button" data-foto="%d" aria-controls="fotos"%s aria-label="Foto %d de %d">%s</button></li>'
                       % (i, ' aria-current="true"' if i == 0 else '', i + 1, total, dentro))
    nuevo = '<ul class="miniaturas pista" id="miniaturas" aria-label="Elegir una foto">%s</ul>' % (''.join(botones) if total > 1 else '')
    html = html[:caja.start()] + nuevo + html[caja.end():]
    # El contador, con el total de fotos de esta pieza (con una sola foto no se muestra)
    html = re.sub(r'<p class="cuenta-foto" id="cuenta-foto"[^>]*>',
                  '<p class="cuenta-foto" id="cuenta-foto"%s>' % ('' if total > 1 else ' hidden'), html, count=1)
    html = re.sub(r'(<span id="cuenta-ver" aria-hidden="true">)[^<]*', r'\g<1>1 / %d' % total, html, count=1)
    return re.sub(r'(<span class="oculto-visual" id="cuenta-leer" aria-live="polite">)[^<]*', r'\g<1>Foto 1 de %d' % total, html, count=1)


def lamparas(html, archivo):
    """Lámparas: la primera foto sigue siendo la ilustración que prende y apaga la luz; las demás son fotos."""
    clave = fotos.clave_de_pagina(archivo)
    if not clave or not fotos.fuente(clave):
        return html
    grande = '(min-width: 960px) 50vw, 100vw'

    def una(m):
        texto = m.group(1)
        if 'otro ambiente' in texto.lower():
            return '<li class="con-foto">%s</li>' % con_lugar('ambiente-repisa', 'La lámpara en otro ambiente', grande)
        if 'ambiente' in texto.lower():
            return '<li class="con-foto">%s</li>' % con_lugar('ambiente-sala', 'La lámpara en un ambiente', grande)
        return '<li class="con-foto">%s</li>' % fotos.img(clave, 'Lámpara: %s' % texto.strip().lower(), sizes=grande)
    return re.sub(r'<li>\[FOTO DEL PRODUCTO\]<br>([^<]*)</li>', una, html)


def inicio(html):
    """Recuadros [FOTO] del inicio aprobado."""
    # Lo nuevo: la escena dibujada pasa a ser una foto (el enlace «Lo quiero todo» se queda encima)
    html = re.sub(r'<span class="pendiente nuevo-foto-nota">.*?</span>\s*<span class="mesa" aria-hidden="true"></span>(?:<span class="pz"[^>]*>.*?</svg></span>)+',
                  lambda m: fotos.img('lo-nuevo', 'Piezas nuevas puestas en una sala', escena=True, clase='foto-img escena-img',
                                      sizes='(min-width: 960px) 50vw, 100vw'), html, count=1, flags=re.S)
    fijos = [
        (r'<div class="foto">\[FOTO: mesa con una caja de regalo abierta[^<]*</div>', 'temporada', 'Mesa puesta para una celebración, con velas y vajilla'),
        (r'<div class="foto">\[FOTO: Paula Heredia[^<]*<span class="pendiente">\[POR CONFIRMAR\]</span>\]</div>', 'nosotros', 'Repisa con piezas de decoración en una sala'),
    ]
    for patron, clave, alt in fijos:
        html = re.sub(patron, lambda m: '<div class="foto con-foto">%s</div>' % fotos.img(clave, alt, escena=True, sizes='(min-width: 960px) 50vw, 100vw'),
                      html, count=1)
    # ¿Qué lo trae hoy?: cada arco con su foto (el velo oscuro y el texto siguen encima)
    arcos = {'historias.html': 'arco-ideas', 'buscar.html': 'arco-buscar', 'coleccion-regalos.html': 'arco-regalos', 'descuentos.html': 'arco-descuentos'}
    html = re.sub(r'(<a href="([^"]+)"><span class="arco"><span class="arco-img">).*?(</span><span class="arco-txt">)',
                  lambda m: m.group(1) + fotos.img(arcos[m.group(2)], '', escena=True, sizes='(min-width: 960px) 25vw, 72vw') + m.group(3)
                  if m.group(2) in arcos else m.group(0), html, flags=re.S)
    # Cierre: la foto a todo el ancho detrás del texto
    html = re.sub(r'<div class="cierre2-img">.*?</svg></div>',
                  lambda m: '<div class="cierre2-img">%s</div>' % fotos.img('cierre', '', escena=True, sizes='100vw'), html, count=1, flags=re.S)
    html = re.sub(r'\s*<p class="cierre2-nota"><span class="pendiente(?: pend-foto)?">\[FOTO a todo el ancho[^<]*</span></p>', '', html, count=1)
    return html


FOTO_PUESTA = re.compile(r'<img class="foto-img[^"]*"[^>]*?\bdata-clave="([^"]+)"[^>]*>')


def refrescar(html):
    """Las fotos ya puestas toman la fuente de hoy: si llegó la foto real de esa clave, reemplaza a la de banco."""
    def una(m):
        tag, clave = m.group(0), m.group(1)
        f = fotos.fuente(clave, ' data-escena' in tag)
        if not f:
            return tag
        tag = re.sub(r' (?:src|srcset|data-ref)="[^"]*"', '', tag)
        # mismo orden que fotos.img: class, luego src, srcset y data-ref (así la pasada siguiente no cambia nada)
        return re.sub(r'^<img class="([^"]*)"', lambda c: '<img class="%s" %s' % (c.group(1), fotos.atributos(*f)), tag, count=1)
    return FOTO_PUESTA.sub(una, html)


# Páginas hechas a mano que no reciben la cabecera ni los estilos del sitio: se les pone el logo y la capa de alta fidelidad
SUELTAS = ('pago.html', 'quiz-orientacion.html')
LOGO = ('<a class="marca" href="inicio.html" translate="no"><img src="marca/logotipo-tinta.svg" width="156" height="34" '
        'alt="Historias que Habitan, ir al inicio"></a>')


def _entre(html, ini, fin, nuevo, antes_de):
    if ini in html:
        i = html.index(ini)
        j = html.index(fin, i) + len(fin)
        return html[:i] + nuevo + html[j:]
    k = html.rindex(antes_de)
    return html[:k] + nuevo + html[k:]


def suelta(html):
    import sitio
    html = html.replace('<a class="marca" href="inicio.html" translate="no">Historias que Habitan</a>', LOGO)
    html = _entre(html, '<style>/* alta:ini */', '/* alta:fin */</style>\n', '<style>/* alta:ini */' + sitio.ALTA_CSS + '/* alta:fin */</style>\n', '</head>')
    html = _entre(html, '<script>/* alta-js:ini */', '/* alta-js:fin */</script>\n', '<script>/* alta-js:ini */' + sitio.ALTA_JS + '/* alta-js:fin */</script>\n', '</body>')
    if 'hqhCarrito' in html:   # el pago usa el carrito común: va en la cabeza, antes de su propio guion
        html = _entre(html, sitio.CARRITO_INI, sitio.CARRITO_FIN, sitio.carrito_script(), '</head>')
    return html


def rangos(html, ini='<ul class="arcos arcos-cat', fin='</ul>'):   # sin cerrar la comilla: la lista lleva más clases (pista)
    """Tramos de la página donde van piezas recortadas (los arcos de «Elija por tipo de pieza»)."""
    fuera, i = [], html.find(ini)
    while i != -1:
        j = html.find(fin, i)
        fuera.append((i, j))
        i = html.find(ini, j)
    return fuera


def pasar(html, archivo):
    if archivo in SUELTAS:
        html = suelta(html)
    recortes, repisas = [], []

    def cambio(m):
        href = href_de(html, m.start())
        if any(a <= m.start() < b for a, b in recortes):
            # Piezas sin fondo: el recorte del negocio si existe; si no, se queda el dibujo
            return fotos.img_recorte(fotos.DESTINO_ESCENA.get((href or '').rsplit('/', 1)[-1])) or m.group(0)
        d = destino(href)
        if not d:
            return m.group(0)
        if not d[1] and html[max(0, m.start() - 30):m.start()].endswith('<span class="sin-fondo">'):
            return fotos.img_recorte(d[0]) or m.group(0)   # ya pasó: solo cambia si llegó el recorte
        if not d[1] and any(a <= m.start() < b for a, b in repisas):
            # Estanterías: la foto (para la cuadrícula) y la pieza sin fondo (para las repisas)
            return fotos.img(d[0], '') + '<span class="sin-fondo">%s</span>' % (fotos.img_recorte(d[0]) or m.group(0))
        return fotos.img(d[0], '', escena=d[1]) or m.group(0)
    if archivo.startswith('pieza-') or archivo == 'ficha-producto.html':
        html = galeria_ficha(html, archivo)
    if archivo == 'ficha-lampara.html' or archivo.startswith('lampara-'):
        html = lamparas(html, archivo)
    if 'blog-foto' in html:
        html = blog_foto(html)
    if archivo == 'inicio.html':
        html = inicio(html)
    recortes[:] = rangos(html)
    repisas[:] = rangos(html, '<ul class="rejilla', '</ul>')
    html = SVG_ARTE.sub(cambio, html)
    html = refrescar(html)
    html = miniaturas(html)   # después de poner y refrescar las fotos, para que cada miniatura sea su foto
    # Las notas de foto por producir quedan para la vista con notas
    html = html.replace('<span class="pendiente">[FOTO', '<span class="pendiente pend-foto">[FOTO')
    html = html.replace('<p class="arcos-nota">', '<p class="arcos-nota nota-foto">')
    return html


def correr(dest):
    fotos.RAIZ = dest
    cambiadas = 0
    for ruta in sorted(glob.glob(os.path.join(dest, '*.html'))):
        archivo = os.path.basename(ruta)
        if archivo.startswith('_'):
            continue
        html = io.open(ruta, encoding='utf-8').read()   # primero se lee: abrir para escribir vacía el archivo
        nuevo = poner_letras(pasar(html, archivo))
        if nuevo != html:
            io.open(ruta, 'w', encoding='utf-8', newline='\n').write(nuevo)
            cambiadas += 1
    print('alta fidelidad: fotos en %d páginas' % cambiadas)


if __name__ == '__main__':
    correr(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'prototipos'))
