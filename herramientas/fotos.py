"""Fotos del prototipo de alta fidelidad, en un solo lugar para todas las páginas.

Para cada pieza o escena manda, en este orden:
1. La foto del negocio, si existe en prototipos/fotos/piezas/<clave>.(webp|jpg|jpeg|png) o en
   prototipos/fotos/escenas/<clave>.(webp|jpg|jpeg|png). Basta con guardar el archivo con ese nombre y volver a construir.
2. Una foto libre de banco (Pexels, licencia libre, sin atribución obligatoria) marcada data-ref="banco".
   [EJEMPLO] No son las piezas de la tienda: solo muestran el tipo de foto y de luz que busca la marca.
3. El dibujo de marcador (arte.py), si no hay ninguna.

En Shopify cada foto de pieza es la media del producto y cada escena, la imagen de su sección o bloque del tema.
Los prompts para generar las fotos de muestra con IA están en docs/prompts-fotos.md, con los mismos nombres de archivo.
"""
import os

PEXELS = 'https://images.pexels.com/photos/{id}/pexels-photo-{id}.jpeg?auto=compress&cs=tinysrgb&w={w}'
ANCHOS = (400, 800, 1200)

# Piezas: clave del catálogo (catalogo.clave) -> id de la foto en Pexels
PIEZAS = {
    'anfora-decorativa-de-ceramica': 16810074,
    'arreglo-bajo-en-cuenco': 10970554,
    'ave-de-ceramica-cafe': 8066081,
    'ave-de-porcelana-azul': 34769610,
    'ave-de-porcelana-blanca': 6474158,
    'azucarera-de-ceramica': 4857892,
    'bandeja-con-florero': 2062430,
    'centro-de-mesa-con-flores': 34615486,
    'centro-de-mesa-en-cuenco-blanco': 2306282,
    'cuenco-bajo-blanco': 6944482,
    'cuenco-para-servir': 11065504,
    'escultura-curva-blanca': 36025193,
    'escultura-curva-cafe': 28486147,
    'esfera-de-porcelana': 6806407,
    'esfera-decorativa': 2285428,
    'esfera-sobre-base': 6825308,
    'figura-de-ceramica-arena': 4203100,
    'figura-de-porcelana-rosa': 5727041,
    'florero-de-vidrio-transparente': 8976495,
    'jarra-de-vidrio': 12934598,
    'jarron-alto-de-porcelana': 10013403,
    'jarron-con-relieve': 14608172,
    'jarron-de-porcelana-con-relieve': 4219038,
    'jarron-de-vidrio-ambar': 5978582,
    'juego-de-6-copas-ambar': 11560702,
    'juego-de-6-copas-de-vino': 696217,
    'juego-de-6-platos-arena': 8251778,
    'juego-de-6-platos-verdes': 95218,
    'ramo-alto-con-florero': 4270151,
    'ramo-de-flores-rosa-y-champana': 11281652,
    'ramo-en-cuenco-blanco': 17754275,
    'recipiente-con-tapa-de-ceramica': 6801449,
    'recipiente-con-tapa-verde': 6311870,
    'recipiente-de-porcelana-con-tapa': 18977904,
    'recipiente-pequeno-de-ceramica': 7191403,
    'vajilla-de-16-piezas-blanca': 18977894,
    'jarron-de-ceramica-blanca-con-asas': 11507900,   # la pieza de la plantilla (ficha-producto.html)
    # Lámparas (ficha-lampara.html y lampara-2 a lampara-6.html)
    'lampara-1': 18725629,
    'lampara-2': 34237532,
    'lampara-3': 34726411,
    'lampara-4': 6207344,
    'lampara-5': 6825324,
    'lampara-6': 1643280,
}

# Escenas: categorías, colecciones, secciones del inicio y guías
ESCENAS = {
    'cat-porcelanas': 5727041,
    'cat-jarrones': 14608172,
    'cat-flores': 11281652,
    'cat-mesa': 28059316,
    'cat-centros': 34615486,
    'cat-esculturas': 36025193,
    'cat-decoracion': 4352244,
    'cat-lamparas': 18725629,
    'col-mesa': 15864308,
    'col-primer-hogar': 4857757,
    'col-regalos': 1616113,
    'col-protagonistas': 40212145,
    'lo-nuevo': 4219038,
    'temporada': 6208120,
    'nosotros': 14715785,
    'por-mayor': 3094041,
    'historia-1': 10006407,
    'historia-2': 11507900,
    'historia-3': 6580571,
    'historia-4': 11840490,
    'ambiente-mesa': 28059307,
    'ambiente-sala': 4857757,
    'ambiente-repisa': 35266313,
    'ambiente-flores': 11334017,
    'arco-ideas': 4857757,
    'arco-buscar': 35266313,
    'arco-regalos': 17754275,
    'arco-descuentos': 6801449,
    'cierre': 34937964,
}

# Página de destino -> escena (categorías y colecciones)
DESTINO_ESCENA = {
    'porcelanas.html': 'cat-porcelanas', 'categoria.html': 'cat-jarrones', 'flores-artificiales.html': 'cat-flores',
    'mesa.html': 'cat-mesa', 'mesa-vajillas.html': 'cat-mesa', 'mesa-cristaleria.html': 'cat-mesa', 'mesa-accesorios.html': 'cat-mesa',
    'centros-de-mesa.html': 'cat-centros', 'esculturas.html': 'cat-esculturas', 'decoracion.html': 'cat-decoracion',
    'lamparas.html': 'cat-lamparas',
    'candelabros.html': 'cat-candelabros', 'navidad.html': 'cat-navidad', 'bolsos-y-sombrillas.html': 'cat-bolsos',   # del inventario (20/12/2026)
    'coleccion.html': 'col-mesa', 'coleccion-primer-hogar.html': 'col-primer-hogar',
    'coleccion-regalos.html': 'col-regalos', 'coleccion-protagonistas.html': 'col-protagonistas', 'lo-nuevo.html': 'lo-nuevo',
    'historia-primer-jarron.html': 'historia-1', 'historia-anfora.html': 'historia-2', 'historia-pesebre.html': 'historia-3',
    'historia.html': 'historia-4',
}

EXT = ('webp', 'jpg', 'jpeg', 'png')
RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'prototipos'))  # quien construye puede cambiarla


def _local(carpeta, clave, ext=EXT):
    if not RAIZ or not clave:
        return None
    for e in ext:
        ruta = 'fotos/%s/%s.%s' % (carpeta, clave, e)
        if os.path.exists(os.path.join(RAIZ, ruta)):
            return ruta
    return None


def fuente(clave, escena=False):
    """('real', ruta) | ('banco', id) | None"""
    ruta = _local('escenas' if escena else 'piezas', clave)
    if ruta:
        return 'real', ruta
    pid = (ESCENAS if escena else PIEZAS).get(clave)
    return ('banco', pid) if pid else None


def img(clave, alt='', escena=False, clase='foto-img', sizes='(min-width: 960px) 25vw, 50vw', carga='lazy', extra=''):
    """La etiqueta <img> de una pieza o escena, o '' si no hay foto."""
    f = fuente(clave, escena)
    if not f:
        return ''
    # data-clave (y data-escena) dejan que cada pasada la refresque: una foto real agregada después la reemplaza
    marca = ' data-clave="%s"%s' % (clave, ' data-escena' if escena else '')
    return ('<img class="%s" %s sizes="%s" alt="%s" loading="%s" decoding="async"%s%s>'
            % (clase, atributos(*f), sizes, alt, carga, marca, extra))


def img_recorte(clave):
    """Pieza recortada, sin fondo (PNG o WebP con transparencia), para los arcos de «Elija por tipo de pieza».
    Solo la del negocio, en prototipos/fotos/recortes/<clave>.png: una foto de banco con fondo no sirve aquí.
    Sin recorte, la página conserva el dibujo de la pieza."""
    ruta = _local('recortes', clave, ('png', 'webp'))
    if not ruta:
        return ''
    return '<img class="recorte-img" src="%s" alt="" loading="lazy" decoding="async" data-clave="%s" data-recorte>' % (ruta, clave)


def atributos(tipo, valor):
    """src, srcset y data-ref de una fuente."""
    if tipo == 'real':
        return 'src="%s" data-ref="real"' % valor
    srcset = ', '.join('%s %dw' % (PEXELS.format(id=valor, w=w), w) for w in ANCHOS)
    return 'src="%s" srcset="%s" data-ref="banco"' % (PEXELS.format(id=valor, w=800), srcset)


def src_chico(clave):
    """Una sola URL pequeña (miniaturas del carrito y del pago)."""
    f = fuente(clave)
    if not f:
        return None
    return f[1] if f[0] == 'real' else PEXELS.format(id=f[1], w=200)


def mapa_js():
    """{clave: url} de todas las piezas, para el JavaScript del sitio."""
    import json
    return json.dumps({k: src_chico(k) for k in PIEZAS}, separators=(',', ':'))


def clave_de_pagina(archivo):
    """Archivo de una ficha -> clave de su foto."""
    if archivo.startswith('pieza-'):
        return archivo[len('pieza-'):-len('.html')]
    if archivo == 'ficha-producto.html':
        return 'jarron-de-ceramica-blanca-con-asas'
    if archivo == 'ficha-lampara.html':
        return 'lampara-1'
    if archivo.startswith('lampara-'):
        return archivo[:-len('.html')]
    return None
