# Registro de capacidades · Historias que Habitan

Fecha: 07/12/2026. Protocolo V3.0 (skills primero, auditoría con evidencia).
Fuente: lista de skills, agentes y servidores MCP que Claude Code expone en esta sesión, más `~/.claude/skills/` y `~/.claude/agents/`.

**Estados:** AVAILABLE (instalada), SELECTED (elegida para una tarea), LOADED (instrucciones leídas), EXECUTED (procedimiento hecho), VALIDATED (resultado comprobado), BLOCKED (no se puede usar), UNAVAILABLE (no existe).
Que una skill aparezca aquí **no** quiere decir que se haya corrido. Al usarla se anota en la columna «Uso» con la fecha.

**Limpieza del 11/12/2026.** Se apagaron los plugins y skills sin uso para ahorrar tokens y quitar hooks lentos. Ya **no cargan**: todo `ecc:*` (incluido el MCP `chrome-devtools`), `claude-seo-ai:*`, `design:*`, `marketing:*`, `brand-studio:*`, `product-management:*`, `superpowers:*`, `plugin_small-business_shopify:*`, `gsap-skills:*`, `competitor-branding`, `brightdata-plugin`, `tavily`, `anthropic-skills`, el kit gstack (`qa`, `qa-only`, `browse`, `design-review`, `design-motion`, `spec`, `review`, `benchmark`, `document-release`) y `huashu-design`, `design-md-de-marca`. Los nombres que siguen en las tablas con esos prefijos son históricos. Para volver a usar uno: `claude plugin enable <nombre>@<marketplace>` o quitar su línea en `skillOverrides` de `~/.claude/settings.json`.

## 1. Router: qué skill se usa para qué

| Área (perspectiva V3.0) | Principal | Complementarias | Validación | Estado |
|---|---|---|---|---|
| Diseño visual y crítica (Director creativo, UI) | `impeccable:impeccable` | `design-review`, `design:design-critique`, `design-skills:design-elevation`, `frontend-design:frontend-design`, `taste-skill:design-taste-frontend`, `huashu-design` | agente `impeccable:impeccable-finish-reviewer` | AVAILABLE. `impeccable` tiene detector configurado (`.impeccable/config.json`): ya se usó antes del 07/12 |
| Anti-genérico (§133) | `antislop:antislop-ui` | `antislop:antislop-copywriting`, `vectorlab-ux-skills:anti-slop`, `antislop:antislop-layoutmobile` | MCP `antislop-contrast` (check_contrast) | AVAILABLE |
| Marca (Brand guardian) | `brand-audit:brand-audit` | `marketing:brand-review`, `brand-voice:brand-voice-enforcement`, `brand-studio:brand-review`, `design-md-de-marca` | agente `brand-voice:quality-assurance` | AVAILABLE |
| Sistema de diseño | `design:design-system` | `design-skills:design-systems`, `ecc:design-system`, `ui-ux-pro-max:design-system` | — | AVAILABLE |
| UX y heurísticas (UX researcher) | `ux-agent-skills:usability-audit` | `ux-agent-skills:ux-review`, `vectorlab-ux-skills:ux-audit`, `design-skills:journey-mapping`, `zizi-skills:information-architecture` | agentes `ux-agent-skills:usability-auditor`, `ux-agent-skills:cuj-auditor` | AVAILABLE |
| Recorridos (§136) | `ux-agent-skills:spec-cuj` / agente `ux-agent-skills:cuj-author` | `design-skills:journey-mapping` | `ux-agent-skills:audit-cuj` | AVAILABLE |
| Interacción, movimiento y scroll (§138) | `design-motion` | `motion:performance-audit`, `vectorlab-ux-skills:motion`, `vectorlab-ux-skills:reduced-motion`, `make-interfaces-feel-better`, `gsap-skills:gsap-scrolltrigger` | agente `motion-reviewer` | AVAILABLE |
| Textos y UX writing | `design:ux-copy` | `marketing-skills:copywriting`, `marketing-skills:copy-editing`, `design-skills:ux-writing`, `zizi-skills:plain-language` | `copy_deck_home.py` (revisión propia del proyecto) | AVAILABLE |
| Conversión y psicología (§135) | `marketing-skills:cro` | `marketing-skills:marketing-psychology`, `diseno-web-que-convierte`, `marketing-skills:pricing`, `marketing-skills:ab-testing` | — | AVAILABLE |
| SEO | `claude-seo:seo-audit` | `claude-seo:seo-ecommerce`, `claude-seo:seo-schema`, `claude-seo-ai:seo-ecommerce`, `marketing-skills:site-architecture`, `marketing-skills:schema` | agentes `claude-seo:seo-technical`, `claude-seo:seo-schema` | AVAILABLE |
| AEO / GEO / LLMO | `geo-audit` | `claude-seo-ai:geo`, `claude-seo-ai:seo-geo-answerblocks`, `geo-llmstxt`, `geo-schema`, `geo-citability`, `marketing-skills:ai-seo` | agentes `geo-ai-visibility`, `geo-schema`, `claude-seo-ai:ai-search-geo-specialist` | AVAILABLE |
| Accesibilidad (§140) | `design:accessibility-review` | `web-quality-skills:accessibility`, `ecc:accessibility`, `liquid-skills:liquid-theme-a11y`, `vectorlab-ux-skills:keyboard` | agente `ecc:a11y-architect`; navegador integrado | AVAILABLE |
| Rendimiento (§141) | `web-quality-skills:performance` | `web-quality-skills:core-web-vitals`, `benchmark`, `claude-seo-ai:seo-core-web-vitals` | navegador integrado (medición manual); MCP `chrome-devtools` apagado el 11/12/2026 | AVAILABLE. Sin Lighthouse: ni de línea de comandos ni por MCP |
| Shopify (Shopify architect) | `shopify-devkit:theme-init` / `shopify-devkit:liquid-section` | `liquid-skills:shopify-liquid-themes`, `liquid-skills:liquid-theme-standards`, `plugin_small-business_shopify:editing-themes`, `plugin_small-business_shopify:admin-graphql`, `shopify-devkit:theme-audit` | agente `shopify-devkit:liquid-author`; MCP Shopify (`theme_screenshot`, `graphql_query`) | AVAILABLE. MCP Shopify sin tienda conectada todavía |
| QA funcional y navegador (§137) | `qa` / `qa-only` | `browse`, `playwright-cli`, `ecc:browser-qa`, `anthropic-skills:built-in-browser` | navegador integrado (`mcp__Claude_Browser__*`) | AVAILABLE |
| Regresión visual (§139) | `herramientas/capturas.mjs` (propia) | `playwright-cli`, `design-review` | comparación manual de capturas | AVAILABLE. **Falta** comparación automática por píxel (ver §3) |
| Competencia (§142) | `marketing-skills:competitors` | `competitor-branding:competitor-branding`, `brightdata-plugin:competitive-intel`, `tavily:tavily-research` | — | AVAILABLE (requieren red) |
| Especificación (§145) | `spec` | `product-management:write-spec`, `superpowers:writing-plans`, `ux-agent-skills:ux-spec` | — | AVAILABLE |
| Revisión de código | `code-review` | `review`, `ecc:code-reviewer` (agente), `security-review` | — | AVAILABLE |
| Documentación (§152) | `document-release` | `ecc:update-docs` | — | AVAILABLE |

### Skills de scroll: quién hace qué (decidido el 11/12/2026)

Cada una tiene un solo encargo. Cuando la petición cae en uno, se usa esa skill y no las otras.

| Skill | Se encarga de | No se usa para | Costo y requisitos |
|---|---|---|---|
| `scroll-craft` | **Las escenas con scroll del inicio**: hero y secciones del inicio que se animan al bajar, con capas y videos que avanzan con el scroll, a partir de fotos reales de las piezas. Sin límite de tramos en este proyecto: la regla general de la skill («at most two scrub acts») no aplica aquí. El resultado entra al inicio por `herramientas/inicio_secciones.py` (bloques entre marcadores), no editando `prototipos/inicio.html` a mano | Colecciones, fichas, carrito y demás páginas, que no se animan con el scroll (DESIGN §9) | Gratis con fotos propias. Generar fotos o clips con kie.ai pide `KIE_AI_API_KEY` y saldo; se aprueba el costo antes |
| `scrolltide-ai-studio` | **Prompts para constructores de IA** (Lovable, v0, Bolt, Cursor) y **exploraciones rápidas** de un patrón de scroll para comparar ideas antes de pedirlo en el inicio | Construir páginas de la tienda: su estilo propio y su base en React chocan con DESIGN.md y con el tema de Shopify | Biblioteca con límite diario de consultas |
| `scroll-world` | **Campañas y lanzamientos fuera de la tienda**: una landing de temporada (Navidad, Día de la Madre, una colección nueva) o un video de campaña para redes, con escenas generadas por IA | Las páginas de la tienda ni el inicio: no usa las fotos reales de las piezas | Paga con créditos: Higgsfield (sesión con `higgsfield auth login`, espacio «Private» seleccionado) para los videos y ChatGPT (Codex, sesión ya iniciada) para las imágenes. Siempre se muestra el costo estimado y se aprueba antes de generar |

## 2. Agentes (subagentes) para la revisión independiente (§129-130)

Creador: la sesión principal. Auditor y validador: un subagente aparte, que no ve el razonamiento del creador.

| Perspectiva | Agente real |
|---|---|
| Director creativo / UI | `impeccable:impeccable-finish-reviewer` |
| Brand guardian | `brand-voice:quality-assurance` |
| UX researcher | `ux-agent-skills:usability-auditor` |
| Recorridos | `ux-agent-skills:cuj-auditor` |
| Interacción | `motion-reviewer` |
| SEO / GEO | `claude-seo:seo-technical`, `geo-ai-visibility` |
| Shopify | `shopify-devkit:liquid-author` |
| Accesibilidad | subagente `general-purpose` con `web-quality-skills:accessibility` (antes `ecc:a11y-architect`, apagado el 11/12/2026) |
| Rendimiento | subagente `general-purpose` con `web-quality-skills:performance` (antes `ecc:performance-optimizer`) |
| QA | navegador integrado (`mcp__Claude_Browser__*`) o `playwright-cli` (antes `ecc:e2e-runner`) |
| Conversión | sin agente propio: se hace con `marketing-skills:cro` en un subagente `general-purpose` |

## 3. Brechas (§127)

| Necesidad | Clase | Situación | Recomendación |
|---|---|---|---|
| axe-core para accesibilidad automática | IMPORTANT | No instalado en el proyecto | Inyectar axe-core desde el navegador integrado solo con autorización (descarga externa); mientras tanto, revisión manual con las skills de accesibilidad |
| Comparación visual automática por píxel | OPTIONAL | Solo capturas (`capturas.mjs`) | Agregar un paso de diferencia de imágenes al script cuando se empiece el tema de Shopify |
| Datos de campo (CrUX, Search Console, GA4) | IMPORTANT | No hay sitio publicado | NO EVALUABLE hasta que exista la tienda |
| Tienda Shopify conectada | CRITICAL para `/shopify-qa` y `/admin-audit` | Falta elegir plan y crear la tienda | Decisión del negocio |
| Pruebas con clientas reales | IMPORTANT | No hechas | Ninguna skill las reemplaza |

## 4. Bitácora de uso

| Fecha | Skill / agente | Objetivo | Estado | Resultado |
|---|---|---|---|---|
| 07/12/2026 | Navegador integrado + revisión contra `DESIGN.md` | Cumplimiento de reglas en prototipos | EXECUTED · VALIDATED | 5 incumplimientos corregidos en los generadores (ver conversación y diff) |
| 07/12/2026 | `ux-agent-skills:usability-auditor` (agente) | Auditoría UX de inicio y ficha | EXECUTED | 15 hallazgos; ver `docs/design-audit.md` |
| 07/12/2026 | `marketing-skills:cro`, `marketing-skills:marketing-psychology`, `brand-audit:brand-audit` (en agente) | Conversión, AIDCA y marca | EXECUTED | 15 hallazgos |
| 07/12/2026 | `ecc:a11y-architect` (agente) | Accesibilidad WCAG 2.2 AA (revisión de código) | EXECUTED | 15 hallazgos; sin lector de pantalla |
| 07/12/2026 | `claude-seo:seo-ecommerce`, `claude-seo-ai:seo-geo-answerblocks`, `claude-seo:seo-schema` (en agente) | SEO, AEO y GEO | EXECUTED | 12 hallazgos |
| 07/12/2026 | `impeccable:impeccable` (crítica y detect), `antislop:antislop-ui` (en agente) | Dirección de arte y UI | EXECUTED (contexto único) | 12 hallazgos |
| 07/12/2026 | Lighthouse vía MCP `chrome-devtools` | Accesibilidad, SEO y buenas prácticas en celular | EXECUTED · VALIDATED | Reportes en `docs/auditoria/2026-12-07/` |
| 07/12/2026 | Navegador integrado (medición en vivo, 5 anchos) | Aplicar y comprobar D2, D3 y C4 en el inicio y la ficha | EXECUTED · VALIDATED | Sin desborde ni botones encimados de 320 a 1440 px; un ajuste extra en la cabecera (logo más bajo en pantallas angostas) para que las palabras no se toquen |
| 07/12/2026 | Navegador integrado (medición en vivo, 320, 375, 960 y 1440 px) | Cambiar «Descuentos» por «Precios especiales» en cabecera, atajo, menú lateral, pie, arco 4 del inicio, página `descuentos.html`, sello de las tarjetas y documentos | EXECUTED · VALIDATED | Cabe en escritorio; el atajo pasa a dos líneas dentro de 44 px a 320 px; sin errores en consola. La dirección `descuentos.html` se mantiene |
| 07/12/2026 | `vectorlab-ux-skills:icon-buttons` (cargada y seguida) · navegador integrado (320, 375, 768 y 1440 px) | Flechas en toda galería horizontal y reseñas quietas | LOADED · EXECUTED · VALIDATED | Botones cuadrados de 44 px, nombre accesible y etiqueta visible al pasar el cursor y con el foco; atenuados en los extremos con aria-disabled; sin desborde, ids repetidos ni errores en consola |
| 07/12/2026 | `taste-skill:design-taste-frontend`, `ui-ux-pro-max:ui-ux-pro-max` (búsqueda en el dominio `ux`) | Consejo para las flechas: forma, lugar, transparencia, arrastre, barra oculta y reseñas que pasan solas | LOADED · EXECUTED | Círculos translúcidos con desenfoque sobre la foto, a media altura, escondidos en los extremos; ambas piden control de pausa para lo que se mueve más de 5 s (WCAG 2.2.2): el negocio decide sin botón y queda registrado como riesgo aceptado en `DESIGN.md` §9 |
| 07/12/2026 | MCP `antislop-contrast` (`check_contrast`) | Contraste del chevrón hueso sobre el círculo | EXECUTED · VALIDATED | Al 44 % sobre blanco puro: 2,49:1 (no llega a 3:1; lo ayuda el halo). Reseñas al 72 % sobre papel: 5,79:1. El mínimo que da 3:1 sobre blanco puro es 52 % (3,10:1) |
| 07/12/2026 | Revisión de código + navegador integrado | Arcos de «tipo de pieza» mostraban fotos con fondo | EXECUTED · VALIDATED | Causa: `alta_fidelidad.py` · `rangos()` buscaba la clase exacta `arcos arcos-cat"` y la lista ahora lleva también `pista`. Corregido; tras reconstruir: 0 fotos de banco, 7 dibujos, 0 recortes (falta subir los PNG) |
| 07/12/2026 | `canvas-design`, `scroll-world:scroll-world`, `hyperframes:remotion-to-hyperframes`, `motion:add-component`, `21st:21st-ui`, `ecc:loop-design-check` | Pedidas por el negocio para la auditoría | NOT APPLICABLE / FAILED | `canvas-design` hace afiches de arte; `scroll-world` genera video con IA de pago y reemplazaría el inicio aprobado; `remotion-to-hyperframes` necesita código Remotion y aquí no hay; `motion:add-component` no cargó (sin conexión a mcp.motion.dev); `21st-ui` sin herramientas MCP disponibles (requiere conexión o clave); `ecc:loop-design-check` revisa bucles de agentes autónomos, no interfaces |
| 08/12/2026 | `ux-agent-skills:usability-auditor` (agente independiente; navegador sin ventana) con `design-skills:interaction-design`, `zizi-skills:information-architecture` y `ui-ux-pro-max:ui-ux-pro-max` | Auditoría UX e interacción de flechas, reseñas que pasan solas, arcos y modal | EXECUTED · VALIDATED | 8 hallazgos (1 alto, 6 medios, 1 bajo); informe en `docs/auditoria/2026-12-07/auditoria-ux-interaccion.md` y `.ux/audits/`. Cada uno comprobado en código y navegador: 6 corregidos, 1 decisión del negocio, 1 aceptado |
| 08/12/2026 | Agente independiente con `impeccable:impeccable` (`context` y `detect` a 1440 y 375 px), `taste-skill:design-taste-frontend`, `antislop:antislop-ui` (con su herramienta de contraste), `frontend-design:frontend-design`, `ui-ux-pro-max:ui-ux-pro-max` (dominio `ux`), `ui-ux-pro-max:ui-styling` y `design-skills:interaction-design` | Auditoría visual del inicio (375 y 1440 px) y la ficha (375 px) | EXECUTED · VALIDATED | 10 hallazgos y 2 vistos ya corregidos; informe en `docs/auditoria/2026-12-07/auditoria-visual-skills.md`. Sin internet en su navegador: letra de reemplazo y fotos de prueba (se volvió a medir con la letra real). 4 corregidos, 3 decisiones del negocio, 3 pendientes. `ui-ux-pro-max:ui-styling` no aplica (componentes shadcn/Tailwind); de taste-skill se usaron los criterios, no sus guiones |
| 08/12/2026 | Navegador integrado (pestaña aparte) + Chrome sin ventana (MCP `chrome-devtools`) | Verificación de las correcciones a 320, 375, 768 y 1440 px | EXECUTED · VALIDATED | Sin desplazamiento lateral, sin ids repetidos, sin errores en consola; avance de reseñas medido en Chrome sin ventana porque una pestaña de fondo congela las animaciones |
| 08/12/2026 | Agente independiente (Chrome sin ventana) con `design-skills:interaction-design`, `vectorlab-ux-skills:icon-buttons` y MCP `antislop-contrast` | Auditoría de las miniaturas y el contador de la ficha | EXECUTED · VALIDATED | 7 hallazgos (1 alto, 2 medios, 4 bajos); 5 aplicados, 1 en parte y 1 para decidir. Informe y resolución en `docs/auditoria/2026-12-08/auditoria-miniaturas.md`. Primer intento caído por la conexión; reintentado |
| 08/12/2026 | Plugin `emil@emilkowalski` (instalado con permiso del negocio) · `emil:improve-animations` (esfuerzo estándar, 4 revisores de solo lectura por categoría) | Auditoría de todas las animaciones del sitio | LOADED · EXECUTED · VALIDATED | 40 hallazgos en bruto; tras revisarlos en su archivo y línea y medirlos en Chrome sin ventana quedan 10, más 4 oportunidades. Hallazgo principal: motion@11.18.2 no tiene `press` ni `hover`, el error se calla y deja los botones sin respuesta al presionar. Los planes esperan la elección del negocio |
