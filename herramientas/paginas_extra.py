# Páginas adicionales. Se ejecuta dentro de construir_paginas.py: usa pagina(), tarjeta(), CSS_CAT, dest, io y EXTRA.

CSS_DOC = CSS_CAT + r'''
.doc{max-width:68ch;padding-bottom:var(--s5)}
.doc h2{font-size:1.75rem;line-height:1.2;margin:var(--s6) 0 var(--s3)}
.doc h3{font-size:1.375rem;line-height:1.25;margin:var(--s5) 0 var(--s2)}
.doc p{margin-bottom:var(--s3)}
.doc ul,.doc ol{padding-left:var(--s5);margin:0 0 var(--s4)}
.doc li{margin-bottom:var(--s2)}
.firma{font-size:.875rem;color:var(--cafe-humo);margin-top:var(--s2)}
.frase{font:italic 500 1.5rem/1.25 var(--titulo);margin:var(--s5) 0;padding:var(--s4) 0;border-top:1px solid var(--perla);border-bottom:1px solid var(--perla);max-width:30ch}
.caja{background:var(--suave);border-radius:6px;padding:var(--s5);margin:var(--s5) 0;max-width:68ch}
.caja>:last-child{margin-bottom:0}
.caja.bien{background:#E6EEE7;color:#3F6B4E}
.campo{margin-bottom:var(--s5);max-width:480px}
.campo label,.grupo legend{display:block;font-weight:500;margin-bottom:var(--s1);padding:0}
.campo input,.campo select,.campo textarea{width:100%;min-height:48px;padding:var(--s3) var(--s4);font:inherit;color:var(--tinta);background:#fff;border:1px solid var(--cafe-humo);border-radius:2px}
.campo textarea{min-height:120px;resize:vertical}
.campo input[type=file]{padding:var(--s2)}
.campo [aria-invalid=true]{border-color:var(--error);box-shadow:inset 0 0 0 1px var(--error)}
.ayuda-campo{display:block;color:var(--cafe-humo);font-size:.875rem;margin-bottom:var(--s2)}
.error{color:var(--error);background:var(--error-fondo);padding:var(--s2) var(--s3);margin:var(--s2) 0 0;border-radius:2px;font-size:.9375rem}
.error:empty{display:none}
fieldset.grupo{border:0;padding:0;margin:0 0 var(--s5);min-width:0}
.pasos-lista{counter-reset:paso;list-style:none;padding:0;margin:var(--s4) 0 var(--s5);max-width:68ch}
.pasos-lista li{counter-increment:paso;display:grid;grid-template-columns:36px 1fr;gap:var(--s3);padding:var(--s4) 0;border-top:1px solid var(--perla);margin:0}
.pasos-lista li::before{content:counter(paso);width:36px;height:36px;border:1px solid var(--tinta);border-radius:50%;display:grid;place-content:center;font-variant-numeric:tabular-nums}
.pasos-lista strong{display:block;font-weight:500}
.ruta{list-style:none;padding:0;margin:var(--s4) 0}
.ruta li{display:grid;grid-template-columns:28px 1fr;gap:var(--s3);padding-bottom:var(--s4);position:relative;margin:0}
.ruta li::before{content:"";width:18px;height:18px;margin:3px 5px 0;border-radius:50%;border:1.5px solid var(--cafe-humo);background:var(--hueso);position:relative;z-index:1}
.ruta li.hecho::before{background:var(--tinta);border-color:var(--tinta)}
.ruta li+li::after{content:"";position:absolute;left:13.5px;top:-100%;bottom:calc(100% - 4px);width:1.5px;background:var(--cafe-humo);height:100%}
.ruta strong{display:block;font-weight:500}
.ruta span{color:var(--cafe-humo);font-size:.9375rem}
.banda-col{background:var(--borgona);color:var(--hueso);margin:0 calc(var(--s4) * -1);padding:var(--s6) var(--s4)}
.banda-col h1{font-size:2.5rem;line-height:1.05;color:var(--champagne)}
.banda-col p{margin-top:var(--s3);max-width:52ch}
.banda-col .pendiente{margin-top:var(--s2)}
/* Colecciones (índice, 14/12/2026): cada colección es un cuarto de la casa. Su foto grande, el nombre en Cormorant a escala de
   capítulo, el texto, sus piezas con foto y el botón. Sin movimiento con el scroll (DESIGN §9): solo la foto se acerca 3 % al
   pasar el cursor. --zoom y --foco encuadran las fotos de ejemplo; en Shopify la foto llega encuadrada, con su punto focal. */
.col-intro h1{font-size:clamp(2.5rem,1.5rem + 4vw,4.5rem);line-height:1.02;letter-spacing:-.01em;text-wrap:balance}
.col-intro p{max-width:46ch;font-size:1.0625rem}
.salas{list-style:none;margin:var(--s7) 0 0;padding:0;display:grid;gap:var(--s8)}
.sala{display:grid;gap:var(--s5)}
.sala-foto{position:relative;display:block;aspect-ratio:4/3;overflow:hidden;border-radius:2px;background:var(--suave)}
.sala-foto img{display:block;width:100%;height:100%;object-fit:cover;transform:scale(var(--zoom,1));transform-origin:var(--foco,50% 50%);transition:transform 500ms cubic-bezier(.23,1,.32,1)}
.sala h2{margin:0;font-size:clamp(2rem,1.4rem + 2vw,2.75rem);line-height:1.05;text-wrap:balance}
.sala-texto>p{margin:var(--s3) 0 0;max-width:40ch;font-size:1.0625rem;color:var(--cafe-humo)}
.sala-piezas{list-style:none;margin:var(--s5) 0 0;padding:0;display:grid;gap:var(--s2)}
.sala-piezas a{display:grid;grid-template-columns:64px minmax(0,1fr);align-items:center;gap:var(--s3);min-height:64px;color:var(--tinta);text-decoration:none}
.sala-piezas img{position:static;display:block;width:64px;height:64px;object-fit:cover;border-radius:2px;background:var(--suave)}
.sala-piezas span{font-size:.9375rem;line-height:1.3}
.sala-piezas small{display:block;font-size:.9375rem;color:var(--cafe-humo)}
.sala-piezas a:hover span span,.sala-piezas a:focus-visible span span{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
.sala .boton{margin-top:var(--s5)}
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){.sala-foto:hover img,.sala:has(.boton:hover) .sala-foto img{transform:scale(calc(var(--zoom,1) * 1.03))}}
@media (prefers-reduced-motion:reduce){.sala-foto img{transition:none}}
@media (min-width:960px){
  .salas{margin-top:var(--s8);gap:calc(var(--s8) * 1.5)}
  .sala{grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:var(--s7);align-items:center}
  .sala:nth-child(even){grid-template-columns:minmax(0,5fr) minmax(0,7fr)}
  .sala:nth-child(even) .sala-foto{order:2}
}
.guias{list-style:none;margin:0;padding:0;border-top:1px solid var(--tinta);max-width:800px}
.guias li{border-bottom:1px solid var(--perla)}
.guias a{display:block;padding:var(--s4) 0;text-decoration:none}
.guias h2,.guias h3{font-size:1.5rem;line-height:1.2;margin:0}
.guias a:hover :is(h2,h3){text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
.guias p{font-size:.875rem;color:var(--cafe-humo);margin-top:var(--s1)}
.tipo{display:inline-block;font-size:.8125rem;border:1px solid var(--cafe-humo);border-radius:999px;padding:1px var(--s2);margin-bottom:var(--s2)}
.buscador{display:flex;gap:var(--s2);max-width:640px;margin-top:var(--s4)}
.buscador input{flex:1;min-width:0;min-height:52px;padding:0 var(--s4);font:inherit;font-size:1.125rem;color:var(--tinta);background:#fff;border:1px solid var(--cafe-humo);border-radius:2px}
.sugerencias{list-style:none;margin:var(--s2) 0 0;padding:0;max-width:640px;border:1px solid var(--perla);border-radius:6px;background:#fff}
.sugerencias:empty{display:none}
.sugerencias a{display:flex;justify-content:space-between;gap:var(--s3);min-height:48px;align-items:center;padding:0 var(--s4);text-decoration:none;border-top:1px solid var(--perla)}
.sugerencias li:first-child a{border-top:0}
.sugerencias a:hover{background:var(--suave)}
.sugerencias span:last-child{color:var(--cafe-humo);font-size:.875rem}
.resultados{list-style:none;margin:var(--s4) 0 0;padding:0;border-top:1px solid var(--tinta);max-width:800px}
.resultados a{display:grid;grid-template-columns:1fr auto;gap:var(--s1) var(--s4);padding:var(--s4) 0;border-bottom:1px solid var(--perla);text-decoration:none}
.resultados strong{font:600 1.25rem/1.2 var(--titulo)}
.resultados span{font-size:.875rem;color:var(--cafe-humo)}
.resultados b{font-weight:500;font-variant-numeric:tabular-nums}
.carro{list-style:none;margin:0;padding:0;border-top:1px solid var(--tinta);max-width:800px}
.carro li{display:grid;grid-template-columns:64px 1fr auto;grid-template-areas:"foto info quitar" "foto pie pie";gap:var(--s1) var(--s3);padding:var(--s4) 0;border-bottom:1px solid var(--perla);transition:opacity 200ms var(--curva)}
.carro li.sale{opacity:0}
.carro .mini{grid-area:foto;aspect-ratio:4/5;background:var(--perla)}
.carro .info{grid-area:info;min-width:0}
.carro .info strong{display:block;font-weight:500}
.carro .info span{font-size:.875rem;color:var(--cafe-humo)}
.carro [data-quitar]{grid-area:quitar;color:var(--cafe-humo)}
.carro .pie-linea{grid-area:pie;display:flex;align-items:center;justify-content:space-between;gap:var(--s3)}
.paso-cant{display:inline-flex;align-items:center;border:1px solid var(--cafe-humo);border-radius:2px}
.paso-cant button{width:44px;height:44px;display:grid;place-content:center;background:none;border:0;color:var(--tinta);cursor:pointer}
.paso-cant button:hover{background:var(--suave)}
.paso-cant button:disabled{color:var(--piedra);cursor:default;background:none}
.paso-cant span{min-width:28px;text-align:center}
.carro b{font-weight:500;font-variant-numeric:tabular-nums}
.resumen-carro{max-width:800px;display:grid;gap:var(--s3);padding-top:var(--s4)}
.resumen-carro .fila{display:flex;justify-content:space-between;align-items:baseline;gap:var(--s3)}
.resumen-carro .fila strong{font-weight:500;font-size:1.375rem;font-variant-numeric:tabular-nums}
/* Ir a pagar (11/12/2026): grande y, en celular y tableta, fijo abajo al alcance del pulgar mientras se recorre el carrito; al final queda en su sitio */
.ir-pagar{max-width:800px;margin-top:var(--s5)}
.ir-pagar .boton{min-width:18rem;min-height:56px;font-size:1.0625rem}
.tras-pagar{max-width:800px;margin-top:var(--s2)}
.seguir{margin-top:var(--s3)}
@media (max-width:959px){
  .ir-pagar{position:sticky;bottom:0;z-index:5;max-width:none;margin-inline:calc(-1 * var(--s4));padding:var(--s3) var(--s4) calc(var(--s3) + env(safe-area-inset-bottom));background:var(--hueso);border-top:1px solid var(--perla)}
  .ir-pagar .boton{display:flex;width:100%;min-width:0}
}
.gratis progress{display:block;width:100%;height:10px;appearance:none;-webkit-appearance:none;border:1px solid var(--cafe-humo);border-radius:5px;background:var(--hueso);overflow:hidden;margin-top:var(--s2)}
.gratis progress::-webkit-progress-bar{background:var(--hueso)}
.gratis progress::-webkit-progress-value{background:var(--tinta)}
.gratis progress::-moz-progress-bar{background:var(--tinta)}
.casilla{display:flex;align-items:flex-start;gap:var(--s3);min-height:44px;cursor:pointer}
@media (min-width:640px){.banda-col{margin:0;padding:var(--s7) var(--s6)}.banda-col h1{font-size:3.25rem}}
'''

# ---------------------------------------------------------------- Páginas con vida (15/12/2026)
# El negocio pidió darles vida a Nosotros, Historias y Cambios y garantía («Arreglemos esta página imagenes o algo, demoles vida,
# al igual que la página de historias», «Cambios y garantía también es muy plana») y que en Pieza rota se vea que hay que enviar
# la foto de la pieza y la de la caja. Después, «por mayor y envios esta plano» y «cambiemos esa imagen que esta muy repetitiva en
# cambios y garantia» (15/12/2026): Envíos y Por mayor siguen el mismo patrón, cada página con su foto. Las fotos salen de herramientas/fotos.py (de ejemplo mientras no lleguen las del negocio);
# en Shopify cada una es la imagen de su sección (docs/shopify-modelo-de-contenido.md). Sin movimiento con el scroll (DESIGN §9):
# solo la foto de un enlace se acerca 3 % al pasar el cursor, como en las tarjetas.
import fotos  # noqa: E402


def icono_doc(trazo):
    return '<svg class="icono" viewBox="0 0 24 24" aria-hidden="true" focusable="false">%s</svg>' % trazo


def foto_marco(clave, alt='', clase='', sizes='(min-width: 960px) 50vw, 100vw', carga='lazy'):
    extra = ' fetchpriority="high"' if carga == 'eager' else ''
    return '<span class="marco%s">%s</span>' % (' ' + clase if clase else '',
                                                  fotos.img(clave, alt, escena=True, sizes=sizes, carga=carga, extra=extra))


I_VOLVER = icono_doc('<path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>')
I_CAMBIO = icono_doc('<path d="M4 8h14"/><path d="m14 4 4 4-4 4"/><path d="M20 16H6"/><path d="m10 12-4 4 4 4"/>')
I_GARANTIA = icono_doc('<path d="M12 3.5 5 6v5.5c0 4.2 2.9 7.6 7 9 4.1-1.4 7-4.8 7-9V6l-7-2.5Z"/><path d="m9 12 2 2 4-4"/>')
I_ROTA = icono_doc('<path d="M9 3.5h6"/><path d="M10 3.5v2.4C7.4 7.1 6 9.4 6 12.4c0 3.3 1.3 5.9 3 8.1h6c1.7-2.2 3-4.8 3-8.1 0-3-1.4-5.3-4-6.5V3.5"/>'
                   '<path d="m12.6 8.5-1.9 3.2 2.3 1.6-1.7 3.2"/>')
I_SIGUE = icono_doc('<path d="m9.5 6 6 6-6 6"/>')
I_LINEA = icono_doc('<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 17.5h2"/>')
I_CHARLA = icono_doc('<path d="M12 4a8 8 0 0 0-6.9 12.05L4 20l4.05-1.07A8 8 0 1 0 12 4Z"/>')
I_REGALO = icono_doc('<rect x="4" y="9" width="16" height="11" rx="1"/><path d="M3 9h18M12 9v11"/>'
                     '<path d="M12 9c-1.5-3.5-5.5-4-5.5-1.5C6.5 9 12 9 12 9Zm0 0c1.5-3.5 5.5-4 5.5-1.5C17.5 9 12 9 12 9Z"/>')
I_TIENDA = icono_doc('<path d="M4 9.5 5.5 4h13L20 9.5"/><path d="M4 9.5c0 1.4 1.1 2.5 2.7 2.5s2.6-1.1 2.6-2.5c0 1.4 1.2 2.5 2.7 2.5s2.7-1.1 2.7-2.5c0 1.4 1.1 2.5 2.6 2.5S20 10.9 20 9.5"/>'
                     '<path d="M5.5 12v8h13v-8"/><path d="M10 20v-4.5h4V20"/>')
I_FLOR = icono_doc('<path d="M12 21v-8"/><path d="M7 4.5c0 4 2 7 5 8.5 3-1.5 5-4.5 5-8.5l-2.5 2L12 3.5 9.5 6.5Z"/><path d="M12 17.5c-2.6 0-4.4-1.3-5-3.5 2.6 0 4.4 1.3 5 3.5Z"/>')
I_COPA = icono_doc('<path d="M8 3h8l-.6 5.2a3.4 3.4 0 0 1-6.8 0Z"/><path d="M12 11.4V20M8.5 20.5h7"/>')
I_CAMA = icono_doc('<path d="M3 19V6M3 15h18v4M21 15v-3a3 3 0 0 0-3-3h-7v6"/><circle cx="7" cy="11.5" r="2"/>')
I_PLATO = icono_doc('<circle cx="13.5" cy="12" r="5"/><path d="M4 4v5a1.5 1.5 0 0 0 1.5 1.5V20M7 4v5"/><path d="M21 4c-1.3 1-1.8 3-1.8 5.5H21V20"/>')
I_CAMION = icono_doc('<path d="M3 6.5h11v9H3z"/><path d="M14 9.5h3.5l3 3v3H14"/><circle cx="7" cy="17.8" r="1.8"/><circle cx="17" cy="17.8" r="1.8"/>')

# Dibujos de las fotos que se piden en Pieza rota (64 × 64, trazo de 1,5 como los íconos)
D_PIEZA = ('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M24 10h16"/>'
           '<path d="M27 10v7c-7 3-11 9-11 17 0 8 2 14 6 20h20c4-6 6-12 6-20 0-8-4-14-11-17v-7"/>'
           '<path d="m34 21-4 7 5 5-4 8 3 5"/><path d="M8 54h10M46 54h10"/><path d="m48.5 50.5 4.5-2.5 2.5 3.8-4.2 2.2Z"/></svg>')
D_CAJA = ('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M10 22 32 12l22 10v24L32 56 10 46Z"/>'
          '<path d="m10 22 22 10 22-10M32 32v24"/><path d="m21 17 22 10v8"/><path d="m15 33 9 4v6l-9-4Z"/></svg>')
D_PAPEL = ('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M14 14c6-4 12 4 18 0s12 4 18 0v36c-6 4-12-4-18 0s-12-4-18 0Z"/>'
           '<path d="m22 22 6 8-4 10M40 20l-3 10 6 8"/></svg>')
D_PROTEGE = ('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect x="10" y="16" width="44" height="32" rx="4"/>'
             '<circle cx="21" cy="26" r="3.5"/><circle cx="32" cy="26" r="3.5"/><circle cx="43" cy="26" r="3.5"/>'
             '<circle cx="21" cy="38" r="3.5"/><circle cx="32" cy="38" r="3.5"/><circle cx="43" cy="38" r="3.5"/></svg>')
D_OTRA = ('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect x="9" y="20" width="46" height="31" rx="3"/>'
          '<path d="m24 20 3-5h10l3 5"/><circle cx="32" cy="35.5" r="8.5"/><path d="M47 27h2"/></svg>')

CSS_DOC += r'''
/* Páginas con vida (15/12/2026): Nosotros, Historias, Cambios y garantía y Pieza rota. Fotos en su marco, títulos de capítulo en
   Cormorant y bloques de papel suave; sin etiquetas sobre los títulos y sin movimiento con el scroll. */
.marco{position:relative;display:block;overflow:hidden;border-radius:2px;background:var(--suave)}
.marco .foto-img{transition:transform 500ms cubic-bezier(.23,1,.32,1)}
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){a:hover .marco .foto-img{transform:scale(1.03)}}
@media (prefers-reduced-motion:reduce){.marco .foto-img{transition:none}}
h1.capitulo{font-size:clamp(2.5rem,1.5rem + 4vw,4.5rem);line-height:1.02;letter-spacing:-.01em}
.titulo-sec{font-size:clamp(2rem,1.4rem + 2vw,2.75rem);line-height:1.05}
p.bajada{margin-top:var(--s4);max-width:48ch;font-size:1.0625rem}
/* Nosotros */
.nos-portada,.portada-doc{display:grid;gap:var(--s6);margin-top:var(--s4)}
.nos-frase{margin-top:var(--s4);max-width:20ch;font:italic 500 clamp(1.625rem,1.2rem + 1.6vw,2.25rem)/1.2 var(--titulo);text-wrap:balance}
.nos-portada .marco,.portada-doc .marco{aspect-ratio:4/3}
.nos-h,.nos-elegir{display:grid;gap:var(--s6);margin-top:var(--s8);align-items:center}
.nos-h p,.nos-elegir p{margin-top:var(--s3);max-width:52ch;font-size:1.0625rem}
.arco-ventana{width:min(100%,360px);aspect-ratio:3/4;justify-self:center;border-radius:50% 50% 2px 2px/37.5% 37.5% 2px 2px}
.nos-elegir .marco{aspect-ratio:16/10}
.nos-elegir h3{margin-top:var(--s6);font-size:1.5rem;line-height:1.2}
.nos-lista{list-style:none;margin:var(--s4) 0 0;padding:0;border-top:1px solid var(--tinta);max-width:52ch}
.nos-lista li{margin:0;padding:var(--s4) 0;border-bottom:1px solid var(--perla);font-size:1.0625rem}
.nos-niveles{margin:var(--s8) calc(var(--s4) * -1) 0;padding:var(--s7) var(--s4);background:var(--suave)}
.nos-niveles>p{margin-top:var(--s3);max-width:56ch;font-size:1.0625rem}
.nos-niveles ol{list-style:none;margin:var(--s6) 0 0;padding:0;display:grid}
.nos-niveles li{margin:0;padding:var(--s5) 0;border-top:1px solid var(--tinta)}
.nos-niveles b{display:block;font:italic 500 clamp(2rem,1.5rem + 1.6vw,2.75rem)/1.05 var(--titulo)}
.nos-niveles li p{margin-top:var(--s2);max-width:34ch;font-size:1.0625rem;color:var(--cafe-humo)}
.nos-donde{margin-top:var(--s8);padding-bottom:var(--s5)}
.datos{list-style:none;margin:var(--s5) 0 0;padding:0;display:grid;gap:var(--s4)}
.datos li{margin:0;display:flex;align-items:center;gap:var(--s3);font-size:1.0625rem}
.datos .icono,.atajos-ayuda .icono:first-child{flex:none;width:44px;height:44px;padding:10px;border-radius:50%;background:var(--suave);color:#A8823E}
.nos-donde .boton{margin-top:var(--s6)}
/* Historias: la guía destacada arriba y las demás debajo (como el listado del blog de Shopify) */
.guias-fotos{list-style:none;margin:var(--s7) 0 0;padding:0;display:grid;gap:var(--s7)}
.guias-fotos li{margin:0}
.guias-fotos a{display:grid;gap:var(--s4);color:var(--tinta);text-decoration:none}
.guias-fotos .marco{aspect-ratio:4/3}
.guias-fotos h2{font-size:1.625rem;line-height:1.15}
.guias-fotos .destacada h2{font-size:clamp(2rem,1.4rem + 2vw,2.75rem);line-height:1.05}
.guias-fotos a:hover h2,.guias-fotos a:focus-visible h2{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
.guia-meta{display:block;margin-top:var(--s2);font-size:.9375rem;color:var(--cafe-humo)}
.guia-leer{display:inline-flex;align-items:center;min-height:44px;margin-top:var(--s2);font-weight:500;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
.guia-portada{aspect-ratio:16/9;margin-top:var(--s5)}
/* Cambios y garantía */
.doc .atajos-ayuda,.doc .pasos-lista{padding-left:0}
.atajos-ayuda{list-style:none;margin:var(--s4) 0 var(--s6);padding:0;display:grid;gap:var(--s2)}
.atajos-ayuda li{margin:0}
.atajos-ayuda a{display:flex;align-items:center;gap:var(--s3);min-height:76px;padding:var(--s3) var(--s4);background:var(--suave);border-radius:2px;color:var(--tinta);text-decoration:none;transition:background-color var(--dur) ease}
.atajos-ayuda .icono:first-child{background:var(--hueso)}
.atajos-ayuda a>span{flex:1;min-width:0}
.atajos-ayuda strong{display:block;font-weight:500;font-size:1.0625rem}
.atajos-ayuda a>span>span{display:block;font-size:.9375rem;color:var(--cafe-humo)}
.atajos-ayuda .icono:last-child{flex:none;width:20px;height:20px}
.atajos-ayuda a:hover{background:var(--oatmeal)}
.atajos-ayuda a:hover strong{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
.doc h2[id]{scroll-margin-top:96px}
.rota-bloque{display:grid;gap:var(--s5);margin:var(--s6) 0;padding:var(--s5);background:var(--suave);border-radius:2px}
.rota-bloque .marco{aspect-ratio:4/3;background:var(--hueso)}
.rota-bloque{max-width:68ch}
.rota-bloque h2{margin:0;font-size:1.75rem;line-height:1.2}
.rota-bloque p{margin:var(--s3) 0 var(--s4)}
/* Pieza rota: las dos fotos que se piden, cada una con su dibujo; al elegirla, se ve la foto en su lugar */
.fotos-caso{max-width:640px}
.fotos-caso legend{font-weight:500}
.tomas{display:grid;gap:var(--s3);margin-top:var(--s3)}
.toma{position:relative;display:grid;grid-template-columns:88px minmax(0,1fr);align-items:center;gap:var(--s4);min-height:112px;padding:var(--s3);background:#fff;border:1.5px dashed var(--cafe-humo);border-radius:2px;cursor:pointer;transition:border-color var(--dur) ease,background-color var(--dur) ease}
.toma:hover,.toma.encima{border-color:var(--tinta);background:var(--suave)}
.toma:has(input:focus-visible){outline:2px solid var(--tinta);outline-offset:3px}
.toma-ver{position:relative;display:grid;place-items:center;width:88px;height:88px;border-radius:2px;background:var(--suave);overflow:hidden}
.toma-ver svg{width:60px;height:60px;fill:none;stroke:var(--tinta);stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.toma-ver img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.toma-txt{display:grid;gap:2px;justify-items:start}
.toma-txt strong{font-weight:500;font-size:1.0625rem}
.toma-txt span{font-size:.9375rem;color:var(--cafe-humo)}
.toma-txt .toma-accion{margin-top:var(--s1);color:var(--tinta);font-weight:500;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
.toma.lista{border-style:solid;border-color:#3F6B4E;background:#E6EEE7}
.toma.lista .toma-accion{color:#3F6B4E}
.toma.otra{min-height:76px;grid-template-columns:56px minmax(0,1fr);border-width:1px}   /* opcional: trazo más fino, mismo color (antes --piedra, 2,1 : 1 sobre blanco; corregido el 15/12/2026) */
.toma.otra .toma-ver{width:56px;height:56px}
.toma.otra .toma-ver svg{width:40px;height:40px}
.listo-fotos{margin-top:var(--s3)}
@media (min-width:640px){
  .nos-niveles,.rota-bloque{margin-inline:0;border-radius:2px}
  .nos-niveles{padding:var(--s7) var(--s6)}
  .guias-fotos li:not(.destacada) a{grid-template-columns:minmax(0,2fr) minmax(0,3fr);align-items:center;gap:var(--s5)}
  .atajos-ayuda{grid-template-columns:repeat(2,minmax(0,1fr))}
  .rota-bloque{grid-template-columns:minmax(0,2fr) minmax(0,3fr);align-items:center}
  .tomas{grid-template-columns:repeat(2,minmax(0,1fr))}
  .toma:not(.otra){grid-template-columns:1fr;justify-items:center;text-align:center;padding:var(--s5) var(--s4)}
  .toma:not(.otra) .toma-ver{width:120px;height:120px}
  .toma:not(.otra) .toma-ver svg{width:76px;height:76px}
  .toma:not(.otra) .toma-txt{justify-items:center}
  .toma.otra{grid-column:1/-1}
}
@media (min-width:960px){
  .nos-portada,.portada-doc{grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:var(--s7);align-items:center;margin-top:var(--s5)}
  .nos-h{grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:var(--s8)}
  .nos-h .marco{order:-1}
  .nos-elegir{grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:var(--s7)}
  .nos-niveles{padding:var(--s8) var(--s7)}
  .nos-niveles ol{grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s6)}
  .datos{grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s5)}
  .guias-fotos{grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s8) var(--s6)}
  .guias-fotos .destacada{grid-column:1/-1}
  .guias-fotos .destacada a{grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:var(--s7);align-items:center}
  .guias-fotos .destacada .marco{aspect-ratio:3/2}
  .guias-fotos li:not(.destacada) a{grid-template-columns:1fr;align-items:start;gap:var(--s4)}
}
/* Envíos y Por mayor (15/12/2026): portada con foto, tarjetas de papel suave y dibujos del embalaje */
.portada-doc .boton{margin-top:var(--s5)}
.portada-doc .firma{margin-top:var(--s3)}
.seccion-doc{max-width:68ch;margin-top:var(--s8)}
.seccion-doc.ancha{max-width:none}
.seccion-doc>p{margin-top:var(--s3);max-width:60ch;font-size:1.0625rem}
.tarjetas-doc{display:grid;gap:var(--s3);margin-top:var(--s7)}
.tarjeta-doc{padding:var(--s5);background:var(--suave);border-radius:2px}
.tarjeta-doc .icono,.mayor-para .icono{display:block;width:44px;height:44px;padding:10px;border-radius:50%;background:var(--hueso);color:#A8823E}
.tarjeta-doc h2{margin-top:var(--s3);font-size:1.5rem;line-height:1.2}
.tarjeta-doc p{margin-top:var(--s2);font-size:1.0625rem}
.tarjeta-doc .enlace{display:inline-flex;align-items:center;min-height:44px}
.empaque{list-style:none;margin:var(--s5) 0 0;padding:0;display:grid;gap:var(--s3)}
.empaque li{margin:0;display:flex;align-items:center;gap:var(--s4)}
.empaque .dibujo{flex:none;display:grid;place-items:center;width:88px;height:88px;border-radius:2px;background:var(--suave)}
.empaque svg,.rota-dibujos svg{width:56px;height:56px;fill:none;stroke:var(--tinta);stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.empaque strong{font-weight:500;font-size:1.0625rem}
.rota-dibujos{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s3)}
.rota-dibujos span{display:grid;justify-items:center;gap:var(--s2);padding:var(--s4) var(--s3);background:var(--hueso);border:1.5px dashed var(--cafe-humo);border-radius:2px;font-weight:500}
.mayor-para{list-style:none;margin:var(--s5) 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s2)}
.mayor-para li{margin:0;display:flex;align-items:center;gap:var(--s3);min-height:76px;padding:var(--s3);background:var(--suave);border-radius:2px;line-height:1.3}
.mayor-para .icono{flex:none}
.banda-suave{margin:var(--s8) calc(var(--s4) * -1) 0;padding:var(--s6) var(--s4);background:var(--suave)}
.banda-suave p{margin-top:var(--s3);max-width:60ch;font-size:1.0625rem}
.seccion-doc .faq:first-of-type{margin-top:var(--s4)}
.seccion-doc+.rota-bloque{margin-top:var(--s8)}
/* Derecho de retracto (15/12/2026): plazo y procedimiento a la vista, como pide la Ley 1480, art. 50 c) */
.retracto-datos{margin:var(--s4) 0;padding:0;max-width:68ch;border-top:1px solid var(--perla)}
.retracto-datos div{display:grid;gap:var(--s1);padding:var(--s4) 0;border-bottom:1px solid var(--perla)}
.retracto-datos dt{font-weight:500}
.retracto-datos dd{margin:0}
@media (min-width:640px){.retracto-datos div{grid-template-columns:11rem minmax(0,1fr);gap:var(--s4)}}
.cierre-doc{margin-top:var(--s8);padding-bottom:var(--s5)}
.cierre-doc .botones-doc{display:flex;flex-wrap:wrap;gap:var(--s3);margin-top:var(--s5)}
@media (min-width:640px){
  .empaque{grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s5)}
  .empaque li{flex-direction:column;align-items:flex-start;gap:var(--s3)}
  .empaque .dibujo{width:100%;height:132px}
  .empaque .dibujo svg{width:80px;height:80px}
  .mayor-para{grid-template-columns:repeat(3,minmax(0,1fr))}
  .banda-suave{margin-inline:0;padding:var(--s7) var(--s6);border-radius:2px}
}
@media (min-width:960px){
  .tarjetas-doc{grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s4)}
}
'''


def migas(*pares):
    li = ''.join('<li><a href="%s">%s</a></li>' % (u, n) for n, u in pares[:-1])
    return '<nav class="migas" aria-label="Ruta de navegación"><ol>%s<li><span aria-current="page">%s</span></li></ol></nav>' % (li, pares[-1][0])


def nueva(archivo, titulo, descripcion, cuerpo, guion=''):
    io.open(dest + '/' + archivo, 'w', encoding='utf-8', newline='\n').write(
        pagina(titulo + ' · Historias que Habitan', descripcion, CSS_DOC, '<main id="contenido" class="ancho">\n' + cuerpo + '\n</main>\n', guion=guion))
    EXTRA.append(archivo)


INI = ('Inicio', 'inicio.html')
P = '<span class="pendiente">%s</span>'

# ---------------------------------------------------------------- Colección
nueva('coleccion.html', 'La mesa que recibe', 'Vajillas, cristalería y centros de mesa para recibir en casa.',
      migas(INI, ('Colecciones', '/colecciones'), ('La mesa que recibe', '')) + '''
  <header class="banda-col">
    <h1>La mesa que recibe</h1>
    <p>Vajillas, cristalería y centros de mesa que funcionan juntos, para vestir la mesa con pocas piezas cuando llega visita.</p>
    ''' + P % '[TEXTO DE EJEMPLO]' + '''
  </header>
  <div class="estado-lista" style="padding-top:var(--s5)"><p>4 piezas</p></div>
  <h2 class="oculto-visual">Piezas de la colección</h2>
  <ul class="rejilla estanteria">
''' + tarjeta('[Recipiente con tapa de cerámica]', 'Cerámica · Hecho en China', '$99.900', dibujo=('tarro', '#F4F2EE'))
      + tarjeta('[Florero de vidrio transparente]', 'Vidrio · Hecho en China', '$69.900', dibujo=('florero', '#DDE6E8', True))
      + tarjeta('[Juego de 6 copas de vino]', 'Vidrio · Hecho en China', '$149.900', dibujo=('copa', '#DDE6E8', True))
      + tarjeta('[Vajilla de 16 piezas blanca]', 'Porcelana · Hecho en China', '$389.900', dibujo=('plato', '#F4F2EE')) + '''  </ul>
  <div class="texto-cat">
    <section aria-labelledby="t-guia">
      <h2 id="t-guia">La guía de esta colección</h2>
      <ul class="guias"><li><a href="historia.html"><h3>[GUÍA PENDIENTE] Cómo poner la mesa para recibir</h3><p>Guía · [Autora] · Actualizada el [fecha]</p></a></li></ul>
    </section>
    <section aria-labelledby="t-otras">
      <h2 id="t-otras">Otras colecciones</h2>
      <p><a class="enlace" href="/colecciones/primer-hogar" data-proto>Primer hogar</a></p>
      <p><a class="enlace" href="/colecciones/regalos-que-se-guardan" data-proto>Regalos que se guardan</a></p>
    </section>
  </div>''')

# ---------------------------------------------------------------- Historias
# Índice con fotos (15/12/2026): la guía más reciente arriba, grande, y las demás debajo, cada una con su foto. Antes: una lista de
# títulos con una etiqueta de tipo encima de cada uno (DESIGN §10: sin etiquetas sobre los títulos; el tipo pasa a la línea de datos).
def guia_li(href, clave, titulo, datos, destacada=False):
    # Los enlaces /historias/… son las direcciones de Shopify; construir_paginas.py (MAPA) los cambia por la página del prototipo
    return ('    <li%s><a href="%s"%s>%s<div class="guia-txt"><h2>%s</h2><span class="guia-meta">%s</span>%s</div></a></li>\n'
            % (' class="destacada"' if destacada else '', href, ' data-proto' if href.startswith('/') else '',
               foto_marco(clave, sizes='(min-width: 960px) 58vw, 100vw' if destacada else '(min-width: 960px) 30vw, (min-width: 640px) 40vw, 100vw',
                          carga='eager' if destacada else 'lazy'),
               titulo, datos, '<span class="guia-leer">Leer la guía</span>' if destacada else ''))


nueva('historias.html', 'Historias', 'Guías y relatos sobre los objetos de la casa y las costumbres que los acompañan.',
      migas(INI, ('Historias', '')) + '''
  <header class="intro"><h1 class="capitulo">Historias</h1>
    <p class="bajada">Guías y relatos sobre los objetos de la casa: de dónde vienen sus formas, qué costumbres los acompañan y cómo usarlos. Cada dato sobre el origen de una forma o una costumbre lleva su fuente.</p></header>
  <ul class="guias-fotos">
''' + guia_li('historia.html', 'historia-4', '[GUÍA PENDIENTE] Cómo poner la mesa para recibir', 'Costumbres · [Autora] · Actualizada el [fecha] · Lectura de [N] minutos', True)
      + guia_li('/historias/el-pesebre-en-casa', 'historia-3', '[GUÍA PENDIENTE] El pesebre en casa', 'Costumbres · [Autora] · Actualizada el [fecha]')
      + guia_li('/historias/la-forma-del-anfora', 'historia-2', '[GUÍA PENDIENTE] La forma del ánfora en el jarrón de hoy',
                'Origen · [Autora] · Actualizada el [fecha] ' + P % '[Dato histórico por verificar con fuente]')
      + guia_li('/historias/el-primer-jarron', 'historia-1', '[GUÍA PENDIENTE] El primer jarrón de una casa', 'Por comenzar · [Autora] · Actualizada el [fecha]') + '''  </ul>
  <p class="firma" style="margin-top:var(--s7);max-width:68ch">Las guías son contenido de Historias que Habitan y recomiendan piezas de nuestra tienda.</p>''')

nueva('historia.html', 'Cómo poner la mesa para recibir', 'Guía para vestir la mesa cuando llega visita, con pocas piezas.',
      migas(INI, ('Historias', 'historias.html'), ('Cómo poner la mesa para recibir', '')) + '''
  <article class="doc">
    <header class="intro"><h1>[GUÍA PENDIENTE] Cómo poner la mesa para recibir</h1>
      <p class="firma">Costumbres · Por [Autora, con su cargo] · Publicada el [fecha] · Actualizada el [fecha]</p></header>
    ''' + foto_marco('historia-4', 'Mesa redonda con mantel de lino, un jarrón de cristal con flores y piezas de mesa', 'guia-portada', '(min-width: 960px) 680px, 100vw', 'eager') + '''
    <div class="caja"><p><strong>En corto:</strong> ''' + P % '[RESPUESTA EN DOS O TRES FRASES: lo escribe el agente de contenido]' + '''</p></div>
    <h2>Qué piezas hacen falta</h2>
    <p>''' + P % '[TEXTO PENDIENTE]' + ''' Espacio para una lista corta: plato base, plato llano, copa de agua, copa de vino, servilleta y un centro de mesa.</p>
    <h2>El orden de los puestos</h2>
    <p>''' + P % '[TEXTO PENDIENTE]' + '''</p>
    <h2>De dónde viene la costumbre</h2>
    <div class="caja"><p><strong>Hecho.</strong> ''' + P % '[HECHO PENDIENTE: solo se publica con fuente verificada]' + '''</p><p class="firma">Fuente: ''' + P % '[ENLACE A LA FUENTE]' + '''</p></div>
    <p><strong>Nuestra lectura.</strong> ''' + P % '[INTERPRETACIÓN PENDIENTE, presentada como interpretación]' + '''</p>
    <h2>Piezas de esta guía</h2>
  </article>
  <ul class="rejilla estanteria">
''' + tarjeta('[Florero de vidrio transparente]', 'Vidrio · Hecho en China', '$69.900', dibujo=('florero', '#DDE6E8', True))
      + tarjeta('[Recipiente con tapa de cerámica]', 'Cerámica · Hecho en China', '$99.900', dibujo=('tarro', '#F4F2EE')) + '''  </ul>
  <p style="margin-top:var(--s6)"><a class="boton secundario" href="coleccion.html">Ver la colección La mesa que recibe</a></p>
  <p class="firma" style="max-width:68ch;margin-top:var(--s5)">Esta guía es contenido de Historias que Habitan y recomienda piezas de nuestra tienda.</p>''')

# ---------------------------------------------------------------- Nosotros
# Con fotos y bloques (15/12/2026; antes, un documento de texto corrido). Los textos son los mismos; los tres niveles usan las
# palabras del inicio («Cómo contamos cada pieza») y los datos de «Dónde estamos» son los que ya decía la página.
nueva('nosotros.html', 'Nosotros', 'Quiénes somos y cómo elegimos las piezas de Historias que Habitan.',
      migas(INI, ('Nosotros', '')) + '''
  <header class="nos-portada">
    <div>
      <h1 class="capitulo">Nosotros</h1>
      <p class="nos-frase">Hay objetos que no solo decoran. Cuentan historias.</p>
      <p class="bajada">Historias que Habitan es una tienda en línea de decoración y objetos para el hogar. Vendemos al detal y al por mayor porcelanas, jarrones, flores artificiales, vajillas, cristalería y objetos decorativos, y de cada pieza contamos lo que se sabe y lo que puede llegar a significar en una casa.</p>
    </div>
    ''' + foto_marco('nosotros', 'Jarrón blanco en su caja, entre papel de seda, junto a una etiqueta de regalo', sizes='(min-width: 960px) 58vw, 100vw', carga='eager') + '''
  </header>
  <section class="nos-h" aria-labelledby="t-h">
    <div>
      <h2 class="titulo-sec" id="t-h">La H</h2>
      <p>La H de nuestro nombre es la de Historias, la de Habitan y la de Heredia, el apellido de quien impulsa la marca. También recuerda una puerta, una ventana o un marco: detrás de cada una puede haber una historia.</p>
      <p>''' + P % '[TEXTO PENDIENTE en primera persona, en la voz de Paula Heredia]' + '''</p>
    </div>
    ''' + foto_marco('arco-ideas', 'Sala con un sillón, una mesa de centro y un jarrón con flores', 'arco-ventana', '(min-width: 960px) 360px, 80vw') + '''
  </section>
  <section class="nos-elegir" aria-labelledby="t-elegir">
    <div>
      <h2 class="titulo-sec" id="t-elegir">Cómo elegimos</h2>
      <ul class="nos-lista"><li>Miramos los acabados y los detalles de fabricación.</li><li>Buscamos piezas que combinen entre sí y que sigan gustando después de una temporada.</li><li>No prometemos que una pieza sea irrepetible ni antigua.</li></ul>
      <h3>De dónde vienen las piezas</h3>
      <p>El origen de cada pieza está en su ficha técnica, junto al material y las medidas. No lo escondemos ni lo reemplazamos por un relato.</p>
    </div>
    ''' + foto_marco('mat-porcelana', 'Borde dorado de un cuenco de porcelana, visto de cerca', sizes='(min-width: 960px) 58vw, 100vw') + '''
  </section>
  <section class="nos-niveles" aria-labelledby="t-niveles">
    <h2 class="titulo-sec" id="t-niveles">Cómo contamos cada pieza</h2>
    <p>Separamos tres cosas y no presentamos una interpretación como un hecho.</p>
    <ol>
      <li><b>Hecho</b><p>Lo que se puede comprobar: material, medidas y origen.</p></li>
      <li><b>Diseño</b><p>Nuestra lectura de su forma y su estilo.</p></li>
      <li><b>Historia</b><p>Una propuesta sobre el lugar que la pieza puede tener en tu casa.</p></li>
    </ol>
  </section>
  <section class="nos-donde" aria-labelledby="t-donde">
    <h2 class="titulo-sec" id="t-donde">Dónde estamos</h2>
    <ul class="datos">
      <li>''' + I_LINEA + '''Somos una tienda 100 % en línea, sin local.</li>
      <li>''' + I_CHARLA + '''Atendemos por WhatsApp.</li>
      <li>''' + I_CAMION + '''Enviamos a todo el país.</li>
    </ul>
    <a class="boton secundario" href="#" data-wa>Escribirnos por WhatsApp</a>
    <p class="firma">''' + P % '[POR CONFIRMAR: horario de atención]' + '''</p>
  </section>''')

# ---------------------------------------------------------------- Por mayor
# Por mayor (15/12/2026; el negocio: «por mayor y envios esta plano»). Los textos son los que había; la lista de negocios de la
# bajada pasó a tarjetas con ícono (antes: «Cotizamos por volumen para tiendas de decoración y regalos, floristerías, eventos,
# hoteles, restaurantes y regalos corporativos.») y las condiciones dicen lo que trae la cotización.
def para(icono, texto):
    return '      <li>%s<span>%s</span></li>\n' % (icono, texto)


nueva('por-mayor.html', 'Compras por mayor', 'Cotización por volumen para comercios, hoteles, restaurantes y regalos corporativos.',
      migas(INI, ('Por mayor', '')) + '''
  <header class="portada-doc">
    <div>
      <h1 class="capitulo">Compras por mayor</h1>
      <p class="bajada">Cotizamos por volumen para negocios, eventos y regalos corporativos. Te responde una persona por WhatsApp.</p>
      <a class="boton" href="quiz-orientacion.html?para=negocio">Solicitar cotización</a>
      <p class="firma">Son tres preguntas y tus datos de contacto. No necesitas crear cuenta.</p>
    </div>
    ''' + foto_marco('por-mayor', 'Mesa larga servida para muchos invitados, con vajilla de porcelana de borde dorado, copas de cristal y centros de flores', sizes='(min-width: 960px) 58vw, 100vw', carga='eager') + '''
  </header>
  <section class="seccion-doc ancha" aria-labelledby="t-para">
    <h2 class="titulo-sec" id="t-para">Para quién cotizamos</h2>
    <ul class="mayor-para">
''' + para(I_TIENDA, 'Tiendas de decoración y regalos') + para(I_FLOR, 'Floristerías') + para(I_COPA, 'Eventos') + para(I_CAMA, 'Hoteles')
      + para(I_PLATO, 'Restaurantes') + para(I_REGALO, 'Regalos corporativos') + '''    </ul>
  </section>
  <section class="seccion-doc" aria-labelledby="t-como">
    <h2 class="titulo-sec" id="t-como">Cómo funciona</h2>
    <ol class="pasos-lista">
      <li><span><strong>Nos cuentas qué buscas</strong>Tipo de negocio, categorías que te interesan y cada cuánto compras.</span></li>
      <li><span><strong>Te enviamos la cotización por WhatsApp</strong>Con precios por volumen y condiciones. ''' + P % '[POR CONFIRMAR: tiempo de respuesta]' + '''</span></li>
      <li><span><strong>Confirmamos el pedido y el despacho</strong>''' + P % '[POR CONFIRMAR: medios de pago y envío para mayoristas]' + '''</span></li>
    </ol>
  </section>
  <section class="banda-suave" aria-labelledby="t-cond">
    <h2 class="titulo-sec" id="t-cond">Condiciones</h2>
    <p>Van en tu cotización: compra mínima, precios por volumen y plazos. ''' + P % '[POR CONFIRMAR: compra mínima, precios por volumen y plazos]' + '''</p>
  </section>
  <section class="seccion-doc" aria-labelledby="t-preg">
    <h2 class="titulo-sec" id="t-preg">Preguntas frecuentes</h2>
    <details class="faq"><summary>¿Necesito NIT para comprar por mayor?</summary><p>No. Puedes comprar por mayor sin NIT.</p></details>
    <details class="faq"><summary>¿Hacen envíos por mayor a otras ciudades?</summary><p>Sí, enviamos a todo el país. El costo depende del volumen y del destino, y queda en tu cotización.</p></details>
    <details class="faq"><summary>¿Puedo ver las piezas antes de comprar?</summary><p>No tenemos local. Te enviamos fotos y medidas de cada pieza por WhatsApp.</p></details>
  </section>
  <section class="cierre-doc" aria-labelledby="t-cotizar">
    <h2 class="titulo-sec" id="t-cotizar">Solicita tu cotización</h2>
    <div class="botones-doc"><a class="boton" href="quiz-orientacion.html?para=negocio">Solicitar cotización</a><a class="boton secundario" href="#" data-wa>Escribirnos por WhatsApp</a></div>
  </section>''')

# ---------------------------------------------------------------- Seguimiento
nueva('seguimiento.html', 'Seguir mi pedido', 'Consulta el estado de tu pedido con el número y tu correo.',
      migas(INI, ('Seguir mi pedido', '')) + '''
  <article class="doc">
    <header class="intro"><h1>Seguir mi pedido</h1><p>No necesitas cuenta. Escribe el número del pedido, que está en el correo de confirmación, y tu correo.</p></header>
    <form id="form-seg" novalidate style="margin-top:var(--s5)">
      <div class="campo"><label for="pedido">Número de pedido</label><span class="ayuda-campo" id="a-pedido">Ejemplo: HQH-0001</span>
        <input id="pedido" name="pedido" type="text" autocomplete="off" spellcheck="false" autocapitalize="characters" aria-describedby="a-pedido e-pedido"><p class="error" id="e-pedido" role="alert"></p></div>
      <div class="campo"><label for="correo">Correo electrónico</label>
        <input id="correo" name="correo" type="email" autocomplete="email" spellcheck="false" aria-describedby="e-correo"><p class="error" id="e-correo" role="alert"></p></div>
      <button class="boton" type="submit">Consultar mi pedido</button>
    </form>
    <section id="resultado" hidden tabindex="-1" aria-labelledby="t-res">
      <h2 id="t-res">Pedido <span id="res-num"></span></h2>
      <p>''' + P % '[ESTADO DE EJEMPLO: en producción viene del operador logístico]' + '''</p>
      <ol class="ruta">
        <li class="hecho"><span><strong>Pedido recibido</strong><span>[fecha y hora]</span></span></li>
        <li class="hecho"><span><strong>Embalado</strong><span>Con protección para piezas frágiles.</span></span></li>
        <li class="hecho"><span><strong>Despachado</strong><span>Guía [N.º de guía] con [operador].</span></span></li>
        <li><span><strong>En camino</strong><span>Entrega estimada: [fecha].</span></span></li>
        <li><span><strong>Entregado</strong><span>Pendiente.</span></span></li>
      </ol>
      <p><a class="enlace" href="pieza-rota.html">¿Llegó una pieza rota? Repórtala aquí</a></p>
    </section>
  </article>''', guion=r'''<script>
document.getElementById('form-seg').addEventListener('submit', e => {
  e.preventDefault(); const f = e.target.elements;
  const errores = { pedido: f.pedido.value.trim() ? '' : 'Escribe el número de pedido. Está en el correo de confirmación.',
    correo: /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.correo.value.trim()) ? '' : 'Escribe un correo como nombre@ejemplo.com.' };
  let primero = null;
  for (const id in errores) { document.getElementById('e-' + id).textContent = errores[id]; f[id].setAttribute('aria-invalid', !!errores[id]); if (errores[id] && !primero) primero = f[id]; }
  if (primero) return primero.focus();
  document.getElementById('res-num').textContent = f.pedido.value.trim().toUpperCase();
  const r = document.getElementById('resultado'); r.hidden = false; r.focus(); anunciar('Estado del pedido cargado'); track('seguir_pedido');
});
</script>
''')

# ---------------------------------------------------------------- Pieza rota
# Pieza rota (15/12/2026): el negocio pidió que se vea que hay que enviar la foto de la pieza y la de la caja. Antes era un solo
# campo de archivo («Sin archivos seleccionados»). Ahora son dos recuadros grandes, cada uno con su dibujo y su número, y un tercero
# opcional; al elegir la foto se ve en su lugar. Las fotos siguen sin ser obligatorias: si faltan, la confirmación pide enviarlas
# por WhatsApp. En celular, tocar el recuadro deja elegir entre la cámara y las fotos guardadas.
def toma(ident, nombre, titulo, texto, dibujo, otra=False):
    return ('        <label class="toma%s" data-nombre="%s"><span class="toma-ver">%s</span>'
            '<span class="toma-txt"><strong>%s</strong><span>%s</span><span class="toma-accion">Agregar foto</span></span>'
            '<input class="oculto-visual" id="%s" name="%s" type="file" accept="image/*"></label>\n'
            % (' otra' if otra else '', nombre, dibujo, titulo, texto, ident, ident.replace('-', '_')))


nueva('pieza-rota.html', 'Reportar una pieza rota', 'Si una pieza llegó rota, cuéntanos qué pasó. Las fotos de la pieza y de la caja ayudan, pero puedes reportar sin ellas.',
      migas(INI, ('Reportar una pieza rota', '')) + '''
  <article class="doc">
    <header class="intro"><h1>Reportar una pieza rota</h1>
      <p>Lamentamos que haya pasado. Cuéntanos qué pieza llegó rota. Las fotos de la pieza y de la caja ayudan, pero puedes reportar sin ellas. Evita manipular los fragmentos. ''' + P % '[POR CONFIRMAR: plazo para reportar y tiempo de respuesta]' + '''</p></header>
    <form id="form-rota" novalidate style="margin-top:var(--s5)">
      <div class="campo"><label for="pedido">Número de pedido</label><span class="ayuda-campo" id="a-pedido">Está en el correo de confirmación. Ejemplo: HQH-0001</span>
        <input id="pedido" name="pedido" type="text" autocomplete="off" spellcheck="false" aria-describedby="a-pedido e-pedido"><p class="error" id="e-pedido" role="alert"></p></div>
      <div class="campo"><label for="correo">Correo o celular para responderte</label>
        <input id="correo" name="correo" type="text" autocomplete="email" aria-describedby="e-correo"><p class="error" id="e-correo" role="alert"></p></div>
      <div class="campo"><label for="que">¿Qué pieza llegó rota y qué le pasó?</label>
        <textarea id="que" name="que" aria-describedby="e-que"></textarea><p class="error" id="e-que" role="alert"></p></div>
      <fieldset class="grupo fotos-caso" aria-describedby="a-fotos">
        <legend>Fotos de la pieza y de la caja (opcionales)</legend>
        <p class="ayuda-campo" id="a-fotos">Ayudan a resolver más rápido. Evita que salgan personas, etiquetas de envío o documentos.</p>
        <div class="tomas">
''' + toma('foto-pieza', 'de la pieza', '1. La pieza rota', 'De cerca, que se vea el daño', D_PIEZA)
      + toma('foto-caja', 'de la caja', '2. La caja', 'Por fuera, como llegó', D_CAJA)
      + toma('foto-otra', 'adicional', '3. Otra foto', 'Opcional: otro ángulo o el empaque', D_OTRA, otra=True) + '''        </div>
        <p class="error" id="e-fotos" role="alert"></p>
        <p class="oculto-visual" id="estado-fotos" role="status"></p>
      </fieldset>
      <fieldset class="grupo"><legend>¿Qué prefieres?</legend>
        <label class="casilla"><input type="radio" name="solucion" value="Reposición de la pieza" checked><span>Que me envíen la pieza de nuevo</span></label>
        <label class="casilla"><input type="radio" name="solucion" value="Devolución del dinero"><span>Que me devuelvan el dinero</span></label>
        <p class="ayuda-campo">''' + P % '[POR CONFIRMAR: política de roturas]' + '''</p></fieldset>
      <p class="aviso-datos">''' + AVISO_COMUN + '''</p>
      <label class="casilla"><input type="checkbox" id="autoriza" name="autoriza" aria-describedby="e-autoriza"><span>Autorizo usar el contacto, el relato y las fotos que decida aportar para gestionar mi reporte. Evita incluir personas, etiquetas de envío y documentos.</span></label>
      <p class="error" id="e-autoriza" role="alert"></p>
      <button class="boton" type="submit">Enviar el reporte</button>
    </form>
    <div class="caja bien" id="listo" hidden tabindex="-1"><p><strong>Recibimos tu reporte.</strong></p><p>Te respondemos a <span id="listo-contacto"></span>. No tienes que devolver la pieza para que revisemos el caso. ''' + P % '[PROTOTIPO: no se envía nada]' + '''</p>
      <p class="listo-fotos" id="listo-fotos" hidden><span id="listo-faltan"></span> <a class="enlace" href="#" data-wa>Enviar por WhatsApp</a></p></div>
    <p style="margin-top:var(--s5)"><a class="enlace" href="#" data-wa>Prefiero escribir por WhatsApp</a></p>
  </article>''', guion=r'''<script>
// Fotos: al elegir una se ve en su recuadro; también se puede soltar encima (escritorio). Solo imágenes.
const errFotos = document.getElementById('e-fotos'), estadoFotos = document.getElementById('estado-fotos');
document.querySelectorAll('.toma').forEach(toma => {
  const inp = toma.querySelector('input'), ver = toma.querySelector('.toma-ver'), accion = toma.querySelector('.toma-accion');
  const poner = () => {
    const a = inp.files[0], vieja = ver.querySelector('img');
    if (vieja) { URL.revokeObjectURL(vieja.src); vieja.remove(); }
    if (!a) { if (toma.classList.contains('lista')) estadoFotos.textContent = 'Foto ' + toma.dataset.nombre + ' quitada.'; toma.classList.remove('lista'); accion.textContent = 'Agregar foto'; return; }
    if (!a.type.startsWith('image/')) { inp.value = ''; poner(); errFotos.textContent = 'Ese archivo no es una foto. Elige una imagen.'; return; }
    errFotos.textContent = '';
    const img = document.createElement('img'); img.alt = '';
    img.onerror = () => { URL.revokeObjectURL(img.src); img.remove(); };   // una foto que el navegador no sabe mostrar (HEIC): queda adjunta, sin vista previa
    img.src = URL.createObjectURL(a); ver.append(img); toma.classList.add('lista');
    accion.textContent = 'Foto lista · Cambiarla'; estadoFotos.textContent = 'Foto ' + toma.dataset.nombre + ' agregada.';
  };
  inp.addEventListener('change', poner);
  toma.addEventListener('dragover', e => { e.preventDefault(); toma.classList.add('encima'); });
  toma.addEventListener('dragleave', () => toma.classList.remove('encima'));
  toma.addEventListener('drop', e => {
    e.preventDefault(); toma.classList.remove('encima');
    const a = e.dataTransfer.files[0]; if (!a) return;
    const d = new DataTransfer(); d.items.add(a); inp.files = d.files; poner();
  });
});
document.getElementById('form-rota').addEventListener('submit', e => {
  e.preventDefault(); const f = e.target.elements;
  const errores = { pedido: f.pedido.value.trim() ? '' : 'Escribe el número de pedido.', correo: f.correo.value.trim().length > 5 ? '' : 'Escribe un correo o un celular para responderte.',
    que: f.que.value.trim().length > 9 ? '' : 'Cuéntanos qué pieza llegó rota y qué le pasó.',
    autoriza: f.autoriza.checked ? '' : 'Para gestionar tu reporte, marca la autorización. También puedes escribirnos por WhatsApp.' };
  let primero = null;
  for (const id in errores) { document.getElementById('e-' + id).textContent = errores[id]; f[id].setAttribute('aria-invalid', !!errores[id]); if (errores[id] && !primero) primero = f[id]; }
  if (primero) return primero.focus();
  document.getElementById('listo-contacto').textContent = f.correo.value.trim();
  const sinPieza = !f.foto_pieza.files.length, sinCaja = !f.foto_caja.files.length;
  if (sinPieza || sinCaja) {
    document.getElementById('listo-faltan').textContent = sinPieza && sinCaja
      ? 'Si tienes fotos de la pieza o de la caja, puedes enviarlas por WhatsApp con el número de tu pedido. Ayudan, pero no son obligatorias.'
      : 'Si tienes una foto de ' + (sinPieza ? 'la pieza' : 'la caja') + ', puedes enviarla por WhatsApp con el número de tu pedido. Ayuda, pero no es obligatoria.';
    document.getElementById('listo-fotos').hidden = false;
  }
  e.target.hidden = true; const l = document.getElementById('listo'); l.hidden = false; l.focus();
  track('reportar_pieza_rota', { solucion: f.solucion.value, fotos: ['foto_pieza', 'foto_caja', 'foto_otra'].filter(n => f[n].files.length).length });
});
</script>
''')

# ---------------------------------------------------------------- Ayuda
# Envíos (15/12/2026; el negocio: «por mayor y envios esta plano»). Los textos son los que había: costos, envío gratis y seguimiento
# van en tarjetas; el embalaje, en tres dibujos; la pieza rota, con los dibujos de la pieza y la caja que se piden en el reporte.
def tarjeta_envio(icono, ident, titulo, cuerpo):
    return ('    <section class="tarjeta-doc" aria-labelledby="%s">%s<h2 id="%s">%s</h2>%s</section>\n'
            % (ident, icono, ident, titulo, cuerpo))


nueva('envios.html', 'Envíos', 'Cobertura, costos, tiempos y embalaje de los envíos de Historias que Habitan.',
      migas(INI, ('Envíos', '')) + '''
  <header class="portada-doc">
    <div>
      <h1 class="capitulo">Envíos</h1>
      <p class="bajada">Enviamos a todo el país. El costo del envío depende del destino y, junto con el plazo de entrega, se muestra antes de pagar.</p>
    </div>
    ''' + foto_marco('envios', 'Tres cajas de cartón atadas con cabuya, listas para enviar, sobre un aparador junto a la ventana', sizes='(min-width: 960px) 58vw, 100vw', carga='eager') + '''
  </header>
  <div class="tarjetas-doc">
''' + tarjeta_envio(I_CAMION, 't-costos', 'Costos y tiempos', '<p>Dependen del destino. Trabajamos con socios transportistas; en la guía verás la empresa que lleva tu pedido. ' + P % '[POR CONFIRMAR: zonas y tarifas manuales aprobadas en Shopify (plan Basic, sin tarifas calculadas por transportistas) y plazos por destino]' + '</p>')
    + tarjeta_envio(I_REGALO, 't-gratis', 'Envío gratis', '<p>En pedidos desde ' + pesos_cat(ENVIO_GRATIS_SITIO) + '. ' + P % '[POR CONFIRMAR: probar en Shopify $149.999, $150.000 y $150.001 en destinos distintos]' + '</p>')
    + tarjeta_envio(I_CHARLA, 't-seg', 'Seguimiento', '<p>Cuando tu pedido sale, te enviamos el número de guía por correo y WhatsApp.</p><a class="enlace" href="seguimiento.html">Seguir mi pedido</a>') + '''  </div>
  <section class="seccion-doc ancha" aria-labelledby="t-empaque">
    <h2 class="titulo-sec" id="t-empaque">Cómo embalamos las piezas frágiles</h2>
    <p>Cada pieza viaja en caja, envuelta en papel de seda y con protección para el camino. ''' + P % '[POR CONFIRMAR: detalle del embalaje]' + '''</p>
    <ol class="empaque">
      <li><span class="dibujo">''' + D_PAPEL + '''</span><strong>Envuelta en papel de seda</strong></li>
      <li><span class="dibujo">''' + D_PROTEGE + '''</span><strong>Con protección para el camino</strong></li>
      <li><span class="dibujo">''' + D_CAJA + '''</span><strong>En su caja</strong></li>
    </ol>
  </section>
  <section class="rota-bloque" aria-labelledby="t-rota">
    <div class="rota-dibujos" aria-hidden="true"><span>''' + D_PIEZA + '''La pieza</span><span>''' + D_CAJA + '''La caja</span></div>
    <div>
      <h2 id="t-rota">Si una pieza llega rota</h2>
      <p>Repórtala con una foto de la pieza y otra de la caja, y te reponemos la pieza o te la cambiamos por otra. ''' + P % '[POR CONFIRMAR: plazo y condiciones]' + '''</p>
      <a class="boton secundario" href="pieza-rota.html">Reportar una pieza rota</a>
    </div>
  </section>
  <p class="firma">Actualizado el 15 de diciembre de 2026.</p>''')

# Cambios y garantía (15/12/2026; el negocio: «también es muy plana»). Arriba, «¿Qué necesitas?» lleva a cada caso; la pieza rota
# tiene su bloque con foto y botón; pedir un cambio va en tres pasos. Los textos legales siguen pendientes de abogado.
def atajo(href, icono, titulo, texto):
    return '      <li><a href="%s">%s<span><strong>%s</strong><span>%s</span></span>%s</a></li>\n' % (href, icono, titulo, texto, I_SIGUE)


# Reemplazado el 15/12/2026 por la Guía de posventa del negocio (Políticas HqH v0.5, módulo 05), que arma paginas_legales.py.
# Se conserva aquí, sin escribirse, el texto que tenía la página hasta ese día.
CAMBIOS_ANTERIOR = ('cambios-y-garantia.html', 'Cambios, garantía y retracto', 'Condiciones de cambios, garantía y derecho de retracto.',
      migas(INI, ('Cambios, garantía y retracto', '')) + '''
  <article class="doc">
    <header class="intro"><h1>Cambios, garantía y retracto</h1>
      <p>Lo que puedes hacer si cambiaste de opinión, si prefieres otra pieza o si una pieza tiene un defecto. Para cualquiera de los tres, escríbenos por WhatsApp con el número de tu pedido.</p>
      <p>''' + P % '[TEXTO LEGAL PENDIENTE: lo redacta y revisa un abogado en Colombia. Ley 1480 de 2011]' + '''</p></header>
    <nav aria-labelledby="t-que" style="margin-top:var(--s6)">
      <h2 id="t-que" style="margin-top:0">¿Qué necesitas?</h2>
      <ul class="atajos-ayuda">
''' + atajo('#retracto', I_VOLVER, 'Derecho de retracto', 'Si cambiaste de opinión después de comprar')
      + atajo('#cambios', I_CAMBIO, 'Cambios', 'Si prefieres otra pieza')
      + atajo('#garantia', I_GARANTIA, 'Garantía', 'Si la pieza tiene un defecto')
      + atajo('pieza-rota.html', I_ROTA, 'Pieza rota', 'Si llegó rota en el envío') + '''      </ul>
    </nav>
    <!-- Retracto (15/12/2026, el negocio: «Sí, reescríbelo»). Antes decía solo «En las compras por internet usted puede retractarse
         dentro del plazo que fija la ley», sin plazo ni procedimiento. Ley 1480 de 2011, arts. 47 y 50 c); reembolso según la Ley 2439 de 2024 -->
    <h2 id="retracto">Derecho de retracto</h2>
    <p>Si compraste por internet y cambiaste de opinión, puedes retractarte de la compra y te devolvemos tu dinero (Ley 1480 de 2011, artículo 47).</p>
    <dl class="retracto-datos">
      <div><dt>Plazo</dt><dd>5 días hábiles, contados desde el día en que recibe la pieza.</dd></div>
      <div><dt>Cómo pedirlo</dt><dd>Escríbenos por WhatsApp dentro de ese plazo con el número de tu pedido y dinos que quieres retractarte.</dd></div>
      <div><dt>La pieza</dt><dd>Se devuelve en las mismas condiciones en que la recibiste. El envío de vuelta corre por tu cuenta.</dd></div>
      <div><dt>Tu dinero</dt><dd>Te devolvemos todo lo que pagaste, sin descuentos, a más tardar 15 días calendario después de que te retractas, nos das los datos para la devolución y nos devuelves la pieza.</dd></div>
    </dl>
    <p>No aplica a piezas hechas o personalizadas a tu pedido. ''' + P % '[POR CONFIRMAR: si la tienda vende piezas personalizadas]' + ' ' + P % '[POR CONFIRMAR: texto revisado por un abogado. Ley 1480 de 2011, arts. 47 y 50, y Ley 2439 de 2024]' + '''</p>
    <h2 id="cambios">Cambios</h2><p>Escríbenos por WhatsApp con el número de tu pedido y la pieza que prefieres. ''' + P % '[POR CONFIRMAR: plazo y estado de la pieza]' + '''</p>
    <h2 id="garantia">Garantía</h2><p>Escríbenos por WhatsApp con el número de tu pedido y una foto del defecto. ''' + P % '[POR CONFIRMAR: plazo y cobertura por tipo de pieza]' + '''</p>
    <section class="rota-bloque" aria-labelledby="t-rota">
      ''' + foto_marco('cambios-rota', 'Pocillo de porcelana con borde dorado sobre papel de seda, recién desempacado', sizes='(min-width: 640px) 260px, 100vw') + '''
      <div><h2 id="t-rota">Si una pieza llega rota</h2>
        <p>Repórtala con una foto de la pieza y otra de la caja, y te damos solución. ''' + P % '[POR CONFIRMAR: plazo para reportar]' + '''</p>
        <a class="boton secundario" href="pieza-rota.html">Reportar una pieza rota</a></div>
    </section>
    <h2 id="como">Cómo pedir un cambio o una devolución</h2>
    <ol class="pasos-lista">
      <li><span><strong>Busca el número de tu pedido</strong>Está en el correo de confirmación de la compra.</span></li>
      <li><span><strong>Escríbenos por WhatsApp</strong>Con el número del pedido y lo que necesitas: retractarte, cambiar la pieza o usar la garantía.</span></li>
      <li><span><strong>Te respondemos con los pasos a seguir</strong>''' + P % '[POR CONFIRMAR: cómo se recoge la pieza y en cuánto tiempo respondemos]' + '''</span></li>
    </ol>
    <p><a class="boton secundario" href="#" data-wa>Escribir por WhatsApp</a></p>
    <p class="firma">Superintendencia de Industria y Comercio: <a href="https://www.sic.gov.co" rel="noopener">www.sic.gov.co</a> · Actualizado el 15 de diciembre de 2026.</p>
  </article>''')

nueva('preguntas.html', 'Preguntas frecuentes', 'Respuestas sobre envíos, pagos, piezas y cambios.',
      migas(INI, ('Preguntas frecuentes', '')) + '''
  <article class="doc">
    <header class="intro"><h1>Preguntas frecuentes</h1></header>
    <h2>Envíos</h2>
    <details class="faq"><summary>¿Hacen envíos fuera de Bogotá?</summary><p>Sí. Enviamos a todo el país. El costo del envío depende del destino y, junto con el plazo de entrega, se muestra antes de pagar.</p></details>
    <details class="faq"><summary>¿Cómo llegan embaladas las piezas?</summary><p>En caja, con papel de seda y protección. ''' + P % '[POR CONFIRMAR]' + '''</p></details>
    <details class="faq"><summary>¿Qué pasa si una pieza llega rota?</summary><p>Revisamos el caso contigo. Conservas tus derechos, incluida la elección entre una pieza igual y la devolución del dinero cuando la pieza no se pueda reparar. Si es parte de un juego, también podemos enviarte sin costo una pieza igual o proponerte un reembolso proporcional por la pieza afectada; puedes rechazar la propuesta. Las fotos ayudan, pero puedes reclamar sin ellas. <a href="pieza-rota.html">Repórtala aquí</a>.</p></details>
    <details class="faq"><summary>¿Puedo cambiar una pieza por otra?</summary><p>Si la pieza llegó en buen estado y corresponde a lo que pediste, no ofrecemos cambios por preferencia de color, tamaño, diseño o referencia. Puedes retractarte de la compra dentro de los 5 días hábiles siguientes a la entrega. <a href="cambios-y-garantia.html#cambios">Cambios, garantía y retracto</a></p></details>
    <h2>Pagos</h2>
    <details class="faq"><summary>¿Qué medios de pago reciben?</summary><p>Tarjetas débito y crédito, PSE, Nequi y Daviplata. Wompi procesa el pago. ''' + P % '[POR CONFIRMAR: medios activos en Wompi, probados en modo de prueba]' + '''</p></details>
    <details class="faq"><summary>¿Tengo que crear una cuenta para comprar?</summary><p>No. Puedes comprar como invitado. Si quieres, crea tu cuenta al final, después de pagar.</p></details>
    <details class="faq"><summary>¿Los precios incluyen IVA?</summary><p>Sí. Todos los precios incluyen IVA.</p></details>
    <h2>Las piezas</h2>
    <details class="faq"><summary>¿De dónde vienen las piezas?</summary><p>Cada ficha técnica dice el origen de la pieza, junto al material y las medidas.</p></details>
    <details class="faq"><summary>¿Tienen tienda física?</summary><p>No. Somos una tienda en línea y atendemos por WhatsApp.</p></details>
    <details class="faq"><summary>¿Venden por mayor?</summary><p>Sí. <a href="por-mayor.html">Solicita una cotización</a>.</p></details>
  </article>''')

# ---------------------------------------------------------------- Búsqueda
nueva('buscar.html', 'Buscar', 'Busca piezas por nombre, material o categoría.',
      migas(INI, ('Buscar', '')) + '''
  <header class="intro"><h1>Buscar</h1></header>
  <form class="buscador" id="form-buscar" role="search">
    <label class="oculto-visual" for="b">Buscar en la tienda</label>
    <input id="b" name="q" type="search" autocomplete="off" enterkeyhint="search" placeholder="Jarrón, vajilla, lámpara…" aria-describedby="estado-b" aria-controls="sugerencias">
    <button class="boton" type="submit">Buscar</button>
  </form>
  <ul class="sugerencias" id="sugerencias" aria-label="Sugerencias"></ul>
  <p id="estado-b" role="status" style="margin-top:var(--s4)"></p>
  <ul class="resultados" id="resultados"></ul>
  <div class="vacio" id="sin" hidden style="margin-top:var(--s4)">
    <h2>No encontramos piezas con esa búsqueda</h2>
    <p>Revisa la escritura o prueba con una palabra más general, como «jarrón» o «vidrio».</p>
    <p><a class="enlace" href="categoria.html">Ver jarrones y recipientes</a> · <a class="enlace" href="lamparas.html">Ver lámparas</a></p>
    <a class="boton secundario" href="#" data-wa>Escribirnos por WhatsApp</a>
  </div>
  <p class="firma" style="margin-top:var(--s6)">''' + P % '[PROTOTIPO: busca en 14 piezas de ejemplo. En producción lo resuelve el buscador de la plataforma]' + '''</p>''', guion=r'''<script>
/* Búsqueda con sugerencias y tolerancia a errores de escritura (jarron, porselana, lampra) */
const ESTADOS = __ESTADOS__; // del catálogo único: oferta, quedan pocas, agotada
const PIEZAS = [
  ['Jarrón de cerámica blanca con asas', 'Jarrones y recipientes', 189900, 'ficha-producto.html'], ['Jarrón de vidrio ámbar', 'Jarrones y recipientes', 129900],
  ['Recipiente pequeño de cerámica', 'Jarrones y recipientes', 79900], ['Jarrón alto de porcelana', 'Jarrones y recipientes', 319900],
  ['Florero de vidrio transparente', 'Jarrones y recipientes', 69900], ['Ánfora decorativa de cerámica', 'Jarrones y recipientes', 259900],
  ['Jarrón de porcelana con relieve', 'Jarrones y recipientes', 219900], ['Recipiente con tapa de cerámica', 'Jarrones y recipientes', 99900],
  ['Lámpara de mesa con base de cerámica', 'Lámparas', 249900, 'ficha-lampara.html'], ['Colgante de vidrio en globo', 'Lámparas', 189900],
  ['Aplique doble de pared', 'Lámparas', 159900], ['Lámpara de mesa tipo hongo', 'Lámparas', 219900], ['Colgante de tres globos', 'Lámparas', 389900], ['Farol de mesa', 'Lámparas', 129900]
].map(([nombre, cat, precio, url]) => ({ nombre, cat, precio, url, ...(ESTADOS[nombre.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')] || {}) }));
const limpio = t => t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9 ]/g, ' ').trim();
const distancia = (a, b) => { const d = Array.from({ length: a.length + 1 }, (_, i) => [i]); for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] !== b[j - 1])); return d[a.length][b.length]; };
const coincide = (palabra, texto) => texto.split(' ').some(t => t.startsWith(palabra) || (palabra.length > 3 && distancia(palabra, t.slice(0, Math.max(palabra.length, t.length))) <= (palabra.length > 6 ? 2 : 1)));
const buscar = q => { const ps = limpio(q).split(' ').filter(Boolean); return ps.length ? PIEZAS.filter(p => ps.every(w => coincide(w, limpio(p.nombre + ' ' + p.cat)))) : []; };
const $ = id => document.getElementById(id), pesos = (f => n => '$' + f.format(n))(new Intl.NumberFormat('es-CO'));
const fila = (p, clase) => { const li = document.createElement('li'), a = document.createElement('a'); a.href = p.url || '/pieza/ejemplo'; if (!p.url) a.dataset.proto = '';
  if (clase) { const n = document.createElement('span'), c = document.createElement('span'); n.textContent = p.nombre; c.textContent = p.cat; a.append(n, c); }
  else { const n = document.createElement('strong'), b = document.createElement('b'), c = document.createElement('span'); n.textContent = p.nombre; b.textContent = pesos(p.precio); c.textContent = p.cat; a.append(n, b, c);
    // Mismos estados que en la tienda y la ficha
    if (p.antes && !p.agotada) { const s = document.createElement('s'), o = document.createElement('span'); s.textContent = pesos(p.antes); o.className = 'chip-estado chip-oferta'; o.textContent = `−${Math.round((1 - p.precio / p.antes) * 100)} %`; b.append(' ', s, ' ', o); }
    if (p.agotada || p.pocas) { const e = document.createElement('span'); e.className = 'chip-estado ' + (p.agotada ? 'chip-agotada' : 'chip-pocas'); e.textContent = p.agotada ? 'Agotada' : p.unidades === 1 ? 'Queda 1' : `Quedan ${p.unidades}`; c.append(' · ', e); } }
  li.append(a); return li; };
function mostrar(q) {
  const r = buscar(q); $('sugerencias').replaceChildren();
  $('resultados').replaceChildren(...r.map(p => fila(p)));
  $('sin').hidden = !q.trim() || r.length > 0;
  $('estado-b').textContent = !q.trim() ? '' : r.length ? `${r.length} ${r.length === 1 ? 'pieza' : 'piezas'} para «${q.trim()}»` : `Sin resultados para «${q.trim()}»`;
  track(r.length ? 'busqueda_interna' : 'busqueda_sin_resultados', { resultados: r.length });
  try { history.replaceState(null, '', q.trim() ? '?q=' + encodeURIComponent(q.trim()) : location.pathname); } catch (e) {}
}
$('b').addEventListener('input', e => { const r = e.target.value.trim().length > 1 ? buscar(e.target.value).slice(0, 5) : []; $('sugerencias').replaceChildren(...r.map(p => fila(p, true))); });
$('form-buscar').addEventListener('submit', e => { e.preventDefault(); mostrar($('b').value); });
const inicial = new URLSearchParams(location.search).get('q'); if (inicial) { $('b').value = inicial; mostrar(inicial); }
</script>
'''.replace('__ESTADOS__', __import__('json').dumps({k: dict(estado_pieza(k), antes=estado_pieza(k)['antes']) for k in __import__('catalogo').ESTADO}, ensure_ascii=False)))

# ---------------------------------------------------------------- Carrito completo
nueva('carrito.html', 'Tu carrito', 'Revisa las piezas de tu carrito antes de pagar.',
      migas(INI, ('Tu carrito', '')) + '''
  <header class="intro"><h1>Tu carrito</h1></header>
  <div class="vacio" id="vacio" hidden style="margin-top:var(--s5)">
    <h2>Tu carrito está vacío</h2><p>Puedes empezar por una colección o por una categoría.</p>
    <a class="boton secundario" href="categoria.html">Ver jarrones y recipientes</a><a class="enlace" href="coleccion.html">Ver la colección La mesa que recibe</a>
  </div>
  <div id="lleno" hidden>
    <div class="gratis" style="max-width:800px;margin:var(--s5) 0 var(--s4)"><p id="envio-texto"></p><progress id="envio-barra" max="''' + str(ENVIO_GRATIS_SITIO) + '''" value="0" aria-labelledby="envio-texto"></progress>
      <p style="margin-top:var(--s2)">''' + P % '[POR CONFIRMAR: probar en Shopify $149.999, $150.000 y $150.001 en destinos distintos]' + '''</p></div>
    <ul class="carro" id="carro"></ul>
    <div class="resumen-carro">
      <p class="fila"><span>Subtotal <span id="n-piezas"></span><br><small id="nota-envio" style="color:var(--cafe-humo)">El envío se suma en el pago, según el destino.</small></span><strong id="subtotal"></strong></p>
      <p style="font-size:.9375rem">¿Es un regalo? En el pago puedes poner otro destinatario, un mensaje y el empaque. ''' + P % '[POR CONFIRMAR: si se ofrece]' + '''</p>
    </div>
    <!-- Las casillas de compra van solo en el pago, justo antes del botón verde (15/12/2026, el negocio: «deben estar al moemnto de realizar
         el pago no en el carrito ni otros lados»). Estuvieron aquí unas horas ese mismo día (reemplazado el 15/12/2026) -->
    <div class="ir-pagar"><a class="boton comprar" href="pago.html">Ir a pagar</a></div>
    <p class="firma tras-pagar">Compra como invitado: no necesitas crear cuenta.</p>
    <p class="seguir"><a class="enlace" href="categoria.html">Seguir mirando</a></p>
  </div>''', guion=r'''<script>
const $ = id => document.getElementById(id), pesos = (f => n => '$' + f.format(n))(new Intl.NumberFormat('es-CO')), GRATIS = hqhCarrito.GRATIS;
let carro = hqhCarrito.leer();
// [PROTOTIPO] carrito.html?ejemplo muestra un carrito de ejemplo si está vacío (para capturas y presentaciones)
if (!carro.length && new URLSearchParams(location.search).has('ejemplo'))
  carro = [{ nombre: 'Jarrón con relieve', variante: 'Blanco · Mediano', precio: 219900, cantidad: 1 },
           { nombre: 'Juego de 6 copas de vino', variante: 'Transparente', precio: 149900, cantidad: 1 },
           { nombre: 'Recipiente pequeño de cerámica', variante: '', precio: 79900, cantidad: 2 }];
const X = '<svg class="icono" viewBox="0 0 24 24" aria-hidden="true"><path d="m7 7 10 10M17 7 7 17"/></svg>';
function pintar() {
  hqhCarrito.guardar(carro);
  const n = carro.reduce((s, x) => s + x.cantidad, 0), sub = carro.reduce((s, x) => s + x.cantidad * x.precio, 0);
  $('vacio').hidden = n > 0; $('lleno').hidden = n === 0;
  $('subtotal').textContent = pesos(sub); $('n-piezas').textContent = `(${n} ${n === 1 ? 'pieza' : 'piezas'})`;
  $('envio-barra').value = Math.min(sub, GRATIS); $('envio-texto').textContent = hqhCarrito.avisoEnvio(sub);
  $('nota-envio').textContent = sub >= GRATIS ? 'Tu envío es gratis.' : 'El envío se suma en el pago, según el destino.';
  $('carro').replaceChildren(...carro.map((x, i) => { const li = document.createElement('li'); li.dataset.i = i;
    li.innerHTML = '<div class="mini"></div><div class="info"><strong></strong><span></span></div><button class="boton-icono" type="button" data-quitar>' + X + '</button>'
      + '<div class="pie-linea"><div class="paso-cant"><button type="button" data-d="-1"><svg class="icono" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 12h10"/></svg></button><span></span>'
      + '<button type="button" data-d="1"><svg class="icono" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 12h10M12 7v10"/></svg></button></div><b></b></div>';
    li.querySelector('strong').textContent = x.nombre; li.querySelector('.info span').textContent = `${x.variante ? x.variante + ' · ' : ''}${pesos(x.precio)} c/u`;
    li.querySelector('.paso-cant span').textContent = x.cantidad; li.querySelector('b').textContent = pesos(x.precio * x.cantidad);
    li.querySelector('[data-quitar]').setAttribute('aria-label', `Quitar ${x.nombre}`);
    li.querySelector('[data-d="-1"]').setAttribute('aria-label', `Quitar una unidad de ${x.nombre}`); li.querySelector('[data-d="-1"]').disabled = x.cantidad === 1;
    li.querySelector('[data-d="1"]').setAttribute('aria-label', `Agregar una unidad de ${x.nombre}`); return li; }));
  const c = document.querySelector('.cabecera [href="carrito.html"]'); if (c) c.setAttribute('aria-label', `Carrito, ${n} ${n === 1 ? 'pieza' : 'piezas'}`);
  const cont = c && c.querySelector('.contador'); if (cont) { cont.textContent = n; cont.hidden = !n; }
  acomodarWa();
}
$('carro').addEventListener('click', e => { const li = e.target.closest('li'); if (!li) return; const x = carro[+li.dataset.i];
  if (e.target.closest('[data-quitar]')) { carro.splice(+li.dataset.i, 1); pintar(); anunciar(`Quitó ${x.nombre}. Subtotal ${$('subtotal').textContent}`); document.querySelector('h1').setAttribute('tabindex', '-1'); document.querySelector('h1').focus(); }
  const b = e.target.closest('[data-d]'); if (b) { x.cantidad = Math.min(20, Math.max(1, x.cantidad + +b.dataset.d)); pintar(); anunciar(`${x.nombre}: ${x.cantidad}. Subtotal ${$('subtotal').textContent}`); $('carro').children[+li.dataset.i].querySelector(`[data-d="${b.dataset.d}"]`).focus(); }
});
// WhatsApp flotante: si «Ir a pagar» queda en la mitad baja de la pantalla (fijo abajo o en su sitio), el botón redondo sube y no lo tapa
function acomodarWa() { const wa = document.querySelector('.wa-flotante'), barra = document.querySelector('.ir-pagar'); if (!wa || !barra) return;
  const r = barra.getBoundingClientRect(); wa.style.bottom = !$('lleno').hidden && r.top < innerHeight && r.top > innerHeight / 2 ? `${Math.round(innerHeight - r.top + 16)}px` : ''; }
addEventListener('scroll', acomodarWa, { passive: true }); addEventListener('resize', acomodarWa);
pintar();
</script>
''')

# ---------------------------------------------------------------- Colecciones y textos legales
nueva('colecciones.html', 'Colecciones', 'Colecciones de Historias que Habitan, organizadas por momentos y ambientes de la casa.',
      migas(INI, ('Colecciones', '')) + '''
  <header class="intro col-intro"><h1>Colecciones</h1><p>Piezas reunidas por el momento o el ambiente de la casa, no por época. Cada pieza sigue estando en su categoría.</p></header>
  <!-- indice-colecciones:ini -->
  <ul class="guias" style="margin-top:var(--s5)">
    <li><a href="coleccion.html"><h2>La mesa que recibe</h2><p>Vajillas, cristalería y centros de mesa para recibir en casa.</p></a></li>
    <li><a href="coleccion-primer-hogar.html"><h2>Primer hogar</h2><p>Pocas piezas que combinan, para empezar una casa.</p></a></li>
    <li><a href="coleccion-regalos.html"><h2>Regalos que se guardan</h2><p>Para bodas, inauguraciones y fechas especiales.</p></a></li>
    <li><a href="coleccion-protagonistas.html"><h2>Piezas protagonistas</h2><p>Las piezas de mayor presencia, las que se ven al entrar a una sala.</p></a></li>
  </ul>
  <!-- indice-colecciones:fin -->''')

# Términos, tratamiento de datos y cookies (15/12/2026): borradores en paginas_legales.py. Antes las tres páginas salían de un
# solo bucle con la caja «[TEXTO LEGAL PENDIENTE: lo redacta y revisa un abogado en Colombia]» (reemplazado el 15/12/2026).
exec(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else '.', 'paginas_legales.py'), encoding='utf-8').read())


# Categorías y colecciones desde datos
exec(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else '.', 'paginas_cat.py'), encoding='utf-8').read())
