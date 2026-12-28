# Fichas de producto de todas las piezas, a partir de prototipos/ficha-producto.html y prototipos/ficha-lampara.html.
# Se ejecuta al final de construir_paginas.py: usa REG (registro de tarjetas), LAMPARAS, arte, dest, io, os.
import re

P = '<span class="pendiente">%s</span>'
SIN_COLOR, SIN_TAMANO = 'Color de la foto', 'Estándar'  # cuando la pieza no tiene variantes
COLORES = {'#F4F2EE': 'Blanco', '#F1EEE8': 'Blanco', '#E8E2D8': 'Blanco', '#D9C7AE': 'Arena', '#DDE6E8': 'Transparente', '#B8752A': 'Ámbar',
           '#C9934E': 'Ámbar', '#6E7F68': 'Verde', '#8A9A82': 'Verde', '#C9D6E3': 'Azul', '#E7C3BB': 'Rosa', '#5B4632': 'Café', '#7A5C48': 'Café'}
CATEGORIAS_ARCH = {'Porcelanas y figuras': 'porcelanas.html', 'Jarrones y recipientes': 'categoria.html', 'Flores artificiales': 'flores-artificiales.html',
                   'Mesa': 'mesa.html', 'Centros de mesa': 'centros-de-mesa.html', 'Esculturas pequeñas': 'esculturas.html', 'Decoraciones del hogar': 'decoracion.html',
                   'Candelabros y portavelas': 'candelabros.html', 'Navidad y pesebres': 'navidad.html', 'Bolsos y sombrillas': 'bolsos-y-sombrillas.html'}



def de_material(nombre, material):
    """«, de cerámica» tras el nombre, salvo que el nombre ya diga el material (sin «Recipiente de cerámica, de cerámica»)."""
    if not material:
        return ''
    m = material.lower()
    return '' if m in nombre.lower() else ', de ' + m

def r1(texto, a, b):
    assert texto.count(a) == 1, (a[:70], texto.count(a))
    return texto.replace(a, b)


def pesos(n):
    return '$' + format(n, ',').replace(',', '.')


def cat_por_nombre(nombre):
    n = nombre.lower()
    for claves, cat in (('copa jarra', ('Cristalería', 'mesa-cristaleria.html', 'Mesa')), ('plato vajilla', ('Vajillas', 'mesa-vajillas.html', 'Mesa')),
                        ('azucarera servir', ('Accesorios de mesa', 'mesa-accesorios.html', 'Mesa')), ('ramo arreglo', ('Flores artificiales', 'flores-artificiales.html', None)),
                        ('centro bandeja', ('Centros de mesa', 'centros-de-mesa.html', None)), ('escultura esfera', ('Esculturas pequeñas', 'esculturas.html', None)),
                        ('ave figura', ('Porcelanas y figuras', 'porcelanas.html', None))):
        if any(c in n for c in claves.split()):
            return cat
    return ('Jarrones y recipientes', 'categoria.html', None)


def migas_html(cat):
    nombre, archivo, madre = cat
    medio = '<li><a href="%s">%s</a></li>' % (CATEGORIAS_ARCH[madre], madre) if madre else ''
    return '<li><a href="inicio.html">Inicio</a></li>%s<li><a href="%s">%s</a></li>' % (medio, archivo, nombre)


# Tono de la muestra de cada color (el de los dibujos de la pieza)
MUESTRAS = {'Blanco': '#F4F2EE', 'Arena': '#D9C7AE', 'Transparente': '#DDE6E8', 'Ámbar': '#B8752A', 'Verde': '#6E7F68',
            'Azul': '#C9D6E3', 'Rosa': '#E7C3BB', 'Café': '#5B4632', 'Champaña': '#F4D9A0'}


def variantes(color, tamano, precio, antes):
    oferta = ' data-oferta="%d"' % precio if antes else ''
    base = antes or precio
    oc = ' hidden' if color == SIN_COLOR else ''
    ot = ' hidden' if tamano == SIN_TAMANO else ''
    muestra = ('<i class="muestra" style="--muestra:%s" aria-hidden="true"></i>' % MUESTRAS[color]) if color in MUESTRAS else ''
    return ('''<fieldset%(oc)s>
          <legend>Color: <span id="color-elegido">%(c)s</span></legend>
          <div class="variantes">
            <label class="variante color" title="%(c)s"><input type="radio" name="color" value="%(c)s" checked><span>%(mu)s<b>%(c)s</b></span></label>
          </div>
        </fieldset>
        <fieldset%(ot)s>
          <legend>Tamaño: <span id="tamano-elegido">%(t)s</span></legend>
          <div class="variantes">
            <label class="variante"><input type="radio" name="tamano" value="%(t)s" data-precio="%(b)d"%(o)s checked><span><b>%(t)s<small>%(m)s</small></b></span></label>
          </div>
        </fieldset>''' % dict(c=color, t=tamano, b=base, o=oferta, oc=oc, ot=ot, m='[medidas por confirmar]', mu=muestra))


# ---------------------------------------------------------------- Contenido por tipo de pieza (AIDCA)
# Íconos finos de las tres razones
ICONOS = {
    'rama': '<path d="M12 21V9M12 13c-3 0-5-2-5-5 3 0 5 2 5 5ZM12 10c0-3 2-5 5-5 0 3-2 5-5 5Z"/>',
    'repisa': '<path d="M3 15h18M5 15v5M19 15v5M7 15V9h4v6M13 15v-4h3v4"/>',
    'casa': '<path d="M4 11 12 4l8 7M6 9.5V20h12V9.5"/>',
    'regalo': '<path d="M4 9h16v11H4zM4 9l2-4h12l2 4M12 5v15"/>',
    'sol': '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>',
    'gota': '<path d="M12 3.5c3 4 5 6.8 5 9.5a5 5 0 0 1-10 0c0-2.7 2-5.5 5-9.5Z"/>',
    'mesa': '<path d="M3 8h18M6 8v12M18 8v12M6 13h12"/>',
    'luz': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.9.7 1.5 1.6 1.5 2.6V17h4v-.5c0-1 .6-1.9 1.5-2.6A6 6 0 0 0 12 3Z"/>',
}
GRUPO = {'categoria.html': 'jarrones', 'flores-artificiales.html': 'flores', 'mesa.html': 'mesa', 'mesa-vajillas.html': 'mesa',
         'mesa-cristaleria.html': 'mesa', 'mesa-accesorios.html': 'mesa', 'centros-de-mesa.html': 'centros', 'esculturas.html': 'esculturas',
         'porcelanas.html': 'porcelanas', 'decoracion.html': 'decoracion', 'lamparas.html': 'lamparas'}
# Tres razones para comprar: decoración, uso y regalo. Sin datos que no estén confirmados
RAZONES = {
    'jarrones': [('rama', 'Luce sola, con ramas o con flores'), ('repisa', 'Llena una repisa, un aparador o la entrada'), ('casa', 'Va con un estilo nórdico, rústico o clásico')],
    'flores': [('sol', 'No se marchitan: se ven igual todo el año'), ('gota', 'Sin agua ni cuidados, solo quitarles el polvo'), ('mesa', 'Alegran el comedor, la sala o la entrada')],
    'mesa': [('mesa', 'Viste la mesa para recibir visitas'), ('casa', 'Combina con la vajilla que ya tienes'), ('regalo', 'Un regalo que se usa todos los días')],
    'centros': [('mesa', 'Le da vida a la mesa del comedor o de centro'), ('rama', 'Acompaña sus flores, velas y vajilla'), ('regalo', 'Un regalo para una casa que recibe')],
    'esculturas': [('repisa', 'Le da carácter a una repisa o una biblioteca'), ('casa', 'Acompaña libros, velas y jarrones'), ('regalo', 'Para regalar o para quedarse con ella')],
    'porcelanas': [('repisa', 'Luce en una vitrina, una repisa o una mesa auxiliar'), ('casa', 'Acompaña libros, velas y jarrones'), ('regalo', 'Un regalo para quien colecciona')],
    'decoracion': [('casa', 'Cambia el aire de un rincón sin hacer obra'), ('repisa', 'Va con un estilo nórdico, rústico o clásico'), ('regalo', 'Un detalle fácil de regalar')],
    'lamparas': [('luz', 'Luz para leer o para conversar'), ('casa', 'La base también decora cuando está apagada'), ('repisa', 'Para la mesa de noche, la sala o el estudio')],
}
# La historia de la pieza: una propuesta de ejemplo por tipo (se reemplaza por la de cada pieza)
PROPUESTA = {
    'jarrones': 'Puede ser el jarrón de la mesa de entrada, el primero que ven quienes llegan.',
    'flores': 'Puede ser el ramo que espera en la mesa cuando llega la familia.',
    'mesa': 'Puede ser la pieza que sale de la vitrina cuando hay visita.',
    'centros': 'Puede ser el centro de la mesa en la cena de fin de año.',
    'esculturas': 'Puede ser la pieza por la que alguien pregunta de dónde salió.',
    'porcelanas': 'Puede ser el primer objeto de una colección que apenas empieza.',
    'decoracion': 'Puede ser el detalle que hace que un rincón se sienta tuyo.',
    'lamparas': 'Puede ser la luz que se enciende cuando llega visita.',
}
# Para qué sirve, por tipo (la descripción de ejemplo del acordeón)
USO = {
    'jarrones': 'para poner sola, con ramas o con flores, en una repisa, un aparador o la mesa de entrada',
    'flores': 'para la mesa del comedor, la sala o la entrada; no necesita agua',
    'mesa': 'para vestir la mesa cuando hay visita o para el día a día',
    'centros': 'para el centro de la mesa del comedor o de la sala',
    'esculturas': 'para una repisa, una biblioteca o una mesa auxiliar',
    'porcelanas': 'para una vitrina, una repisa o una mesa auxiliar',
    'decoracion': 'para darle otro aire a un rincón de la casa',
    'lamparas': 'para la mesa de noche, la sala o el estudio',
}
# La entrada del blog que acompaña a cada tipo de pieza
BLOG = {'mesa': ('historia.html', 'Cómo poner la mesa para recibir'), 'flores': ('historia.html', 'Cómo poner la mesa para recibir'),
        'centros': ('historia.html', 'Cómo poner la mesa para recibir')}
BLOG_BASE = ('historia-primer-jarron.html', 'El primer jarrón de una casa')


def grupo_de(info):
    return GRUPO.get(info['cat'][1], 'decoracion')


def blog_de(info):
    a = info['archivo']
    if 'anfora' in a:
        return ('historia-anfora.html', 'La forma del ánfora en el jarrón de hoy')
    if 'pesebre' in a or 'nacimiento' in a:
        return ('historia-pesebre.html', 'El pesebre en casa')
    return BLOG.get(grupo_de(info), BLOG_BASE)


def calificacion_ejemplo(nombre):
    """Promedio y total de reseñas de EJEMPLO, fijos por pieza para que no cambien en cada construcción."""
    h = sum(ord(c) for c in nombre)
    return (4.6, 4.7, 4.8, 4.9, 5.0)[h % 5], 6 + h % 37


def datos_estructurados(info, material):
    import json
    nombre, precio = info['nombre'].strip('[]'), info['precio']
    disp = 'OutOfStock' if info.get('agotado') else 'LimitedAvailability' if info.get('pocas') else 'InStock'
    nombre_cat, arch_cat, madre = info['cat']
    migas = [{'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': 'inicio.html'}]
    if madre:
        migas.append({'@type': 'ListItem', 'position': 2, 'name': madre, 'item': CATEGORIAS_ARCH[madre]})
    migas.append({'@type': 'ListItem', 'position': len(migas) + 1, 'name': nombre_cat, 'item': arch_cat})
    migas.append({'@type': 'ListItem', 'position': len(migas) + 1, 'name': nombre})
    producto = {'@type': 'Product', 'name': nombre, 'brand': {'@type': 'Brand', 'name': 'Historias que Habitan'}, 'category': nombre_cat,
                'offers': {'@type': 'Offer', 'priceCurrency': 'COP', 'price': str(precio), 'availability': 'https://schema.org/' + disp,
                           'itemCondition': 'https://schema.org/NewCondition'}}
    if material:
        producto['material'] = material
    if info['color'] != SIN_COLOR:
        producto['color'] = info['color']
    return json.dumps({'@context': 'https://schema.org', '@graph': [producto, {'@type': 'BreadcrumbList', 'itemListElement': migas}]}, ensure_ascii=False, separators=(',', ':'))


def contenido_aidca(t, info):
    """Razones, calificación, historia, blog, calidad, descripción para buscadores y datos estructurados de la pieza."""
    g = grupo_de(info)
    nombre = info['nombre'].strip('[]')   # los nombres de ejemplo van entre corchetes; en textos corridos, sin ellos
    material = '' if info['material'].startswith('[') else info['material']
    lis = ''.join('          <li><svg class="icono" viewBox="0 0 24 24" aria-hidden="true">%s</svg><span>%s</span></li>\n' % (ICONOS[i], txt) for i, txt in RAZONES[g])
    t = re.sub(r'(<ul class="razones" id="razones">\n).*?(        </ul>)', lambda m: m.group(1) + lis + m.group(2), t, count=1, flags=re.S)
    v, n = calificacion_ejemplo(nombre)
    vt = ('%.1f' % v).replace('.', ',')
    t = re.sub(r'aria-label="[^"]*de 5 estrellas, \d+ reseñas\. Ver las reseñas"', 'aria-label="%s de 5 estrellas, %d reseñas. Ver las reseñas"' % (vt, n), t, count=1)
    t = re.sub(r'style="--valor:[\d.]+"', 'style="--valor:%.1f"' % v, t, count=1)
    t = re.sub(r'<b id="cal-promedio">[^<]*</b><span id="cal-total">[^<]*</span>', '<b id="cal-promedio">%s</b><span id="cal-total">(%d reseñas)</span>' % (vt, n), t, count=1)
    t = re.sub(r'style="--valor:[\d.]+" role="img" aria-label="[^"]*"', 'style="--valor:%.1f" role="img" aria-label="%s de 5 estrellas"' % (v, vt), t, count=1)
    t = re.sub(r'<span id="res-resumen">[^<]*</span>', '<span id="res-resumen">%s de 5 · %d reseñas</span>' % (vt, n), t, count=1)
    href, titulo = blog_de(info)
    t = re.sub(r'<a class="blog-tarjeta" href="[^"]*">', '<a class="blog-tarjeta" href="%s">' % href, t, count=1)
    t = re.sub(r'data-escena-de="[^"]*"', 'data-escena-de="%s"' % href, t, count=1)
    t = re.sub(r'<span class="blog-titulo">[^<]*</span>', '<span class="blog-titulo">%s</span>' % titulo, t, count=1)
    t = re.sub(r'<p id="calidad-material">[^<]*</p>', '<p id="calidad-material">%s</p>' % ((material + '.') if material else P % '[POR CONFIRMAR: material]'), t, count=1)
    t = re.sub(r'<p class="respuesta">.*?</p>', lambda m: '<p class="respuesta">%s%s, %s. %s</p>' % (nombre, de_material(nombre, material), USO[g], P % '[TEXTO DE EJEMPLO]'), t, count=1, flags=re.S)
    desc = '%s%s. %s. Envíos a todo Colombia.' % (nombre, de_material(nombre, material), pesos(info['precio']))
    t = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc.replace('"', '&quot;'), t, count=1)
    t = re.sub(r'<script type="application/ld\+json" id="datos-producto">.*?</script>',
               lambda m: '<script type="application/ld+json" id="datos-producto">%s</script>' % datos_estructurados(info, material), t, count=1, flags=re.S)
    return t


VIEJAS_VARIANTES = None


def precio_mini(h):
    """Precio de una pieza en listas cortas (combinan, parecidas), con los mismos estados que en la tienda."""
    if h.get('agotado'):
        return '%s · <span class="chip-estado chip-agotada">Agotada</span>' % pesos(h['precio'])
    txt = '<b>%s</b>' % pesos(h['precio'])   # el precio actual manda; el anterior va pequeño y tachado
    if h.get('antes'):
        txt += ' <s>%s</s> <span class="chip-estado chip-oferta">−%d %%</span>' % (pesos(h['antes']), round((1 - h['precio'] / h['antes']) * 100))
    if h.get('pocas'):
        txt += ' <span class="chip-estado chip-pocas">%s</span>' % texto_pocas(h['unidades'])
    return txt


def relacionadas(t, hermanos):
    """«Combinan con esta pieza» en el carrito y «Piezas que combinan» al final de la ficha, con piezas reales."""
    if hermanos:   # «Combinan con esta pieza» en el carrito: las dos primeras complementarias
        recs = ''.join('        <li><div class="mini"></div><div><strong>%s</strong><span>%s</span></div><button class="boton secundario chico" type="button" data-rec="%s" data-precio="%d">Agregar</button></li>\n'
                       % (h['nombre'], pesos(h['precio']), h['nombre'].strip('[]'), h['precio']) for h in hermanos[:2])
        t = re.sub(r'(<div id="recomendadas">.*?<ul class="lineas">\n).*?(      </ul>)', lambda m: m.group(1) + recs + m.group(2), t, count=1, flags=re.S)
    # Piezas que combinan: otras de la misma categoría
    if hermanos:
        MAS = '<svg class="icono" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 12h12M12 6v12"/></svg>'
        boton = lambda h: '' if h.get('agotado') else ('<button class="boton secundario agregar-combina" type="button" data-agregar-pieza="%s" data-precio="%d">%sAgregar al carrito</button>'
                                                       % (h['nombre'].strip('[]'), h['precio'], MAS))
        lis = ''.join('      <li><a href="%s"><div class="foto">%s</div><h3>%s</h3><p>%s</p></a>%s</li>\n'
                      % (h['archivo'], arte(*h['dibujo']) if h.get('dibujo') else '[FOTO DEL PRODUCTO]', h['nombre'], precio_mini(h), boton(h)) for h in hermanos)
        t = re.sub(r'(<ul class="combinan[^"]*"[^>]*>\n).*?(    </ul>)', lambda m: m.group(1) + lis + m.group(2), t, count=1, flags=re.S)
    return t


def personalizar(t, info, hermanos):
    """Cambia en la plantilla todo lo que depende de la pieza."""
    global VIEJAS_VARIANTES
    nombre, precio, antes = info['nombre'], info['precio'], info.get('antes')
    i = t.index('<form id="form-compra" novalidate>\n        <fieldset>') + len('<form id="form-compra" novalidate>\n        ')
    j = t.index('</fieldset>', t.index('<fieldset>', t.index('</fieldset>', i))) + len('</fieldset>')
    t = t[:i] + variantes(info['color'], info['tamano'], precio, antes) + t[j:]
    t = re.sub(r'<title>\[EJEMPLO\] [^<]*</title>', '<title>[EJEMPLO] %s · Historias que Habitan</title>' % nombre, t)
    t = re.sub(r'<h1>[^<]*</h1>', '<h1>%s</h1>' % nombre, t, count=1)
    t = re.sub(r'<p class="respuesta">.*?</p>', '<p class="respuesta">%s</p>' % (P % '[RESPUESTA BREVE PENDIENTE: qué es, para qué espacio y por qué elegirla]'), t, count=1, flags=re.S)
    base = pesos(antes or precio)
    # Bajada bajo el título: material y color, como en la ficha técnica
    mat = P % info['material'] if info['material'].startswith('[') else info['material']   # sin material real, no se inventa
    bajada = mat + (' · <span id="bajada-color">%s</span>' % info['color'] if info['color'] != SIN_COLOR else '')
    t = re.sub(r'<p class="bajada">.*?</p>', '<p class="bajada">%s</p>' % bajada, t, count=1)
    t = re.sub(r'<strong id="precio">[^<]*</strong>', '<strong id="precio">%s</strong>' % pesos(precio), t)
    t = re.sub(r'<s id="precio-antes">[^<]*</s>', '<s id="precio-antes">%s</s>' % base, t)
    t = re.sub(r'<strong id="precio-barra">[^<]*</strong>', '<strong id="precio-barra">%s</strong>' % pesos(precio), t)
    t = re.sub(r'<s id="antes-barra" hidden>[^<]*</s>', '<s id="antes-barra" hidden>%s</s>' % base, t)
    if antes:
        pct = round((1 - precio / antes) * 100)
        t = t.replace('Precio especial, 20 % menos', 'Precio especial, %d %% menos' % pct).replace('<span aria-hidden="true">−20 %</span>', '<span aria-hidden="true">−%d %%</span>' % pct)
        t = t.replace('const DESCUENTO = 20;', 'const DESCUENTO = %d;' % pct)
    if not info.get('sello'):
        t = re.sub(r'\n      <details class="destacada">.*?</details>\n', '\n', t, count=1, flags=re.S)
    t = re.sub(r'(<ol><li><a href="inicio.html">Inicio</a></li>)<li><a href="[^"]*">[^<]*</a></li>(</ol>)', lambda m: '<ol>' + migas_html(info['cat']) + '</ol>', t, count=1)
    # Estado del catálogo único: la ficha lo lee al cargar
    attrs = (' data-oferta' if antes and not info.get('agotado') else '') + (' data-agotada' if info.get('agotado') else '') \
        + (' data-unidades="%d"' % info['unidades'] if info.get('pocas') else '')
    if attrs:
        t = t.replace('<body>', '<body%s>' % attrs, 1)
    # Agotada: piezas parecidas que sí están disponibles (misma categoría y precio cercano)
    if info.get('agotado'):
        libres = [h for h in REG.values() if h is not info and not h.get('agotado') and h.get('cat')]
        cand = sorted([h for h in libres if h['cat'][1] == info['cat'][1]], key=lambda h: abs(h['precio'] - precio))
        cand += sorted([h for h in libres if h not in cand], key=lambda h: abs(h['precio'] - precio))[:max(0, 3 - len(cand))]
        lis = ''.join('          <li><a href="%s"><span class="mini">%s</span><span><span class="n">%s</span><span class="p">%s</span></span></a></li>\n'
                      % (h['archivo'], arte(*h['dibujo']) if h.get('dibujo') else '', h['nombre'], precio_mini(h)) for h in cand[:3])
        t = t.replace('<ul class="parecidas-lista">\n        </ul>', '<ul class="parecidas-lista">\n' + lis + '        </ul>', 1)
    # Ficha técnica, relato y preguntas
    t = re.sub(r'<dt>Medidas</dt><dd>.*?</dd>', '<dt>Medidas</dt><dd>%s</dd>' % (P % '[POR CONFIRMAR]'), t, count=1)
    t = re.sub(r'<dt>Peso</dt><dd>.*?</dd>', '<dt>Peso</dt><dd>%s</dd>' % (P % '[POR CONFIRMAR]'), t, count=1)
    t = re.sub(r'<dt>Material</dt><dd>.*?</dd>', '<dt>Material</dt><dd>%s</dd>' % info['material'], t, count=1)
    t = re.sub(r'<dt>Acabado</dt><dd>.*?</dd>', '<dt>Acabado</dt><dd>%s</dd>' % (P % '[POR CONFIRMAR]'), t, count=1)
    t = re.sub(r'<dt>Cuidados</dt><dd>.*?</dd>', '<dt>Cuidados</dt><dd>%s</dd>' % (P % '[POR CONFIRMAR con el proveedor]'), t, count=1)
    t = re.sub(r'<dt>En la caja</dt><dd>.*?</dd>', '<dt>En la caja</dt><dd>%s</dd>' % (P % '[POR CONFIRMAR]'), t, count=1)
    t = re.sub(r'<dt>Origen</dt><dd>.*?</dd>', '<dt>Origen</dt><dd>%s</dd>' % info['origen'], t, count=1)
    t = re.sub(r'(<h3>Diseño <span>· nuestra lectura de la forma</span></h3>\s*)<p>.*?</p>', r'\1<p>%s</p>' % (P % '[LECTURA DE DISEÑO PENDIENTE]'), t, count=1, flags=re.S)
    t = re.sub(r'(<div class="nivel historia">\s*<h3>Historia <span>· una propuesta, no un hecho</span></h3>\s*)<p>.*?</p>',
               lambda m: m.group(1) + '<p>%s %s</p>' % (PROPUESTA[grupo_de(info)], (P % '[TEXTO DE EJEMPLO]').replace('class="pendiente"', 'class="pendiente" style="font-style:normal"')), t, count=1, flags=re.S)
    t = t.replace('<span class="relato">Tipo de relato: por comenzar</span>', '<span class="relato">Tipo de relato: %s</span>' % P % '[POR CONFIRMAR]')
    t = re.sub(r'<details class="faq"><summary>¿Se puede usar con agua y flores naturales\?</summary>.*?</details>',
               '<details class="faq"><summary>¿Cómo se limpia?</summary><p>%s</p></details>' % (P % '[POR CONFIRMAR con el proveedor]'), t, flags=re.S)
    t = re.sub(r'<details class="faq"><summary>¿Incluye las flores de la foto\?</summary>.*?</details>',
               '<details class="faq"><summary>¿De dónde viene esta pieza?</summary><p>Está en la ficha técnica, junto al material y las medidas.</p></details>', t, flags=re.S)
    t = t.replace('<section class="bloque" id="tres-d" aria-labelledby="t-3d">', '<section class="bloque" id="tres-d" aria-labelledby="t-3d" hidden>')
    t = re.sub(r'<a class="enlace-boton" href="coleccion-primer-hogar.html">Ver la colección Primer hogar</a>',
               '<a class="enlace-boton" href="%s">Ver más en %s</a>' % (info['cat'][1], info['cat'][0]), t, count=1)
    t = contenido_aidca(t, info)   # razones, calificación, historia, blog, calidad, descripción y SEO de la pieza
    return relacionadas(t, hermanos)
    return t


def con_arte(t, dibujo):
    i = t.index('<li class="con-arte">') + len('<li class="con-arte">')
    j = t.index('</svg>', i) + len('</svg>')
    return t[:i] + arte(*dibujo) + t[j:]


# ---------------------------------------------------------------- piezas
plantilla = io.open(PLANTILLA_FICHA, encoding='utf-8').read()   # herramientas/plantillas: nunca la versión con fotos
plantilla = plantilla.replace('.combinan .foto{aspect-ratio:4/5;background:var(--perla);display:grid;place-content:center;',
                              '.combinan .foto{aspect-ratio:4/5;background:var(--suave);display:flex;align-items:flex-end;justify-content:center;padding:var(--s2);')
for info in REG.values():
    info['color'] = info.get('color') or COLORES.get((info.get('dibujo') or ('', ''))[1], SIN_COLOR)
    info['tamano'] = info.get('tamano') or SIN_TAMANO
    info.setdefault('cat', cat_por_nombre(info['nombre']))
hechas = 0
# Piezas que combinan: de otro tipo que acompañe a esta (un ramo pide un jarrón, no otro ramo); nunca la misma pieza
COMPLEMENTO = {'flores': ['jarrones', 'centros', 'mesa'], 'jarrones': ['flores', 'decoracion', 'esculturas'],
               'mesa': ['centros', 'flores', 'jarrones'], 'centros': ['mesa', 'flores', 'jarrones'],
               'esculturas': ['jarrones', 'porcelanas', 'decoracion'], 'porcelanas': ['esculturas', 'jarrones', 'decoracion'],
               'decoracion': ['jarrones', 'flores', 'lamparas'], 'lamparas': ['decoracion', 'esculturas', 'jarrones']}


def complementos(info, n=3):
    propio = grupo_de(info)
    objeto = lambda h: h['nombre'].strip('[]').split()[0].lower()   # jarrón, ramo, plato…: nunca el mismo objeto otra vez
    libres = [h for h in REG.values() if h is not info and h.get('cat') and h['nombre'] != info['nombre']
              and not h.get('agotado') and grupo_de(h) != propio and objeto(h) != objeto(info)]
    cerca = lambda h: abs(h['precio'] - info['precio'])
    elegidos = []
    nuevo = lambda h: h not in elegidos and objeto(h) not in {objeto(e) for e in elegidos}   # tres objetos distintos entre sí
    for g in COMPLEMENTO.get(propio, []):
        cand = sorted([h for h in libres if grupo_de(h) == g and nuevo(h)], key=cerca)
        if cand:
            elegidos.append(cand[0])
    for h in sorted(libres, key=cerca):
        if len(elegidos) >= n:
            break
        if nuevo(h):
            elegidos.append(h)
    return elegidos[:n]


for archivo, info in REG.items():
    hermanos = complementos(info)
    t = personalizar(plantilla, info, hermanos)
    if info.get('dibujo'):
        t = con_arte(t, info['dibujo'])
    io.open(os.path.join(dest, archivo), 'w', encoding='utf-8', newline='\n').write(t)
    hechas += 1
print('fichas de piezas:', hechas)

# ficha-producto.html es la ficha del jarrón de cerámica blanca con asas (la escribe construir_paginas.py desde la plantilla):
# sus piezas que combinan y las del carrito salen del mismo registro, no de los marcadores de la plantilla
_fp = os.path.join(dest, 'ficha-producto.html')
_jarron = dict(nombre='Jarrón de cerámica blanca con asas', precio=189900, archivo='ficha-producto.html',
               cat=cat_por_nombre('Jarrón de cerámica blanca con asas'))
_t = relacionadas(io.open(_fp, encoding='utf-8').read(), complementos(_jarron))   # se lee antes de abrir para escribir
io.open(_fp, 'w', encoding='utf-8', newline='\n').write(_t)

# ---------------------------------------------------------------- lámparas
exec(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'construir_ficha_lampara.py'), encoding='utf-8').read())
plantilla_luz = io.open(os.path.join(dest, 'ficha-lampara.html'), encoding='utf-8').read()
LUZ = []
for k, (nombre, precio, tonos, lx, ly, dibujo) in enumerate(LAMPARAS):
    LUZ.append(dict(nombre=nombre, precio=int(precio.replace('$', '').replace('.', '')), tonos=tonos, lx=lx, ly=ly, dibujo_svg=dibujo,
                    archivo='ficha-lampara.html' if k == 0 else 'lampara-%d.html' % (k + 1), material='[Material]', origen=P % '[POR CONFIRMAR]',
                    color=SIN_COLOR, tamano=SIN_TAMANO, cat=('Lámparas', 'lamparas.html', 'Decoraciones del hogar')))
for info in LUZ:
    t = personalizar(plantilla_luz, info, complementos(info))
    t = re.sub(r'<li class="luz-foto" data-tonos="[^"]*"><div class="escena" style="[^"]*"><span class="halo"></span><svg viewBox="0 0 200 250" aria-hidden="true" focusable="false">.*?</svg>',
               lambda m: '<li class="luz-foto" data-tonos="%s"><div class="escena" style="--lx:%d%%;--ly:%d%%"><span class="halo"></span><svg viewBox="0 0 200 250" aria-hidden="true" focusable="false">%s</svg>'
               % (' '.join(info['tonos']), info['lx'], info['ly'], info['dibujo_svg']), t, count=1, flags=re.S)
    # El selector muestra solo los tonos de esta lámpara; el primero queda elegido
    tonos = info['tonos']
    t = r1(t, 'name="tono-luz" value="calida" checked>', 'name="tono-luz" value="calida">')
    t = r1(t, 'name="tono-luz" value="%s">' % tonos[0], 'name="tono-luz" value="%s" checked>' % tonos[0])
    for v in ('calida', 'neutra', 'fria'):
        if v not in tonos:
            t = r1(t, '<label><input type="radio" name="tono-luz" value="%s"' % v, '<label hidden><input type="radio" name="tono-luz" value="%s"' % v)
    t = r1(t, '<ul class="fotos pista luces" data-luz="off" data-tono="calida"', '<ul class="fotos pista luces" data-luz="off" data-tono="%s"' % tonos[0])
    nombres = [NOMBRE_TONO[v] for v in tonos]
    texto_luz = 'Tres tonos: cálida, neutra y fría.' if len(tonos) == 3 else 'Dos tonos: %s y %s.' % tuple(nombres) if len(tonos) == 2 else 'Solo luz %s.' % nombres[0]
    t = re.sub(r'<dt>Luz</dt><dd>.*?</dd>', '<dt>Luz</dt><dd>%s %s</dd>' % (texto_luz, P % '[POR CONFIRMAR: bombillo, potencia y voltaje]'), t, count=1)
    if len(tonos) == 1:
        t = re.sub(r'<details class="faq"><summary>¿Cómo se cambia el tono de la luz\?</summary>.*?</details>',
                   '<details class="faq"><summary>¿Se puede cambiar el tono de la luz?</summary><p>No. Esta lámpara tiene solo luz %s.</p></details>' % nombres[0], t, flags=re.S)
    t = re.sub(r'<small>\[ILUSTRACIÓN DE EJEMPLO\][^<]*</small>', '<small>[ILUSTRACIÓN DE EJEMPLO] Aquí van las fotos reales: apagada y encendida%s</small>' % (' en cada tono' if len(info['tonos']) > 1 else ''), t, count=1)
    io.open(os.path.join(dest, info['archivo']), 'w', encoding='utf-8', newline='\n').write(t)
# La lista de lámparas enlaza cada tarjeta con su ficha
h = io.open(os.path.join(dest, 'lamparas.html'), encoding='utf-8').read()
for info in LUZ[1:]:
    h = h.replace('<a href="/decoracion/lamparas/ejemplo" data-proto>', '<a href="%s">' % info['archivo'], 1)
io.open(os.path.join(dest, 'lamparas.html'), 'w', encoding='utf-8', newline='\n').write(h)
print('fichas de lámparas:', len(LUZ))
