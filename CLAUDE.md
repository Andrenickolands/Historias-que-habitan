# CLAUDE.md

## Qué es este repositorio

Prototipos de diseño en HTML de la tienda en línea **Historias que Habitan** (decoración para el hogar, Colombia, detal y por mayor). No es la tienda: la tienda real se construirá como tema a medida en **Shopify** (decidido el 23/11/2026). Todo lo que se diseñe debe poder quedar administrable desde el admin de Shopify sin código; dónde vive cada cosa está en `docs/shopify-modelo-de-contenido.md`.

Todo el proyecto (código, documentos, textos) está en español. Las respuestas al usuario van en español, tuteándolo; los textos de la tienda van en **usted**.

## Comandos

No hay dependencias que instalar, ni pruebas automáticas ni linter: Python 3 con la biblioteca estándar. En este equipo `python` es el atajo vacío de la Microsoft Store: se usa `py -3`.

```bash
# Reconstruir todos los prototipos (páginas, fichas, galería de colecciones, inicio y fotos)
py -3 herramientas/construir_todo.py prototipos

# Servidor local (configurado en .claude/launch.json como «prototipos»; usar preview_start)
py -3 -m http.server 4173 --bind 127.0.0.1 --directory prototipos

# Capturas de página completa en escritorio y celular (con el servidor encendido; usa Chrome sin interfaz, no instala nada)
node herramientas/capturas.mjs http://localhost:4173 <carpeta>

# Copy deck del inicio: lo arma y revisa límites de palabras, palabras prohibidas, CTA genéricos y tuteo
py -3 herramientas/copy_deck_home.py docs/copy-deck-home.md herramientas/copy_deck_home_plantilla.md
```

Parámetros útiles en el navegador: `?notas` muestra las notas de estructura y los `[POR CONFIRMAR]`/`[EJEMPLO]` (ocultos por defecto); `?captura` quita los avisos flotantes; `carrito.html?ejemplo` carga un carrito de ejemplo.

## Arquitectura de los generadores

`herramientas/LEEME.md` describe cada script; lo esencial que exige leer varios archivos:

- **`prototipos/` es salida generada.** Casi todos sus HTML se reescriben en cada construcción: no se editan a mano. Se cambia el generador y se reconstruye. Excepciones editadas a mano: `herramientas/plantillas/ficha-producto.html` (plantilla de todas las fichas), `pago.html`, `quiz-orientacion.html` y `cargas.html`. `prototipos/ficha-producto.html` es salida, no la plantilla.
- **Orden de construcción.** `construir_todo.py` corre `construir_paginas.py` → `galeria_colecciones.py` → `inicio_secciones.py`. `construir_paginas.py` incluye con `exec()` a `paginas_extra.py` y `fichas.py` (no son módulos que se importan), y cada uno de los tres pasos termina llamando a `alta_fidelidad.correr()`, que pone fotos, logo y miniaturas sobre las páginas ya escritas.
- **Fuentes únicas** (cambiar ahí y reconstruir todo):
  - `sitio.py`: cabecera, menú lateral, pie, carrito (`ENVIO_GRATIS`, `hqhCarrito`), favoritos, flechas de galerías (`flechas()`), con `SITIO_CSS` y `SITIO_JS`. Llega a las páginas por `cabecera()`/`PIE`, a la plantilla de fichas por `sincronizar()` y al inicio por `inicio_secciones.py`.
  - `catalogo.py`: precio anterior, unidades y estados de cada pieza (oferta, quedan pocas, agotada) en `ESTADO`.
  - `arte.py`: dibujos de ejemplo de las piezas, usados mientras no haya foto o recorte.
  - `fotos.py`: foto de cada pieza/escena; una foto propia en `prototipos/fotos/piezas/<clave>.jpg` o `escenas/<clave>.jpg` reemplaza a la de banco, y los recortes sin fondo van en `prototipos/fotos/recortes/`.
- **El inicio se escribe por bloques.** `inicio_secciones.py` reemplaza en `prototipos/inicio.html` lo que está entre marcadores (`hero`, `arcos`, `vitrina`, `vitrina-js`); el resto del inicio se conserva.
- Cada tarjeta con precio genera su ficha (`pieza-<nombre>.html`); el nombre del archivo sale del nombre de la pieza.
- El prototipo guarda estado en `localStorage`: `hqh-carrito`, `hqh-favoritos`, `hqh-avisos`, `hqh-sesion`, `hqh-bienvenida`.

## Documentos que mandan

- `PRODUCT.md`: público, voz, posicionamiento (Hecho / Diseño / Historia) y lista de palabras prohibidas.
- `DESIGN.md`: roles de color, letra, espacios y componentes; los valores salen de `docs/tokens.json`. Público mayor: letra grande, controles de 44 px o más, contraste alto. Solo el inicio se anima con el scroll (DESIGN §9).
- `docs/handoff-desarrollo.md`: contrato de entrega, decisiones tomadas y su fecha.
- `Contexto/` (manual de marca en PDF) manda sobre todo, pero es interno y está en `.gitignore`: no se sube.
- `docs/skill-registry.md`: qué skill o agente usar para cada área (protocolo V3.0: skills primero, auditor independiente, hallazgos con evidencia). Las auditorías van en `docs/auditoria/<fecha>/` y `.ux/audits/`.

## Reglas del contenido

- Nada inventado: precios, reseñas, fechas y nombres de ejemplo van marcados con `[EJEMPLO]` o `[POR CONFIRMAR]`.
- El color de compra (champaña) se usa solo en botones de comprar; «quedan pocas» solo con conteo real.
- La tienda no escribe «IVA incluido» en ninguna parte. Hay un solo tipo de envío y el pago tiene dos pasos («Datos y entrega» → «Pago»).
- Precios en formato colombiano: `$120.000`.
- Los falsos positivos del detector de `impeccable` se registran en `.impeccable/config.json` con su motivo.

## Skills de scroll

Cada una tiene un solo encargo (detalle en `docs/skill-registry.md`):
- `scroll-craft`: escenas con scroll del **inicio**, con fotos reales, sin límite de tramos.
- `scrolltide-ai-studio`: prompts para Lovable, v0, Bolt o Cursor y exploraciones rápidas de un patrón.
- `scroll-world`: campañas y lanzamientos **fuera de la tienda**, con escenas generadas por IA (Higgsfield y ChatGPT); se aprueba el costo antes de generar.
