# Auditoría independiente · Portada y escena 2b del inicio · 13/12/2026

Auditor independiente (subagente, Protocolo V3.0), solo lectura. Chrome sin interfaz (CDP) a 1440×900, 1024×768, 768×1024 y 375×812, con y sin «reducir movimiento». Las capturas y los scripts de medición quedaron en la carpeta temporal de la sesión (no se suben).

Alcance: `prototipos/inicio.html` (fuente `herramientas/inicio_secciones.py`: portada, escena 2b, arcos, reseñas), `herramientas/galeria_colecciones.py` (galería de colecciones) y `herramientas/sitio.py` (enlace «Tienda»).

| # | Sev. | Estado | Hallazgo | Evidencia | Qué se hizo |
|---|---|---|---|---|---|
| 1 | P2 | VERIFIED | En escritorio ya no hay botón visible que abra el menú de categorías: «Tienda» es enlace y «Menú» es solo de celular; el panel solo se abre con «Buscar» | `sitio.py` (cabecera: enlace Tienda, botón Menú `solo-movil`, Buscar con `data-abrir-menu`) | Pendiente de decisión del negocio: «Tienda» como enlace fue su pedido |
| 2 | P2 | VERIFIED | En 2b (escritorio), las tres líneas y «Vendemos al detal…» empezaban al 35 % de opacidad: no llegaban a 4,5:1 | opacidad medida 0,35 al fijarse, a 1440 y 1024 | Corregido: arrancan en 0,72 (medido 0,72 a 1024×768) |
| 3 | P3 | VERIFIED | Con «reducir movimiento» todo queda quieto y visible (líneas y ramo a opacidad 1, sin animaciones, sin tramo fijado) | `getAnimations().length` = 0 | Confirmación |
| 4 | P3 | VERIFIED | Sin scroll horizontal en las cuatro anchuras, con y sin reducir movimiento | scrollWidth = clientWidth | Confirma el arreglo de 1024 px |
| 5 | P3 | VERIFIED | El ramo no se corta en ninguna anchura; a 768 px tapa la tetera y las copas de la foto | posiciones medidas del ramo | Decisión estética, sin cambio |
| 6 | P3 | VERIFIED | A 1024×768 la escena fijada medía 635 px y quedaba una franja vacía de ~60 px | alto del bloque fijado | Corregido: la escena ocupa toda la pantalla bajo la cabecera (medido 73→768) |
| 7 | P3 | INFERRED | El anillo de foco (#C8792C) sobre el velo claro ronda 3:1 | captura con Tab real | Sin cambio (estilo global, anterior a hoy) |
| 8 | P3 | VERIFIED | Contraste de la portada: H1 8,4–14,1:1; subtítulo 4,7:1 a 1440 (justo), 6,0:1 a 1024 y 375 | muestreo del píxel más desfavorable | Sin cambio; 2b no se midió en números |
| 9 | P3 | VERIFIED | Un solo h1; orden de títulos correcto; textos alternativos bien. «Cotizar para un negocio» medía 23 px de alto | altura medida del enlace | Corregido: 44 px de alto |
| 10 | P3 | VERIFIED | Consola sin errores de la página; solo un 404 de /favicon.ico | consola | Sin cambio (anterior a hoy) |
| 11 | P3 | INFERRED | El champaña se usa en antetítulos (`.arco-k`, `.g-tipo`, `.cierre2 .ante`), no solo en botones de compra | `inicio_secciones.py` | Sin cambio (anterior a hoy); queda para revisar |
| 12 | P3 | VERIFIED | Sin palabras prohibidas ni «IVA» en los textos nuevos; textos en «usted»; pendientes marcados [EJEMPLO] | búsqueda en inicio.html | Confirmación |
| 13 | P3 | VERIFIED | Portada y 2b están descritas para administrarse en Shopify (`docs/shopify-modelo-de-contenido.md`); el hueco del video está vacío, no se pudo probar | `PORTADA_VIDEO = ''` | Pendiente: aprobar el costo del video |
| 14 | P3 | VERIFIED | Galería de colecciones: 684 px de alto a 1440 y 584 a 1024; flechas de 44 px; sin desborde | medidas de la galería | Confirmación |

No se comprobó: el video de la portada (aún no existe), el contraste numérico de 2b y del anillo de foco, Safari y Firefox (sin `animation-timeline`), peso real con Lighthouse, lector de pantalla, y las capas del bodegón cargadas (con `?captura` no se cargan).
