# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Prototipos en HTML, CSS y JavaScript sin framework, generados con Python desde `herramientas/` hacia `prototipos/`. La tienda real se construirá en Shopify (decidido el 23/11/2026; falta elegir plan estándar o Plus). Todo lo que se diseñe debe poder quedar administrable desde Shopify sin código (ver `docs/shopify-modelo-de-contenido.md`).

## Users

- **Detal, mayoría señoras adultas y mayores en Colombia.** Llegan sobre todo desde el celular, por redes y búsqueda. Tres trabajos: decorar su casa, dar un regalo y tener algo para lucir cuando reciben visitas.
- **Comercios que compran por mayor.** Piden cotización; necesitan condiciones y precios al por mayor claros.

## Product Purpose

Tienda en línea de decoración y objetos para el hogar: porcelanas y figuras, jarrones y recipientes, flores artificiales, mesa (vajillas, cristalería, accesorios), centros de mesa, esculturas pequeñas y lámparas. Vende al detal y por mayor. Éxito: que en el primer vistazo se entienda qué vende la tienda y que la compra se complete en el celular.

## Positioning

Cada pieza se presenta con lo que se sabe de ella y lo que puede significar en una casa, separado en tres niveles: **Hecho** (dato verificable), **Diseño** (interpretación) e **Historia** (propuesta emocional). Frase institucional: «Hay objetos que no solo decoran. Cuentan historias.» Eslogan: «Objetos que se vuelven herencia.»

## Operating Context

- Compra desde publicaciones de Instagram y TikTok, a menudo en el navegador interno de esas apps.
- Ayuda por WhatsApp en todo el sitio.
- Un solo tipo de envío; pago en dos pasos.
- Estados de pieza comunes a todo el sitio: oferta (con precio anterior real), quedan pocas (conteo real) y agotada (con aviso de llegada).

## Capabilities and Constraints

- Prototipos navegables existentes: inicio aprobado (`prototipos/inicio.html`, 14 secciones), tienda, categorías, colecciones, fichas de todas las piezas, carrito, pago, cuenta, favoritos, búsqueda y páginas de ayuda.
- Fuente única del estado comercial: `herramientas/catalogo.py`.
- Cabecera y pie compartidos: `herramientas/sitio.py`.
- El checkout de Shopify solo se personaliza a fondo con Plus.
- [POR CONFIRMAR] pasarela de pago, operador logístico, monto de envío gratis, condiciones mayoristas. (Novedades por correo: Shopify Messaging, 18/12/2026.) (El WhatsApp, la razón social, el NIT, la dirección y el dominio, en Hostinger, ya los dio el negocio, 15/12/2026.)

## Brand Commitments

- Sistema de diseño en Claude Design «Historias que Habitan» (https://claude.ai/artifact/DERfYk944wQjPJfoG5VoVU) y `docs/tokens.json`: Cormorant Garamond para títulos, Jost para texto; base greige con `tinta`, acentos de vida (`borgona`, `oatmeal`, `champagne`, `mocha`, `verde-pino`, `lila`), un acento por pieza; logo original vectorizado (H, h interna, línea y estrella).
- Voz: trato de **tú**, elegante y cercana, frases cortas, precios en formato colombiano ($120.000). Desde el 28/12/2026 la tienda tutea, por cercanía con quien compra (antes trataba de usted y la única frase en «tú» era «a los que más quieres», en la escena con scroll del inicio, 2b). Cuando el texto habla de la pieza, de quien recibe un regalo o de terceros, se queda en tercera persona («su ficha», «su caja»).
- Palabras prohibidas: innovador, único, revolucionario, sostenible, lujo, monopolio, auténtico, original, histórico, artesanal, ecológico, heredado, de época, asesoría personalizada. «Exclusivo» solo como sello visual; «ofertas exclusivas» del modal de bienvenida es una excepción aprobada por el negocio.
- El país de origen va solo en la ficha técnica.
- Nada inventado: ni historias, ni cifras, ni reseñas. Los ejemplos se marcan como ejemplo. Sin urgencia ni escasez falsas.
- Nunca mencionar ni insinuar a JH Cristalería y Regalos.

## Evidence on Hand

- Manual de marca en PDF (`Contexto/`, fuera del repositorio público) y artefactos de marca en Claude Design (manual, brief y logo en la nueva paleta).
- Catálogo de prototipo con 36 piezas y 6 lámparas; precios, ofertas y existencias son de ejemplo.
- **No hay fotos reales todavía.** Para la alta fidelidad se usan fotos del negocio cuando lleguen y, mientras tanto, fotos libres de banco marcadas como referencia. No hay reseñas reales, modelos 3D ni textos legales revisados.

## Product Principles

1. Que se entienda qué vende la tienda en el primer vistazo.
2. La compra se completa en el celular sin ayuda.
3. La historia acompaña y no estorba: el precio y la pieza van primero.
4. Honestidad comercial: precios, ofertas, existencias y origen siempre reales.
5. Todo administrable en Shopify por el negocio.

## Accessibility & Inclusion

Público mayoritario de señoras: controles grandes y visibles (mínimo 44 px), texto de 15 px o más, contraste AA, botones con palabras y no solo íconos, sin depender del hover.
