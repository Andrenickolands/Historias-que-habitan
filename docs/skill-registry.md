# Registro de capacidades · Historias que Habitan

Fecha: 07/12/2026. Protocolo V3.0 (skills primero, auditoría con evidencia).
Fuente: lista de skills, agentes y servidores MCP que Claude Code expone en esta sesión, más `~/.claude/skills/` y `~/.claude/agents/`.

**Estados:** AVAILABLE (instalada), SELECTED (elegida para una tarea), LOADED (instrucciones leídas), EXECUTED (procedimiento hecho), VALIDATED (resultado comprobado), BLOCKED (no se puede usar), UNAVAILABLE (no existe).
Que una skill aparezca aquí **no** quiere decir que se haya corrido. Al usarla se anota en la columna «Uso» con la fecha.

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
| Rendimiento (§141) | `web-quality-skills:performance` | `web-quality-skills:core-web-vitals`, `benchmark`, `claude-seo-ai:seo-core-web-vitals` | MCP `chrome-devtools` (lighthouse_audit, performance trace) | AVAILABLE. Lighthouse de línea de comandos no está instalado |
| Shopify (Shopify architect) | `shopify-devkit:theme-init` / `shopify-devkit:liquid-section` | `liquid-skills:shopify-liquid-themes`, `liquid-skills:liquid-theme-standards`, `plugin_small-business_shopify:editing-themes`, `plugin_small-business_shopify:admin-graphql`, `shopify-devkit:theme-audit` | agente `shopify-devkit:liquid-author`; MCP Shopify (`theme_screenshot`, `graphql_query`) | AVAILABLE. MCP Shopify sin tienda conectada todavía |
| QA funcional y navegador (§137) | `qa` / `qa-only` | `browse`, `playwright-cli`, `ecc:browser-qa`, `anthropic-skills:built-in-browser` | navegador integrado (`mcp__Claude_Browser__*`) | AVAILABLE |
| Regresión visual (§139) | `herramientas/capturas.mjs` (propia) | `playwright-cli`, `design-review` | comparación manual de capturas | AVAILABLE. **Falta** comparación automática por píxel (ver §3) |
| Competencia (§142) | `marketing-skills:competitors` | `competitor-branding:competitor-branding`, `brightdata-plugin:competitive-intel`, `tavily:tavily-research` | — | AVAILABLE (requieren red) |
| Especificación (§145) | `spec` | `product-management:write-spec`, `superpowers:writing-plans`, `ux-agent-skills:ux-spec` | — | AVAILABLE |
| Revisión de código | `code-review` | `review`, `ecc:code-reviewer` (agente), `security-review` | — | AVAILABLE |
| Documentación (§152) | `document-release` | `ecc:update-docs` | — | AVAILABLE |

## 2. Agentes (subagentes) para la revisión independiente (§129-130)

Creador: la sesión principal. Auditor y validador: un subagente aparte, que no ve el razonamiento del creador.

| Perspectiva | Agente real |
|---|---|
| Director creativo / UI | `impeccable:impeccable-finish-reviewer` |
| Brand guardian | `brand-voice:quality-assurance` |
| UX researcher | `ux-agent-skills:usability-auditor` |
| Recorridos | `ux-agent-skills:cuj-auditor` |
| Interacción | `motion-reviewer` |
| SEO / GEO | `claude-seo:seo-technical`, `geo-ai-visibility`, `claude-seo-ai:ai-search-geo-specialist` |
| Shopify | `shopify-devkit:liquid-author` |
| Accesibilidad | `ecc:a11y-architect` |
| Rendimiento | `ecc:performance-optimizer` |
| QA | `ecc:e2e-runner` |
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
