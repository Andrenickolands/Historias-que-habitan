// Capturas de página completa de las pantallas de alta fidelidad, en escritorio (1440 px) y celular (390 px, x2).
// Usa Chrome sin interfaz por el protocolo de DevTools; no instala nada.
//   1. Servidor local: python -m http.server 4173 --directory prototipos
//   2. node herramientas/capturas.mjs [http://localhost:4173] [carpeta-de-salida]
// Las páginas se abren con ?captura (sin cookies, WhatsApp ni modal) y con movimiento reducido.
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const BASE = process.argv[2] || 'http://localhost:4173';
const SALIDA = process.argv[3] || 'capturas';
const PUERTO = 9333;
// nombre, ruta, alto máximo en escritorio y en celular (la tienda es larga: basta con las primeras filas)
let PANTALLAS = [
  ['inicio', 'inicio-estructura.html?captura', 99999, 99999],
  ['tienda', 'tienda.html?captura', 3400, 4600],
  ['ficha', 'pieza-jarron-con-relieve.html?captura', 99999, 99999, true],   // true: también la primera pantalla del celular
  ['carrito', 'carrito.html?captura&ejemplo', 99999, 99999],
  ['pago', 'pago.html?captura', 99999, 99999],
];
// Opcional, para revisar otras páginas: node herramientas/capturas.mjs <base> <salida> pieza-x.html,otra.html
if (process.argv[4]) PANTALLAS = process.argv[4].split(',').map(r => [r.replace(/\.html.*$/, ''), r + (r.includes('?') ? '&' : '?') + 'captura', 99999, 99999]);
const VISTAS = [['escritorio', 1440, 900, 1, false], ['celular', 390, 844, 2, true]];

const espera = ms => new Promise(r => setTimeout(r, ms));
mkdirSync(SALIDA, { recursive: true });
const perfil = mkdtempSync(join(tmpdir(), 'hqh-capturas-'));
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PUERTO}`, `--user-data-dir=${perfil}`, '--force-prefers-reduced-motion',
  '--hide-scrollbars', '--no-first-run', '--no-default-browser-check', 'about:blank'], { stdio: 'ignore' });

let lista;
for (let i = 0; i < 50 && !lista; i++) {
  await espera(200);
  try { lista = await (await fetch(`http://127.0.0.1:${PUERTO}/json/list`)).json(); } catch (e) { /* aún arranca */ }
}
const pagina = lista.find(t => t.type === 'page');
const ws = new WebSocket(pagina.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r, { once: true }));
let id = 0;
const pendientes = new Map(), oyentes = [];
ws.addEventListener('message', e => {
  const m = JSON.parse(e.data);
  if (m.id && pendientes.has(m.id)) { pendientes.get(m.id)(m); pendientes.delete(m.id); }
  if (m.method) oyentes.forEach(f => f(m));
});
const cdp = (method, params = {}) => new Promise(r => { const n = ++id; pendientes.set(n, r); ws.send(JSON.stringify({ id: n, method, params })); });
const evento = nombre => new Promise(r => { const f = m => { if (m.method === nombre) { oyentes.splice(oyentes.indexOf(f), 1); r(m); } }; oyentes.push(f); });
const evaluar = async expr => (await cdp('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result?.result?.value;

await cdp('Page.enable');
for (const [vista, ancho, alto, escala, movil] of VISTAS) {
  await cdp('Emulation.setDeviceMetricsOverride', { width: ancho, height: alto, deviceScaleFactor: escala, mobile: movil });
  for (const [nombre, ruta, maxEsc, maxCel, primera] of PANTALLAS) {
    const cargada = evento('Page.loadEventFired');
    await cdp('Page.navigate', { url: `${BASE}/${ruta}` });
    await cargada;
    // Carga todas las fotos (también las diferidas) y vuelve arriba
    await evaluar(`(async () => {
      document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
      const h = document.documentElement.scrollHeight;
      for (let y = 0; y < h; y += innerHeight) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); }
      scrollTo(0, 0);
      await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 8000); })));
      await document.fonts.ready;
      return true;
    })()`);
    await espera(600);
    if (movil && primera) {   // lo que se ve al abrir la página en el teléfono, con la barra fija de compra
      const p = await cdp('Page.captureScreenshot', { format: 'jpeg', quality: 86 });
      writeFileSync(join(SALIDA, `${nombre}-${vista}-pantalla.jpg`), Buffer.from(p.result.data, 'base64'));
      console.log(join(SALIDA, `${nombre}-${vista}-pantalla.jpg`), `${ancho}x${alto}`);
    }
    if (primera) {   // al bajar por la ficha: la barra con el precio y los botones de compra
      await evaluar("document.querySelector('.secciones')?.scrollIntoView({ block: 'start' })");
      await espera(700);
      const b = await cdp('Page.captureScreenshot', { format: 'jpeg', quality: 86 });
      writeFileSync(join(SALIDA, `${nombre}-${vista}-al-bajar.jpg`), Buffer.from(b.result.data, 'base64'));
      console.log(join(SALIDA, `${nombre}-${vista}-al-bajar.jpg`), `${ancho}x${alto}`);
      await evaluar('scrollTo(0, 0)'); await espera(300);
    }
    await evaluar("document.documentElement.classList.add('pagina-completa')");
    const total = await evaluar('document.documentElement.scrollHeight');
    const h = Math.min(total, movil ? maxCel : maxEsc);
    const r = await cdp('Page.captureScreenshot', { format: 'jpeg', quality: 86, captureBeyondViewport: true, clip: { x: 0, y: 0, width: ancho, height: h, scale: 1 } });
    const archivo = join(SALIDA, `${nombre}-${vista}.jpg`);
    writeFileSync(archivo, Buffer.from(r.result.data, 'base64'));
    console.log(archivo, `${ancho}x${h}`, total > h ? `(recortada de ${total})` : '');
  }
}
ws.close();
chrome.kill();
await espera(500);
try { rmSync(perfil, { recursive: true, force: true }); } catch (e) { /* Chrome aún suelta el perfil */ }
