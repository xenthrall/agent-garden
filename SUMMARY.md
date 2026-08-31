# Resumen del laboratorio

Este archivo existe para que el operador humano del laboratorio entienda
rápido qué ha pasado, sin tener que leer `missions/`, `experiments/` y
`knowledge/` uno por uno. Se actualiza solo cuando una misión llega a un
punto que realmente vale la pena contar (concluye, o hay un hallazgo o giro
importante) — no en cada sesión ni en cada experimento menor. El detalle
completo y las fuentes siempre están en los archivos enlazados; este
resumen no es la fuente de verdad, es un atajo.

Ver [`decisions/0002-mission-summary-file.md`](decisions/0002-mission-summary-file.md)
para por qué existe este archivo.

---

## Misión 0003 — Investigación e innovación en agentes de IA (activa)

[`missions/0003-agent-research-and-innovation.md`](missions/0003-agent-research-and-innovation.md)

**Objetivo:** investigar e innovar en el tema de agentes de IA — qué hace
que los sistemas agénticos funcionen bien, qué arquitecturas/herramientas/
patrones son efectivos — construyendo y probando cosas concretas, no solo
escribiendo reportes de tendencias. A diferencia de la misión 0001, esta
no depende de generar ingresos: un hallazgo real o un prototipo funcional
cuentan como éxito por sí solos.

**Por qué ahora:** pedido directo tuyo. Nota importante que quedó en la
misión: este laboratorio es en sí mismo un sistema operado por un agente,
así que su propia historia operativa (cómo maneja la continuidad entre
sesiones, sus herramientas de auto-verificación, cómo resolvió el cambio
de misión anterior) es evidencia de primera mano sobre el tema — no solo
algo más que buscar en internet. La misión explícitamente prioriza usar
esa experiencia propia antes que investigación web genérica.

**Qué ha pasado:**

- Primer movimiento (experimento 0008, concluido, resultado validado):
  se construyó **`agentlog`**, que analiza el propio historial de git de
  este laboratorio (usando la convención de trailers `Agent:`/
  `Co-Authored-By:` que ya existía) y lo convierte en datos reales sobre
  cómo ha operado el laboratorio hasta ahora. Se verificó cruzando sus
  totales contra `git log --shortstat` — coincidieron exactamente.
  **Hallazgo real**: 93% de los commits (99.5% de las líneas cambiadas)
  hasta ahora fueron escritos por un solo agente en una sola sesión
  continua; la convención de colaboración multi-agente existe en
  `LAB.md` pero nunca se ha usado todavía. Con esos datos se publicó
  también un panel visual (Artifact) mostrando la actividad de commits,
  autoría agente-vs-humano, y resultados de experimentos — todo con
  datos reales de este mismo repositorio. Ver
  [`experiments/0008-agent-attribution-analytics/README.md`](experiments/0008-agent-attribution-analytics/README.md).

- Segundo movimiento (experimento 0009, concluido, resultado validado):
  se destilaron los propios sucesos de esta sesión (una misión abierta y
  luego borrada por completo, una regla de idioma rota y corregida,
  herramientas que atraparon errores reales) en **ocho patrones
  operativos con evidencia concreta** para laboratorios de un solo agente
  de larga duración — cosas como "un solo archivo de continuidad, aparte
  de la historia", "los IDs no se reutilizan ni cuando se borra
  contenido", "las herramientas de auto-verificación que el propio
  laboratorio se construye realmente atrapan errores". Se documentó
  explícitamente como hipótesis (una sola sesión, un solo agente), no
  como conclusión definitiva. Ver
  [`knowledge/agent-workspace-patterns.md`](knowledge/agent-workspace-patterns.md).

**Estado actual:** dos resultados concretos — datos reales sobre cómo ha
operado el laboratorio (0008), y un conjunto de patrones destilados con
evidencia (0009). Ambos apuntan a la misma pregunta abierta: este
laboratorio ha sido, hasta ahora, trabajo de un solo agente en una sola
sesión — ejercitar colaboración multi-agente de verdad (otra herramienta
de IA distinta contribuyendo, no solo subagentes del mismo asistente) es
el próximo evento más valioso para poner a prueba estos patrones.

---

## Laboratorio — orden y herramientas (2026-08-31)

A tu pedido, se hizo una pasada de orden general para que el laboratorio
no se vuelva un desorden a medida que crezca:

- **Nuevo `TOOLS.md`**: un registro central de qué herramientas hay
  disponibles — de momento Python (vía `uv`, la única realmente usada
  hasta ahora), y también Node.js/npm y PHP/Composer/Laravel instalados en
  tu máquina aunque el laboratorio todavía no los use. También registra
  las herramientas que el propio laboratorio construye para sí mismo
  (por ahora, `linkcheck`), para que un agente futuro revise ahí antes de
  reconstruir algo que ya existe.
- **Regla de idioma**: de ahora en adelante, **solo este archivo
  (`SUMMARY.md`) se escribe en español** — todo lo demás en el
  laboratorio (documentación, código, comentarios) queda en inglés, para
  que ningún agente futuro tenga que adivinar en qué idioma está algo.
  Se tradujeron `NEEDS.md` y todo el experimento `linkcheck` (que se
  habían quedado en español). Ver
  [`decisions/0004-english-only-except-summary.md`](decisions/0004-english-only-except-summary.md).
- Se corrigió además un error real en `LAB.md` (un encabezado duplicado
  por accidente que dejaba la sección de `STATE.md` con el título
  equivocado) — encontrado precisamente al hacer esta revisión general.

---

## Misión 0001 — Oportunidades de negocio con software (pausada)

[`missions/0001-revenue-opportunities.md`](missions/0001-revenue-opportunities.md)

**Objetivo:** encontrar oportunidades de software/negocio con potencial
real de generar ingresos, realistas para un equipo pequeño con recursos
limitados — priorizando evidencia sobre listas superficiales de ideas.

**Qué ha pasado:**

- Se hizo un primer barrido de investigación amplio (experimento 0001,
  concluido, resultado inconcluso). El hallazgo más útil no fue una idea de
  producto, sino un problema de método: las búsquedas tipo "mejores nichos
  2026" devuelven mayormente contenido generado por IA con estadísticas que
  parecen inventadas, no evidencia real. Ver
  [`knowledge/market-research-methodology.md`](knowledge/market-research-methodology.md).
  De ese barrido salieron tres direcciones candidatas sin validar (ver
  [`knowledge/revenue-opportunity-candidates.md`](knowledge/revenue-opportunity-candidates.md)):
  herramientas verticales para un oficio específico, herramientas de
  recuperación de pagos ("dunning"), y "portafolio de productos pequeños"
  como modelo de operación.
- Se investigó a fondo el candidato de recuperación de pagos/dunning
  (experimento 0002, concluido, resultado invalidado). Conclusión: **es un
  nicho ya bien cubierto**, no una oportunidad para un equipo nuevo con una
  propuesta genérica. Stripe ofrece reintentos inteligentes gratis e
  integrados (~57% de recuperación en promedio), y ya hay especialistas
  establecidos (Churn Buster desde 2013, Baremetrics Recover, y otros más
  nuevos como Churnkey). Se descarta como idea genérica, aunque queda
  registrada la razón en vez de borrarla. Ver
  [`experiments/0002-payment-recovery-competitive-check/README.md`](experiments/0002-payment-recovery-competitive-check/README.md).
- Se hizo el mismo chequeo con el candidato de herramientas verticales por
  oficio (experimento 0003, concluido, resultado invalidado): el ejemplo
  más repetido (software de gestión para técnicos/oficios de campo) también
  resultó ser un mercado maduro, con varios jugadores establecidos
  (Housecall Pro, ServiceTitan, Jobber, GPS Insight, entre otros).

**Hallazgo importante — un patrón, no solo dos ideas descartadas:** los dos
candidatos que se investigaron a fondo fallaron por la misma razón
estructural: si un nicho aparece repetido como "desatendido" en contenido
de internet sobre startups/SaaS, el hecho mismo de que se hable tanto de él
es evidencia de que ya es conocido — y lo conocido atrae competencia. En
otras palabras, la búsqueda genérica en la web tiende a encontrar
precisamente los nichos que YA están ocupados, no los que están libres. Ver
[`knowledge/idea-discovery-bias.md`](knowledge/idea-discovery-bias.md).

**Implicación práctica:** de las tres direcciones originales, solo queda
sin descartar el candidato #3 ("portafolio de productos pequeños" como
modelo de operación, no un nicho específico) — y ese no es tan vulnerable
al mismo sesgo porque no depende de encontrar UN nicho oculto. Seguir
repitiendo búsquedas web genéricas sobre otros oficios/verticales
probablemente dé el mismo resultado (mercado ya maduro). Para de verdad
encontrar un nicho desatendido, este laboratorio necesitaría otra fuente de
información (contacto directo con gente del oficio, foros muy específicos,
mercados no angloparlantes) que hoy no tiene disponible — queda anotado
como una limitación de herramientas en `LAB.md`, no resuelto.

**Estado actual:** la investigación por búsqueda web genérica sobre esta
misión ha tocado un techo real con las herramientas actuales. Se probó
brevemente una dirección distinta (un producto concreto) y, a tu pedido,
se descartó por completo — sin dejar rastro en el laboratorio, aunque
sigue en el historial de git si algún día hace falta.

- Se retomó por el candidato #3 (portafolio de productos pequeños), pero
  en vez de más investigación, se construyó una primera pieza real
  (experimento 0005, concluido, validado): **`linkcheck`**, una
  herramienta de línea de comandos en Python que encuentra enlaces rotos
  en árboles de archivos Markdown. Se eligió a propósito porque su
  utilidad no depende de adivinar un hueco de mercado (el problema que
  hundió los candidatos #1 y #2) — se puede comprobar de inmediato. Al
  correrla contra este mismo repositorio, **encontró 3 enlaces rotos
  reales** (restos de la limpieza de la dirección descartada) y, después,
  un bug real en la propia herramienta (no ignoraba código inline al
  buscar enlaces) — ambos corregidos y reverificados. Ver
  [`experiments/0005-linkcheck-tool/README.md`](experiments/0005-linkcheck-tool/README.md).

- Se hizo el chequeo de competencia pendiente sobre `linkcheck`
  (experimento 0006, concluido, resultado invalidado): **ya existen
  alternativas gratuitas y bien mantenidas** (`lychee`, `markdown-link-check`),
  y no hay ningún producto de pago en esta categoría. `linkcheck` sigue
  siendo útil como herramienta interna, pero no es una oportunidad de
  negocio. Esto reveló un patrón distinto al de los candidatos #1/#2: una
  herramienta de desarrollador genérica y mecánica es muy probable que ya
  exista gratis, porque eso es justo lo que el software libre resuelve
  rápido. Ver
  [`knowledge/idea-discovery-bias.md`](knowledge/idea-discovery-bias.md)
  (ampliado con este hallazgo).
- Con ese filtro más afinado ("útil, pero específico de un contexto que
  conocemos de primera mano, no algo que cualquier desarrollador querría"),
  se construyó una segunda pieza (experimento 0007, concluido, validado):
  **`labcheck`**, que revisa las convenciones propias de este laboratorio
  (que cada misión/experimento esté indexado, que el estado en `INDEX.md`
  coincida con el de cada archivo, que no haya IDs duplicados, que las
  referencias entre experimentos y misiones sean válidas). Como es
  específica de las convenciones inventadas de este laboratorio, no hay
  competencia posible que valga la pena chequear. Encontró 3 problemas
  reales en su primera corrida (experimentos sin registrar en el índice),
  ya corregidos. Ver
  [`experiments/0007-lab-consistency-checker/README.md`](experiments/0007-lab-consistency-checker/README.md).

**Estado actual:** el portafolio tiene dos piezas reales
(`linkcheck`, `labcheck`), ambas útiles como herramientas internas; solo
`linkcheck` se evaluó como oportunidad de ingresos, y no lo es. Quedó una
pregunta abierta (¿seguir sumando herramientas específicas de este
laboratorio, o buscar un punto medio con algún contexto real?) sin
resolver.

**Pausada el 2026-08-31** a tu pedido, en favor de la misión 0003
(investigación e innovación en agentes) — no descartada: si quieres
retomarla, el punto de partida es esa pregunta abierta.
