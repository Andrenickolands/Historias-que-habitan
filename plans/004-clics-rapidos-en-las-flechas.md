# 004 — Que dos clics rápidos en una flecha avancen dos fotos (o dos pasos)

- **Estado**: DONE (11/12/2026). Antes del arreglo, en la ficha a 375 px, dos clics rápidos daban «2 / 5» y cuatro, «3 / 5»; en la fila de arcos del inicio, uno y dos clics daban 259 px. Después: «3 / 5», «5 / 5» (siete clics tampoco se pasan), tres → dan «4 / 5», un clic da lo mismo que antes, y la fila da 518 px. Al ejecutarlo se agregaron dos cosas: la meta se olvida al llegar y vence al segundo (por las reseñas que pasan solas), y el salto de la fila sin fin se mide desde donde está la fila (`+=`), así que ahora es siempre una vuelta exacta (±1962 px).
- **Commit**: 8ebbff1
- **Severidad**: MEDIA
- **Categoría**: Interrupción
- **Alcance estimado**: 2 archivos (`herramientas/plantillas/ficha-producto.html`, `herramientas/sitio.py`); unas 25 líneas

## Problema

Cuando una galería se está deslizando, el siguiente clic en la flecha calcula el destino desde la posición **a medio camino**, no desde donde iba a quedar. Si se hace clic dos veces antes de que llegue a la mitad, el segundo clic se pierde: la galería avanza una foto en lugar de dos. Lo mismo pasa con las teclas ← y → en la galería de la ficha.

**Galería de fotos de la ficha.** `herramientas/plantillas/ficha-producto.html:1270-1271`, código actual:

```js
const fotoActual = () => Math.round(fotos.scrollLeft / fotos.clientWidth);
const irA = n => fotos.scrollTo({ left: n * fotos.clientWidth, behavior: modoFoto() });
```

`herramientas/plantillas/ficha-producto.html:1329-1334`, código actual:

```js
$('foto-antes').onclick = () => { if (fotoActual() > 0) irA(fotoActual() - 1); };
$('foto-despues').onclick = () => { if (fotoActual() < total - 1) irA(fotoActual() + 1); };
fotos.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight') { e.preventDefault(); irA(Math.min(total - 1, fotoActual() + 1)); }
  if (e.key === 'ArrowLeft') { e.preventDefault(); irA(Math.max(0, fotoActual() - 1)); }
});
```

Ejemplo: en la foto 1, dos clics en «siguiente» separados por 80 ms. Al segundo clic, `scrollLeft` va por el 30 % del ancho y `Math.round` da 0, así que `irA(1)` repite el mismo destino. Termina en «2 / 5» en lugar de «3 / 5».

**Todas las demás galerías con flechas** (arcos, novedades, reseñas, «combinan con», colecciones). Están en `herramientas/sitio.py:234-246`, dentro de `FLECHAS_JS`. Código actual:

```js
    const ir = dir => {
      const d = paso();
      if (vuelta) {   // en la fila sin fin, antes de llegar a una punta salta a la vuelta idéntica
        const w = vuelta(), max = p.scrollWidth - p.clientWidth;
        if (dir < 0 && p.scrollLeft < d + 1) p.scrollLeft += w;
        else if (dir > 0 && p.scrollLeft + d > max - 1) p.scrollLeft -= w;
      }
      const lista = puestos(p), ahora = p.scrollLeft;
      let destino = cercano(lista, ahora + dir * d);
      if (dir > 0 && destino <= ahora + 1) destino = lista.find(x => x > ahora + 1) ?? destino;
      if (dir < 0 && destino >= ahora - 1) destino = [...lista].reverse().find(x => x < ahora - 1) ?? destino;
      p.scrollTo({ left: destino, behavior: modo() });
    };
```

`ahora = p.scrollLeft` se lee a medio camino. `cercano(lista, ahora + dir * d)` cae en el mismo puesto que ya era el destino, y la guarda `destino <= ahora + 1` no lo corrige porque ese puesto todavía está adelante.

## Objetivo

Cada galería recuerda **a dónde va**. Mientras se desliza, el siguiente clic o tecla cuenta desde ese destino.

- Ese destino se olvida cuando la galería se queda quieta 150 ms (sin eventos `scroll`), o cuando la persona la toma con el dedo o el ratón (`pointerdown`), porque ahí manda ella.
- Con «reducir movimiento» el desplazamiento ya es instantáneo (`behavior: 'auto'`), y cada clic sigue avanzando un paso.
- En la fila sin fin (`data-bucle`), el salto a la vuelta idéntica se calcula desde el destino pendiente, para que dos clics rápidos cerca de la punta no se salgan del borde.

JS objetivo para la ficha, en lugar de `herramientas/plantillas/ficha-producto.html:1270-1271`:

```js
const fotoActual = () => Math.round(fotos.scrollLeft / fotos.clientWidth);
/* A dónde va la galería: mientras se desliza, el siguiente clic o tecla cuenta desde esa foto y no desde la que va
   pasando, así dos clics rápidos avanzan dos fotos. Se olvida cuando la galería se queda quieta 150 ms o la toman con el dedo o el ratón. */
let fotoDestino = null, fotoQuieta = 0;
const fotoBase = () => fotoDestino ?? fotoActual();
const irA = n => { fotoDestino = n; fotos.scrollTo({ left: n * fotos.clientWidth, behavior: modoFoto() }); };
fotos.addEventListener('scroll', () => { clearTimeout(fotoQuieta); fotoQuieta = setTimeout(() => { fotoDestino = null; }, 150); }, { passive: true });
fotos.addEventListener('pointerdown', () => { fotoDestino = null; });
```

JS objetivo para la ficha, en lugar de `herramientas/plantillas/ficha-producto.html:1329-1334`:

```js
$('foto-antes').onclick = () => { const n = fotoBase(); if (n > 0) irA(n - 1); };
$('foto-despues').onclick = () => { const n = fotoBase(); if (n < total - 1) irA(n + 1); };
fotos.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight') { e.preventDefault(); irA(Math.min(total - 1, fotoBase() + 1)); }
  if (e.key === 'ArrowLeft') { e.preventDefault(); irA(Math.max(0, fotoBase() - 1)); }
});
```

JS objetivo para las demás galerías, en lugar de `herramientas/sitio.py:234-246`. Conserva la sangría de cuatro espacios del bloque:

```js
    // A dónde va la fila tras un clic: mientras se desliza, el siguiente clic cuenta desde ahí y no desde donde va pasando,
    // así dos clics rápidos avanzan dos pasos. Se olvida al llegar, cuando la fila se queda quieta 150 ms, cuando la toman
    // con el ratón o el dedo, o al segundo: las reseñas que pasan solas disparan «scroll» sin parar y no deben heredar una meta vieja.
    let meta = null, metaHasta = 0, quietud = 0;
    const olvidar = () => { meta = null; };
    p.addEventListener('scroll', () => {
      if (meta !== null && Math.abs(p.scrollLeft - meta) < 2) meta = null;
      clearTimeout(quietud); quietud = setTimeout(olvidar, 150);
    }, { passive: true });
    p.addEventListener('pointerdown', olvidar, { passive: true });
    const ir = dir => {
      const d = paso();
      let base = meta !== null && performance.now() < metaHasta ? meta : p.scrollLeft;
      if (vuelta) {   // en la fila sin fin, antes de llegar a una punta salta a la vuelta idéntica (desde la meta pendiente, si la hay)
        const w = vuelta(), max = p.scrollWidth - p.clientWidth;
        const salto = dir < 0 && base < d + 1 ? w : dir > 0 && base + d > max - 1 ? -w : 0;
        if (salto) { p.scrollLeft += salto; base += salto; }   // se mueve desde donde está, no desde la meta: la vuelta es idéntica y el salto no se ve
      }
      const lista = puestos(p), ahora = base;
      let destino = cercano(lista, ahora + dir * d);
      if (dir > 0 && destino <= ahora + 1) destino = lista.find(x => x > ahora + 1) ?? destino;
      if (dir < 0 && destino >= ahora - 1) destino = [...lista].reverse().find(x => x < ahora - 1) ?? destino;
      meta = destino; metaHasta = performance.now() + 1000;
      p.scrollTo({ left: destino, behavior: modo() });
    };
```

**Por qué «al llegar» y «al segundo»** (agregado al ejecutar el plan, 11/12/2026): las reseñas pasan solas (`pasaSolo`, 28 px/s) y se pausan solo mientras el cursor, el foco o el dedo están encima. Si alguien hace clic en una flecha y retira el ratón enseguida, la fila vuelve a pasar sola y dispara `scroll` en cada cuadro. Entonces el temporizador de 150 ms nunca se cumple, y un clic medio minuto después contaría desde una meta vieja: la fila saltaría hacia atrás. Olvidar la meta al llegar y darle un segundo de vida lo evita, y un deslizamiento suave no dura más que eso.

Sin destino pendiente (`meta === null`), el resultado es idéntico al de hoy: `base` es `p.scrollLeft`, y `p.scrollLeft += salto` es el `p.scrollLeft += w` o `-= w` de antes.

**Corrección al ejecutarlo (11/12/2026):** la primera versión decía `p.scrollLeft = base + salto`. Con una meta pendiente y la fila todavía en camino, eso la ponía en la meta y no donde iba, y en la fila de reseñas se medían saltos de 1368 y 1603 px en lugar de ±1962 px (una vuelta exacta, que no se ve). Con `+=` el salto es siempre una vuelta exacta.

## Convenciones del repositorio

- Los nombres de variables y los comentarios van en español; los comentarios dicen el porqué. Ejemplo para imitar: los comentarios del mismo bloque en `herramientas/sitio.py:86-95` y `:236`.
- Los oyentes de `scroll` se registran con `{ passive: true }`, como en `herramientas/sitio.py:250` y `herramientas/plantillas/ficha-producto.html:1273-1276`.
- La plantilla de fichas **se edita a mano**: está fuera de los marcadores `sitio-js`, así que la construcción no la pisa. `FLECHAS_JS` vive en `herramientas/sitio.py`, y su copia dentro de la plantilla, entre `<!-- sitio-js:ini -->` y `<!-- sitio-js:fin -->`, se reescribe sola al reconstruir.

## Pasos

1. **`herramientas/plantillas/ficha-producto.html:1270-1271`**: reemplaza esas dos líneas por el primer bloque de JS objetivo de la ficha.
2. **`herramientas/plantillas/ficha-producto.html`**: reemplaza las seis líneas que empiezan con `$('foto-antes').onclick = () => { if (fotoActual() > 0)` (las 1329-1334 antes del paso 1) por el segundo bloque de JS objetivo de la ficha. Ubícalas por su texto, porque el paso 1 corre los números.
3. **`herramientas/sitio.py:234-246`**: reemplaza el bloque `const ir = dir => { … };` citado en el Problema por el JS objetivo de las demás galerías. Las dos líneas siguientes quedan iguales: los clics (`[[antes, -1], [despues, 1]].forEach(…)`) y el oyente de `scroll` que llama a `estado`.
4. Reconstruye: `py -3 herramientas/construir_todo.py prototipos`.

## Límites

- **No cambies**:
  - `fotoActual()` ni su uso en `marcarFoto` y en «Ampliar».
  - El arrastre con ratón (`arrastrar`).
  - El avance solo de las reseñas (`pasaSolo`).
  - La función `alTerminar`.
- **No cambies** el comportamiento con un solo clic: el destino debe ser el mismo de hoy.
- **No edites** `prototipos/` ni la copia sincronizada de `FLECHAS_JS` en la plantilla.
- Si el código no coincide con lo citado, **detente y avisa**.

## Verificación

- **Mecánica**: la construcción no da errores y la consola del navegador no muestra errores en `ficha-producto.html` ni en `inicio.html`.
- **Pestaña al frente**: estas pruebas deben correr en una pestaña **al frente**. Una pestaña de fondo congela el desplazamiento suave y da resultados falsos.
- **Al ojo, ficha a 375 px** (modo dispositivo), en http://localhost:4173/ficha-producto.html:
  - Desde la foto 1, haz doble clic rápido en la flecha «siguiente»: termina en «3 / 5».
  - Cuatro clics rápidos: termina en «5 / 5», sin pasarse ni rebotar.
  - Con el foco en la galería, tres veces → rápido: termina en «4 / 5».
  - Con script en la consola: `const b = document.getElementById('foto-despues'); b.click(); setTimeout(() => b.click(), 80); setTimeout(() => console.log(document.getElementById('cuenta-ver').textContent), 1200);` imprime `3 / 5`. Antes del arreglo imprime `2 / 5`.
- **Al ojo, galería del inicio a 375 px**, en http://localhost:4173/inicio.html, fila de arcos con foto (`#pista-motivos`):
  - Anota `p.scrollLeft` tras **un** clic en «siguiente» desde el inicio de la fila.
  - Vuelve a 0 y haz **dos** clics separados por 80 ms. El resultado es el segundo puesto, mayor que el primero, no el mismo.
  - Script: `const p = document.getElementById('pista-motivos'), s = document.querySelector('.flechas[data-pista="pista-motivos"] button.flecha[data-dir="1"]'); p.scrollLeft = 0; setTimeout(() => { s.click(); setTimeout(() => s.click(), 80); setTimeout(() => console.log(p.scrollLeft), 1200); }, 300);`
- **Fila sin fin**: en la fila de reseñas del inicio (`data-bucle`), cinco clics rápidos hacia un lado. La fila nunca queda pegada al borde ni da un salto visible hacia atrás.
- **Un solo clic**: avanza exactamente lo mismo que antes, en la ficha y en las filas.
- **Movimiento reducido** (Rendering → `prefers-reduced-motion: reduce`): cada clic salta un paso al instante, y dos clics avanzan dos pasos.
- **Listo cuando**: ningún clic ni tecla se pierde por hacerse mientras la galería se desliza, y un clic solo se comporta igual que hoy.
