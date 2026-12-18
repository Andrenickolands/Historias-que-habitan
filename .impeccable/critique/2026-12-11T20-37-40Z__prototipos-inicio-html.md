---
target: el inicio
total_score: 24
max_score: 32
na_heuristics: 7,10
p0_count: 0
p1_count: 3
target_identity: "file:C:\\Users\\nicol\\Documents\\Proyectos_IA\\Historias que habitan\\prototipos\\inicio.html"
target_fingerprint: "sha256:c224dad1c076a9c86c65041d628330367353e4afa3d6c198c0ab82676a511930"
target_path: "C:\\Users\\nicol\\Documents\\Proyectos_IA\\Historias que habitan\\prototipos\\inicio.html"
timestamp: 2026-12-11T20-37-40Z
slug: prototipos-inicio-html
---
# Crítica del inicio (prototipos/inicio.html) · 11/12/2026
Método: dos agentes aislados (A revisión de diseño · B detector y navegador), hallazgos verificados por el orquestador.

## Puntaje Nielsen: 24/32 (75 %, Bueno). n/a: 7 y 10 (página de persuasión)
1 Estado 3 · 2 Lenguaje 4 · 3 Control 3 · 4 Consistencia 3 (imágenes mezcladas) · 5 Prevención 3 · 6 Reconocimiento 3 · 7 n/a · 8 Estética 2 (14 bloques del mismo peso) · 9 Errores 3 · 10 n/a

## Especificidad
Marca a medias: paleta, letras, borgoña y arcos son propios; el esqueleto es de plantilla. 12 de 14 h2 miden 40 px; todas las secciones entre 530 y 930 px; mismo patrón título + bajada gris + contenido.
Detector: 33 hallazgos (16 shape-assembled-illustration = dibujos de arte.py; 15 cramped-padding, casi todos contenedores de imagen, probable falso positivo; 1 monotonous-spacing, mismo falso positivo que en fichas; 1 low-contrast en button.abrir, probable falso positivo por velo oscuro). Capa visual: 2 kicker-above-heading («Temporada de Navidad», «Tienda en línea»), contra DESIGN.md:91.

## Problemas prioritarios
1. [P1] Las piezas no se ven como objetos reales (dibujos, fondos mezclados, hero de fragmentos). Regla única de dirección de arte: recorte sobre placa cálida, misma sombra y luz; ambientes solo en capítulos. /impeccable shape, /impeccable polish
2. [P1] Ritmo plano. Tres niveles de título (capítulo 64-80, sección 40, utilidad 28), aire de capítulo, capítulos a todo el ancho alternados con repisas. /impeccable layout, /impeccable typeset
3. [P1] La primera pantalla no vende a la clienta de Instagram. Escultura legible desde el primer cuadro con capas reales; línea de confianza bajo el botón (envío · cambios · WhatsApp). /impeccable clarify, /impeccable bolder
4. [P2] Antetítulos prohibidos y nota interna visible (inicio.html:1107); bloque borgoña muy pesado. /impeccable quieter
5. [P2] Táctiles bajo 44 px: chips de precio y etiqueta del hero 40 px, enlaces de «Antes de comprar» 22 px. /impeccable adapt

Descartado de A: «h2 de 28 px» (son 40), «Agregar al carrito solo con cursor» (rechazado), «recuadro vacío en Regalos» (carga de foto remota), «quitar secciones» (decisión del usuario).

## Personas
Primera visita: no sabe qué se vende en 900 px. Estrés: placas vacías al saltar (falta tono de espera). Celular: chips de 40 px, 13.012 px sin atajo de vuelta. Mujer de 58 desde Instagram: regalo, envío y WhatsApp lejos; reseñas en la 5 y de ejemplo.

## Menores
Frase dorada del hero débil; bajadas grises de 15 px; sin color de espera en fotos de banco.

## Preguntas
¿Cinco momentos memorables? ¿El hero vende pieza, ocasión o marca? ¿Menos bloques más grandes o los mismos con más contraste?
