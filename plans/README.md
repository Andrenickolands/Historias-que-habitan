# Planes de animación

Planes escritos con la skill `emil:improve-animations` a partir de la auditoría de animaciones del 08/12/2026. El negocio eligió del 1 al 5 el 11/12/2026, con el 1 resuelto sin librerías, solo con CSS.

Cada plan es autosuficiente: trae el código actual citado tal cual, el código final con todos sus valores, los pasos, los límites y cómo comprobarlo. Lo puede ejecutar cualquier agente sin haber visto esta conversación. Todos se escribieron sobre el commit `8ebbff1`; si el código cambió, el plan pide detenerse y avisar.

| # | Plan | Severidad | Estado |
| --- | --- | --- | --- |
| 001 | [Quitar la capa Motion que falla y dejar la presión de los botones en CSS](001-presion-de-botones-sin-motion.md) | ALTA | DONE |
| 002 | [Que el menú lateral y el subrayado de la navegación respeten «reducir movimiento»](002-menu-y-subrayado-con-movimiento-reducido.md) | MEDIA | DONE |
| 003 | [Que lo que se mueve al pasar el cursor solo se mueva con un ratón de verdad](003-hover-solo-con-raton.md) | MEDIA | DONE |
| 004 | [Que dos clics rápidos en una flecha avancen dos fotos (o dos pasos)](004-clics-rapidos-en-las-flechas.md) | MEDIA | DONE |
| 005 | [Que «reducir movimiento» quite el movimiento, pero no los cambios de color ni los fundidos](005-movimiento-reducido-sin-apagar-todo.md) | MEDIA | DONE |

## Orden recomendado

1. **001**: es el de mayor efecto, porque hoy ningún botón responde al presionar. También quita una petición a un CDN en cada página.
2. **002**: son cinco líneas y cubre el inicio, que no recibe la regla global de movimiento reducido.
3. **003**: va después de 001, porque los dos tocan las reglas seguidas de `.boton.comprar` en `herramientas/sitio.py`:
   - 001 cambia la `transition` (línea 567).
   - 003 cambia el `:hover` (línea 568).
4. **005**: independiente.
5. **004**: independiente; es solo JavaScript.

Reconstruye y comprueba después de cada plan (`py -3 herramientas/construir_todo.py prototipos`), no al final de todos: así, si algo falla, se sabe qué plan fue.

## Dependencias y cruces

- **001 → 003**: el mismo bloque de `.boton.comprar`, en líneas distintas.
- **002 y 005**: se complementan sin chocar.
  - 002 agrega una regla al final de `SITIO_CSS` (todas las páginas).
  - 005 cambia los bloques globales de `prototipos/base.css` y de la plantilla.
  - En las fichas y en las páginas de catálogo, la regla del subrayado de 002 queda repetida tras 005; en el inicio, es la única que hay.
- **003 y 005**: 003 protege cada efecto con `(prefers-reduced-motion:no-preference)`, así que no depende de 005.

## Fuera de estos planes (de la misma auditoría, sin elegir)

- **6**: unificar el acercamiento de las fotos al pasar el cursor. Hoy hay seis recetas distintas, de 250 a 600 ms y de ×1,03 a ×1,06.
- **7**: fichas de duración. Faltan una corta y una media, hay 11 curvas escritas a mano, y la regla de los botones pisa `--dur` y `--curva`.
- **8**: la galería de colecciones se estira 500 ms al pasar el cursor y mide la página en cada cuadro.
- **9**: el botón de WhatsApp anima `bottom` en lugar de `translate`.
- **10**: al arrastrar una fila, si se detiene y luego se suelta, igual sale disparada.
- **Oportunidades**:
  - Las líneas del carrito en su propia página.
  - La ventana del boletín en celular.
  - «Ampliar la foto».
  - El cambio de precio al elegir tamaño.
- **Pendiente para cuando estén las escenas con scroll del inicio**: revisar el movimiento reducido del inicio con el criterio de 005. El inicio no carga `base.css` y cada sección lleva su propia regla, que hoy también apaga los fundidos.

## Cómo ejecutar un plan

Pásale el archivo del plan a un agente, por ejemplo con `emil:improve-animations execute plans/001-presion-de-botones-sin-motion.md`, o hazlo a mano siguiendo los pasos. Al terminar, cambia su estado a DONE en esta tabla y en el propio plan.
