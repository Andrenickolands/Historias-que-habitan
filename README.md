# Historias que Habitan · tema de Shopify

Esta rama guarda el **tema de Shopify ya convertido** (Online Store 2.0), listo para conectarlo desde
Shopify → Tienda online → Temas → Agregar tema → Conectar desde GitHub.

- `develop`: pruebas. Se conecta como tema sin publicar.
- `main`: producción. Es el tema que se publica.
- `diseno/fichas-cuenta-y-paginas`: el código fuente (prototipos y generadores).

**No se edita aquí.** El tema sale de `herramientas/construir_tema.py` en la rama de diseño:

```bash
py -3 herramientas/construir_todo.py prototipos
py -3 herramientas/construir_tema.py
```

y se copia el contenido de `tema/` a la raíz de esta rama.

**Cuidado con los cambios del editor de temas.** Cuando alguien cambia textos, fotos o secciones desde el
editor de Shopify, Shopify guarda esos cambios como commits en esta rama (`config/settings_data.json` y
`templates/*.json`, `sections/*-group.json`). Antes de volver a publicar una versión nueva del tema, traiga
esos archivos de la rama para no borrar lo que se cambió en el admin.

Lo que hay que crear en el admin para que todo enlace (colecciones, páginas con su plantilla, blog,
menús y metacampos) está en `herramientas/LEEME.md` y `docs/shopify-modelo-de-contenido.md` de la rama
de diseño.
