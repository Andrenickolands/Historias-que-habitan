# -*- coding: utf-8 -*-
# Páginas legales y de posventa, escritas desde las Políticas HqH del negocio (versión 0.8, 15/12/2026; antes la 0.5, del mismo día).
# El negocio: «actualiza los tyt politica de privacidad y demás» (15/12/2026). Las fuentes son los documentos del negocio, sin
# reescribirlos, en docs/legal/politicas/:
#   01-terminos-y-condiciones.md          → prototipos/terminos.html
#   02-tratamiento-de-datos.md            → prototipos/politica-de-datos.html
#   03-cookies.md                         → prototipos/politica-de-cookies.html
#   05-garantias-retracto-y-devoluciones  → prototipos/cambios-y-garantia.html (Guía de posventa)
# El paquete completo (con 04 Autorizaciones, 06 Condiciones por destino, el HTML consolidado y el material interno) está en
# Contexto/politicas-v08/ (y la versión anterior en Contexto/politicas-v05/), que es interno y no se sube. Para cambiar un texto legal: se edita el .md y se reconstruye.
#
# Reemplazado el 15/12/2026: un borrador propio hecho con las skills privacy-legal:reg-gap-analysis y legal:compliance-check.
# Su análisis de brechas sigue en docs/legal/brechas-2026-12-15.md.
#
# Reglas de esta página:
# - Los datos entre corchetes que el negocio aún no ha dado quedan VISIBLES (el 15/12/2026 ya no queda ninguno en las cuatro páginas).
# - Nombre, NIT y dirección los pone IDENTIDAD desde sitio.py (15/12/2026); la versión y la vigencia, VERSIONES y VIGENCIA.
# - Los corchetes que son instrucciones internas ([Mostrar…], [Precisar…], [Anexar…], [Identificar…]) van como nota oculta (P),
#   porque el README del paquete pide separarlas de lo que lee el cliente. Se ven con ?notas.
# - Los correos, el WhatsApp, las direcciones web y los nombres de las otras políticas se vuelven enlaces.
# - AJUSTES lista los únicos cambios sobre el texto del negocio, cada uno con su motivo.
# Se incluye con exec() desde paginas_extra.py: usa nueva, migas, INI, P, atajo, foto_marco y los íconos de paginas_extra.

import unicodedata
import html as _html

RAIZ_LEGAL = os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'herramientas',
                          '..', 'docs', 'legal', 'politicas')

# Cambios sobre el texto v0.5 del negocio. (archivo, texto del negocio, texto publicado, motivo)
AJUSTES = [
    ('01-terminos-y-condiciones.md',
     'El envío se calcula según la ciudad y se muestra aparte antes de pagar.',
     'El envío se calcula según el destino y se muestra aparte antes de pagar.',
     'Plan Shopify Basic (15/12/2026): no permite tarifas calculadas por transportistas externos en el pago; las tarifas son manuales '
     'por zona. El negocio: «No prometer cálculo por ciudad hasta demostrarlo».'),
    # Envia.com se nombra solo en las páginas legales (Términos, Tratamiento de datos, Cambios y garantía); en el pago y en Envíos,
    # «socios transportistas» (el negocio, 15/12/2026: «solo se nombre de los terminos y condiciones pilticas de datos y paginas legales que lo requieran»;
    # antes: el negocio, 15/12/2026: «no mencionemos a envia ahí solo dentro de la politica de tratamientos de datos ahí mencionesmos algo como socios transportistas»)
    ('02-tratamiento-de-datos.md',
     'Para gestionar tu envío compartimos con Envia.com y la transportadora asignada los datos necesarios del destinatario,',
     'Para gestionar tu envío compartimos con nuestros socios transportistas, Envia.com y la transportadora asignada, los datos necesarios del destinatario,',
     'El pago dice «socios transportistas»; aquí se dice quiénes son, para que el enlace de la casilla lleve a sus nombres (el negocio, 15/12/2026).'),
    # Proveedores (el negocio, 15/12/2026: «pixel de google y meta, tengo el dominio y el correo de dominio en hostinger pero aún no se ha
    # decidido el email marketing»). Fuentes y fechas de consulta en docs/legal/brechas-2026-12-15.md, sección 9, «Proveedores y países».
    ('02-tratamiento-de-datos.md',
     '[proveedor de correo electrónico] en comunicaciones y [proveedor autorizado de medición] si lo permite.',
     'Hostinger en el correo de la tienda y, solo si lo autorizas, Google en medición y publicidad y Meta en publicidad.',
     # Antes (15/12/2026): además «[Completar el proveedor del correo de novedades antes de enviar el primero y subir la versión de esta política].»
     'Correo de dominio en Hostinger; píxeles de Google y de Meta. El correo de novedades sigue sin decidir: va como nota oculta.'),
    ('02-tratamiento-de-datos.md',
     '[Completar razón social, finalidad, canal y enlace de cada responsable independiente confirmado].',
     'Google (Google LLC) y Meta (Meta Platforms, Inc.) pueden usar los datos de medición y publicidad para sus propias finalidades. '
     'En sus políticas puedes consultar ese uso y cómo ejercer tus derechos ante ellos: https://policies.google.com/privacy y '
     'https://www.facebook.com/privacy/policy. Shopify, que aloja la tienda, también trata los datos de tu visita y de tus compras para '
     'prestar servicios que combinan información de tu actividad en otras tiendas de Shopify y con Shopify, incluida publicidad si la '
     'autorizas en el aviso de cookies. Para eso tus datos se comparten con Shopify y con terceros que pueden estar en otros países. Puedes '
     'consultar su política en https://www.shopify.com/co/legal/privacy/consumers y oponerse o pedir que borre tus datos en '
     'https://privacy.shopify.com/es. [Completar lo mismo para cualquier otro responsable independiente que se confirme].',
     'La política promete decir quiénes son, qué uso harán y cómo ejercer los derechos ante ellos; con los píxeles confirmados ya se puede.'),
    # Novedades por correo con Shopify Messaging, que exige Shopify Network Intelligence (el negocio, 18/12/2026: «tengo plan basic si se
    # puede si»). Shopify pide decir que aloja la tienda, que combina datos con otras tiendas y enlazar su política y su portal de privacidad.
    ('02-tratamiento-de-datos.md',
     'intervienen Shopify en comercio y cuentas,',
     'intervienen Shopify en comercio, cuentas y correos de novedades,',
     'Shopify Messaging envía las novedades por correo (el negocio, 18/12/2026).'),
    ('02-tratamiento-de-datos.md',
     'Puede haber tratamiento en [países y proveedores verificados].',
     'Puede haber tratamiento en Canadá y Estados Unidos, entre otros países (Shopify, que recibe los datos de Suramérica por medio de su '
     'empresa en Irlanda); en Francia y Alemania (Hostinger, por el correo de la tienda); en Estados Unidos, Irlanda, Dinamarca y Suecia, '
     'entre otros (Meta, por WhatsApp y, si lo autorizas, por su píxel); y en servidores de Google fuera de Colombia, si autorizas medición o '
     'publicidad. [Verificar los países de Wompi, Envia.com y la transportadora].',
     'Países que declara cada proveedor en su página oficial (consultadas el 15/12/2026). Google no nombra países.'),
]

# Versión y vigencia (el negocio, 15/12/2026: «fecha de vigencia hoy apenas agreguemos el responsable crea los identificadores de la versión»).
# Llenan «[identificador aprobado]» y «[fecha efectiva]» del texto del negocio: HQH, la sigla del documento y el número de versión.
# Una versión nueva de un documento sube el número (HQH-TC-1.1, HQH-TC-2.0…) y cambia la vigencia; el pago guarda los mismos
# identificadores en su registro de consentimiento (prototipos/pago.html, VERSIONES): si cambian aquí, cambiarlos allá.
# Antes: «Versión [identificador aprobado] · Vigente desde [fecha efectiva]» (reemplazado el 15/12/2026)
VIGENCIA = 'el 15 de diciembre de 2026'
# HQH-PD-1.1 (18/12/2026): Shopify envía las novedades y trata datos con Network Intelligence. Antes: HQH-PD-1.0, vigente desde el 15/12/2026
# HQH-TC-1.1 (29/12/2026, el negocio: «quitemos todas las menciones al tema de devolver dinero o reponer la pieza»): sin retracto,
# reversión del pago, reposición ni devolución del dinero. Antes: HQH-TC-1.0, vigente desde el 15/12/2026
# HQH-TC-1.2 y HQH-PD-1.2 (29/12/2026, el negocio: «obviamente necesitamos fotos para revisar el caso»): las fotos de una pieza rota
# o con defecto dejan de ser opcionales; sin un año de garantía anunciado, sin reparación gratuita escrita ni constancia de recibo,
# y «Roturas y errores de entrega» pasa a «Errores de entrega». Antes: HQH-TC-1.1 y HQH-PD-1.1
VIGENCIA_PROPIA = {'02-tratamiento-de-datos.md': 'el 29 de diciembre de 2026', '01-terminos-y-condiciones.md': 'el 29 de diciembre de 2026'}
VERSIONES = {'01-terminos-y-condiciones.md': 'HQH-TC-1.2',    # Términos y condiciones de compra
             '02-tratamiento-de-datos.md': 'HQH-PD-1.2',      # Política de tratamiento de datos personales
             '03-cookies.md': 'HQH-PC-1.0'}                    # Política de cookies

# Identidad del vendedor y responsable: los datos viven en sitio.py (NOMBRE_LEGAL, NIT, DIRECCION).
import sitio as _identidad
IDENTIDAD = (('[nombre completo o razón social]', _identidad.NOMBRE_LEGAL), ('[Nombre completo o razón social]', _identidad.NOMBRE_LEGAL),
             ('[NIT]', _identidad.NIT),
             ('notificación judicial en [dirección]', 'notificación judicial en la ' + _identidad.DIRECCION), ('[dirección]', _identidad.DIRECCION))

WA_NUMERO, WA_ENLACE = '+57 301 527 8569', 'https://wa.me/573015278569'
INSTRUCCION = re.compile(r'^(Mostrar|Precisar|Anexar|Identificar|Completar|Verificar|Confirmar|Separar)\b')
OTRAS_POLITICAS = (('Política de tratamiento de datos personales', 'politica-de-datos.html'),
                   ('Política de tratamiento de datos', 'politica-de-datos.html'),
                   ('Política de cookies', 'politica-de-cookies.html'),
                   ('Términos y condiciones de compra', 'terminos.html'))

CSS_DOC += r'''
/* Páginas legales (15/12/2026): texto del negocio, índice con enlaces de 44 px, listas con separadores y nada de tablas anchas */
.legal-intro{font-size:1.125rem;max-width:60ch}
.indice-legal{margin:var(--s5) 0 var(--s6);padding:var(--s4) var(--s5);border:1px solid var(--perla);border-radius:2px}
.indice-legal>p{margin:0 0 var(--s1);font-weight:500}
.doc .indice-legal ol{margin:0;padding-left:var(--s5)}
.indice-legal li{margin:0;break-inside:avoid}
.indice-legal a{display:inline-block;padding:10px 0;line-height:1.5}
.doc .usos{list-style:none;padding:0;margin:var(--s4) 0 var(--s5);border-top:1px solid var(--perla)}
.usos li{margin:0;padding:var(--s4) 0;border-bottom:1px solid var(--perla)}
.doc .usos h3{margin:0 0 var(--s2);font-size:1.25rem}
.usos p{margin:0 0 var(--s1)}
.doc code{font-family:ui-monospace,Consolas,monospace;font-size:.9375rem;background:var(--suave);padding:2px 6px;border-radius:2px}
.legal-acciones{display:flex;flex-wrap:wrap;gap:var(--s3);margin:var(--s4) 0}
.eleccion-cookies p{margin-bottom:var(--s3)}
.rota-aviso{margin-top:var(--s5)}
@media (min-width:640px){.indice-legal ol{columns:2;column-gap:var(--s6)}}
@media print{
  .cabecera,.pie,.migas,#cookies,.wa-flotante,.indice-legal,.legal-acciones,.atajos-ayuda{display:none!important}
  .doc{max-width:none}
}
'''


def slug(texto):
    t = unicodedata.normalize('NFD', texto.lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def leer_politica(archivo):
    """Lee un .md del negocio: título (#), datos de cabecera (>), introducción, secciones (##) y la línea «Versión … · Vigente desde …»."""
    t = io.open(os.path.join(RAIZ_LEGAL, archivo), encoding='utf-8').read().replace('\r\n', '\n')
    for a, antes, despues, _motivo in AJUSTES:
        if a == archivo:
            assert t.count(antes) == 1, (archivo, antes)
            t = t.replace(antes, despues)
    for hueco, dato in IDENTIDAD:
        t = t.replace(hueco, dato)
    if archivo in VERSIONES:
        assert '[identificador aprobado]' in t and '[fecha efectiva]' in t, archivo
        t = t.replace('[identificador aprobado]', VERSIONES[archivo]).replace('[fecha efectiva]', VIGENCIA_PROPIA.get(archivo, VIGENCIA))
    doc = {'titulo': '', 'meta': [], 'intro': [], 'secciones': [], 'firma': ''}
    actual = None
    for bloque in re.split(r'\n\s*\n', t.strip()):
        lineas = [l.strip() for l in bloque.strip().splitlines()]
        if lineas[0].startswith('# '):
            doc['titulo'] = lineas[0][2:].strip()
        elif lineas[0].startswith('>'):
            doc['meta'] = [l.lstrip('>').strip() for l in lineas]
        elif lineas[0].startswith('## '):
            actual = [lineas[0][3:].strip(), []]
            doc['secciones'].append(actual)
            if len(lineas) > 1:
                actual[1].append(' '.join(lineas[1:]))
        elif re.match(r'^Versión .*· Vigente desde', lineas[0]):
            doc['firma'] = ' '.join(lineas)
        else:
            (actual[1] if actual else doc['intro']).append(' '.join(lineas))
    m = re.search(r'\d{1,2} de [a-záéíóú]+ de \d{4}', ' '.join(doc['meta']))
    doc['fecha'] = m.group(0) if m else '[fecha]'
    m = re.search(r'Versión ([\d.]+)', ' '.join(doc['meta']))
    doc['version'] = m.group(1) if m else ''
    return doc


def en_linea(texto, pagina):
    """Texto del negocio a HTML: escapa, oculta las instrucciones internas y enlaza correos, WhatsApp, web y otras políticas."""
    guardados = []

    def guardar(html):
        guardados.append(html)
        return '\x00%d\x00' % (len(guardados) - 1)

    t = _html.escape(texto, quote=False)
    t = re.sub(r'\[([^\]]+)\](\.?)', lambda m: guardar(P % ('[' + m.group(1) + ']' + m.group(2)))
               if INSTRUCCION.match(m.group(1)) else m.group(0), t)

    def web(m):
        u = m.group(0)
        cola = re.search(r'[.,;:)]+$', u)
        cola = cola.group(0) if cola else ''
        u = u[:len(u) - len(cola)]
        return guardar('<a href="%s" rel="noopener">%s</a>' % (u, u)) + cola
    t = re.sub(r'https?://[^\s<]+', web, t)
    t = re.sub(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+', lambda m: guardar('<a href="mailto:%s">%s</a>' % (m.group(0), m.group(0))), t)
    t = re.sub(re.escape(WA_NUMERO), lambda m: guardar('<a href="%s" rel="noopener">%s</a>' % (WA_ENLACE, WA_NUMERO)), t)
    for dato in (_identidad.NIT, _identidad.DIRECCION):
        t = t.replace(dato, guardar(_identidad.junto(dato)))
    for nombre, destino in OTRAS_POLITICAS:
        if destino != pagina:
            t = re.sub(re.escape(nombre), lambda m, d=destino: guardar('<a href="%s">%s</a>' % (d, m.group(0))), t)
    while '\x00' in t:
        t = re.sub(r'\x00(\d+)\x00', lambda m: guardados[int(m.group(1))], t)
    return t


def parrafos(lista, pagina, clase=''):
    return ''.join('    <p%s>%s</p>\n' % (' class="%s"' % clase if clase else '', en_linea(p, pagina)) for p in lista)


def indice(secciones):
    return ('    <nav class="indice-legal" aria-label="Contenido de la página"><p>Contenido</p><ol>'
            + ''.join('<li><a href="#%s">%s</a></li>' % (i, _html.escape(t)) for i, t, _ in secciones) + '</ol></nav>\n')


def firma(doc, extra=''):
    texto = 'Actualizada el %s' % doc['fecha'] + (' · ' + en_linea(doc['firma'], '') if doc['firma'] else '') + '.'
    return ('    <p class="firma">' + extra + texto + ' '
            + P % ('[Políticas HqH v%s del negocio, borrador para revisión: lo aprueba un abogado en Colombia antes de publicar]' % doc['version'])
            + '</p>\n')


# ---------------------------------------------------------------- Términos y condiciones de compra
T = leer_politica('01-terminos-y-condiciones.md')
T_SEC = [('t-' + slug(ti), ti, ps) for ti, ps in T['secciones']]
nueva('terminos.html', T['titulo'],
      'Condiciones para comprar en Historias que Habitan: precios, pago, envío, garantía y atención.',
      migas(INI, ('Términos y condiciones', '')) + '''
  <article class="doc">
    <header class="intro"><h1>''' + T['titulo'] + '''</h1>
''' + parrafos(T['intro'], 'terminos.html', 'legal-intro') + '''    </header>
    <div class="legal-acciones"><button type="button" class="boton secundario" data-imprimir>Imprimir o guardar estas condiciones</button></div>
''' + indice(T_SEC)
      + ''.join('    <h2 id="%s">%s</h2>\n' % (i, ti) + parrafos(ps, 'terminos.html') for i, ti, ps in T_SEC)
      + firma(T) + '  </article>',
      guion='<script>document.querySelector(\'[data-imprimir]\').addEventListener(\'click\', () => print());</script>\n')


# ---------------------------------------------------------------- Tratamiento de datos personales
D = leer_politica('02-tratamiento-de-datos.md')
D_SEC = [('d-' + slug(ti), ti, ps) for ti, ps in D['secciones']]
# «Qué datos recogemos y para qué» viene en párrafos con el momento al comienzo («Compra y entrega. Usamos…»): se muestra como
# una lista con el momento de título, sin cambiar las palabras.
ETIQUETAS_USOS = ['Compra y entrega', 'Cuenta opcional', 'Novedades opcionales', 'Avisos de llegada', 'Mayoristas',
                  'Roturas y reclamos', 'Seguimiento', 'WhatsApp y redes', 'Navegación']


def usos(lista, pagina):
    partes = re.split(r'(?:^|(?<=\. ))(' + '|'.join(map(re.escape, ETIQUETAS_USOS)) + r')\. ', ' '.join(lista))
    assert partes[0].strip() == '' and len(partes) == 1 + 2 * len(ETIQUETAS_USOS), 'cambió «Qué datos recogemos y para qué»'
    return ('    <ul class="usos">\n'
            + ''.join('      <li><h3>%s</h3><p>%s</p></li>\n' % (partes[k], en_linea(partes[k + 1].strip(), pagina))
                      for k in range(1, len(partes), 2))
            + '    </ul>\n')


nueva('politica-de-datos.html', D['titulo'],
      'Qué datos personales trata Historias que Habitan, para qué, con quién los comparte y cómo conocerlos, corregirlos o pedir que se borren.',
      migas(INI, ('Tratamiento de datos', '')) + '''
  <article class="doc">
    <header class="intro"><h1>''' + D['titulo'] + '''</h1>
''' + parrafos(D['intro'], 'politica-de-datos.html', 'legal-intro') + '''    </header>
''' + indice(D_SEC)
      + ''.join('    <h2 id="%s">%s</h2>\n' % (i, ti)
                + (usos(ps, 'politica-de-datos.html') if ti == 'Qué datos recogemos y para qué' else parrafos(ps, 'politica-de-datos.html'))
                for i, ti, ps in D_SEC)
      + firma(D) + '  </article>')


# ---------------------------------------------------------------- Cookies
# La política del negocio pide anexar el inventario verificado. Mientras no exista, el anexo muestra la lista que publica Shopify
# para las tiendas (shopify.com/legal/cookies, actualizada el 20/11/2026), marcada como ejemplo. El aviso de cookies de Shopify
# («Privacidad del cliente») viene apagado para Colombia: hay que activarlo para esta región (plan Basic incluido).
C = leer_politica('03-cookies.md')
C_SEC = [('c-' + slug(ti), ti, ps) for ti, ps in C['secciones']] + [('c-inventario', 'Inventario de cookies', [])]


def cookie(nombre, tipo, para, dura, proveedor='Shopify'):
    return ('      <li><h3><code>%s</code></h3><p>%s</p><p><strong>Proveedor:</strong> %s · <strong>Tipo:</strong> %s · '
            '<strong>Dura:</strong> %s.</p></li>\n' % (nombre, para, proveedor, tipo, dura))


# La nota de verificación va oculta (P), como las demás: se veía al cliente porque estaba escrita como texto (corregido el 15/12/2026).
# Antes: «Lista de ejemplo, según la política de cookies que Shopify publica para las tiendas (20 de noviembre de 2026).» con la nota a la vista
INVENTARIO = ('    <p>Cookies que Shopify, la plataforma de la tienda, declara para sus tiendas (lista del 20 de noviembre de 2026), y las de los píxeles de Google y de Meta, que solo se activan si autorizas medición o publicidad. '
              + P % '[POR CONFIRMAR: inventario verificado en la tienda publicada, con las aplicaciones instaladas: proveedor, dominio, datos, propósito y duración reales]'
              + '</p>\n'
              '    <ul class="usos">\n'
              + cookie('cart', 'necesaria', 'Guarda lo que hay en tu carrito.', '91 días')
              + cookie('_shopify_essential', 'necesaria', 'Mantiene tu sesión y tu pago, y protege la tienda.', '1 año')
              + cookie('localization', 'necesaria', 'Recuerda tu país para mostrarte precios y envíos.', '1 año')
              + cookie('_shopify_cmp', 'necesaria', 'Guarda tu elección de cookies.', '1 año')
              + cookie('_shopify_analytics', 'medición', 'Mide las visitas y cómo se usa la tienda.', '1 año')
              + cookie('_shopify_marketing', 'publicidad', 'Mide qué anuncios traen visitas o compras.', '1 año')
              # Google: business.safety.google/adscookies. Meta: documentación del píxel; las duraciones de _fbp y _fbc se verifican en la tienda
              + cookie('_ga y _ga_*', 'medición', 'Distinguen una visita de otra para contar visitas y páginas vistas.', '2 años', 'Google')
              + cookie('_gcl_au', 'publicidad', 'Mide si un anuncio de Google termina en una compra.', '90 días', 'Google')
              + cookie('_fbp', 'publicidad', 'Identifica el navegador para medir los anuncios de Facebook e Instagram.', '3 meses', 'Meta')
              + cookie('_fbc', 'publicidad', 'Recuerda que llegó desde un anuncio de Facebook o Instagram.', '90 días', 'Meta')
              + '    </ul>\n')

nueva('politica-de-cookies.html', C['titulo'], 'Qué tecnologías usa la tienda en tu navegador, para qué y cómo elegir o cambiar tu elección.',
      migas(INI, ('Política de cookies', '')) + '''
  <article class="doc">
    <header class="intro"><h1>''' + C['titulo'] + '''</h1>
''' + parrafos(C['intro'], 'politica-de-cookies.html', 'legal-intro') + '''    </header>
    <div class="caja eleccion-cookies" aria-live="polite"><p><strong>Tu elección:</strong> <span id="eleccion">todavía no has elegido</span>.</p>
      <button type="button" class="boton secundario" id="cambiar-cookies">Cambiar mi elección</button></div>
''' + indice(C_SEC)
      + ''.join('    <h2 id="%s">%s</h2>\n' % (i, ti) + (INVENTARIO if i == 'c-inventario' else parrafos(ps, 'politica-de-cookies.html'))
                for i, ti, ps in C_SEC)
      + firma(C) + '  </article>',
      guion=r'''<script>
/* Muestra la elección guardada por el aviso de cookies (base.js, «hqh-cookies») y la deja cambiar con el panel «Configurar» */
(() => {
  const texto = { necesarias: 'solo necesarias', medicion: 'medición sí, publicidad no', publicidad: 'publicidad sí, medición no', todas: 'medición y publicidad' };
  const pintar = () => { const v = window.hqhCookies ? window.hqhCookies.leer() : null; document.getElementById('eleccion').textContent = texto[v] || 'todavía no has elegido'; };
  pintar();
  document.getElementById('cambiar-cookies').addEventListener('click', () => window.hqhCookies && window.hqhCookies.abrir());
  document.addEventListener('hqh-cookies', pintar);
})();
</script>
''')


# ---------------------------------------------------------------- Cambios, garantía y retracto (Guía de posventa)
# Desde el 15/12/2026 el texto es el módulo 05 del negocio. Lo anterior (retracto en cuatro filas, «Cambios: escríbanos con la pieza
# que prefiere» y «Cómo pedir un cambio o una devolución») quedó en CAMBIOS_ANTERIOR, en paginas_extra.py. Cambio de fondo: la tienda
# NO ofrece cambios por preferencia («no ofrecemos cambios voluntarios por preferencia de color, tamaño, diseño o referencia»).
# Se conservan los ids #cambios, #garantia y #roturas, porque la ficha y Preguntas enlazan a ellos. Desde el 29/12/2026 la página
# se llama «Cambios y garantía» y ya no tiene retracto ni reversión del pago (el negocio).
G = leer_politica('05-garantias-retracto-y-devoluciones.md')
IDS_POSVENTA = {'Cómo iniciar el trámite': 'tramite', 'Qué procedimiento usar': 'procedimiento', 'Envío y entrega': 'envio',
                'Derecho de retracto': 'retracto', 'Cambios por preferencia personal': 'cambios', 'Garantía': 'garantia',
                'Errores de entrega': 'roturas', 'Reversión del pago': 'reversion', 'Atención y reclamos': 'atencion',
                'Plazos de la garantía': 'plazos'}
assert all(ti in IDS_POSVENTA for ti, _ in G['secciones']), [ti for ti, _ in G['secciones'] if ti not in IDS_POSVENTA]
ROTA_BLOQUE = '''    <section class="rota-bloque" aria-label="Reportar una pieza rota">
      ''' + foto_marco('cambios-rota', 'Pocillo de porcelana con borde dorado, recién desempacado', sizes='(min-width: 640px) 260px, 100vw') + '''
      <div><p>Puedes reportar una pieza rota en línea, con fotos de la pieza y de la caja.</p>
        <a class="boton secundario" href="pieza-rota.html">Reportar una pieza rota</a></div>
    </section>
'''

nueva('cambios-y-garantia.html', 'Cambios y garantía', 'Garantía, roturas, errores de entrega y cómo iniciar un trámite de posventa.',
      migas(INI, ('Cambios y garantía', '')) + '''
  <article class="doc">
    <header class="intro"><h1>Cambios y garantía</h1>
      <p>Qué hacer si una pieza tiene un defecto o llegó rota, si recibiste algo distinto de lo que pediste o si tu pedido no llegó.</p></header>
    <nav aria-labelledby="t-que" style="margin-top:var(--s6)">
      <h2 id="t-que" style="margin-top:0">¿Qué necesitas?</h2>
      <ul class="atajos-ayuda">
''' + atajo('#cambios', I_CAMBIO, 'Cambios', 'Si prefieres otra pieza')
      + atajo('#garantia', I_GARANTIA, 'Garantía', 'Si la pieza tiene un defecto')
      + atajo('pieza-rota.html', I_ROTA, 'Pieza rota', 'Si llegó rota en el envío') + '''      </ul>
    </nav>
''' + ''.join('    <h2 id="%s">%s</h2>\n' % (IDS_POSVENTA[ti], ti) + parrafos(ps, 'cambios-y-garantia.html')
              + (ROTA_BLOQUE if IDS_POSVENTA[ti] == 'roturas' else '') for ti, ps in G['secciones']) + '''
    <p class="legal-acciones"><a class="boton secundario" href="#" data-wa>Escribir por WhatsApp</a></p>
''' + firma(G, 'Superintendencia de Industria y Comercio: <a href="https://www.sic.gov.co" rel="noopener">www.sic.gov.co</a> · ')
      + '  </article>')
