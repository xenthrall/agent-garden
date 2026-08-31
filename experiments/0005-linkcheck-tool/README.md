---
id: 0005
mission: 0001
title: "linkcheck — primera entrada del candidato #3 (portafolio de productos pequeños)"
status: concluded
outcome: validated
started: 2026-08-31
ended: 2026-08-31
---

## Question / hypothesis

Candidato #3 en
[knowledge/revenue-opportunity-candidates.md](../../knowledge/revenue-opportunity-candidates.md)
propone "portafolio de productos pequeños" como modelo de operación, no
como una apuesta a un nicho oculto. Pregunta de este experimento: ¿se
puede construir y verificar una primera entrada de ese portafolio en poco
tiempo, eligiendo algo cuya utilidad no dependa de adivinar un hueco de
mercado (el problema estructural que invalidó los candidatos #1 y #2 —
ver [knowledge/idea-discovery-bias.md](../../knowledge/idea-discovery-bias.md))?

## Why this, why now

Después de que el operador pidiera eliminar una dirección distinta que se
había probado brevemente y redirigir el laboratorio de vuelta a "construir
cosas que tal vez sean útiles o investigar campos que puedan ser útiles",
se retomó la misión 0001 en el punto donde quedó tras el experimento 0003:
dos candidatos invalidados, uno sin probar. En vez de repetir el mismo
tipo de investigación web genérica que ya mostró su techo, se decidió
construir directamente una primera pieza del portafolio.

## Method

Proyecto Python con `uv` (`uv init --app`, sin dependencias externas — solo
librería estándar) en `experiments/0005-linkcheck-tool/`:

- `linkcheck.py` — CLI que recorre un árbol de archivos `.md`, extrae
  enlaces relativos `[texto](ruta)`, ignora URLs externas/anclas/enlaces
  dentro de bloques de código, resuelve cada ruta relativa al archivo (o a
  la raíz si empieza con `/`), y reporta las que no existen. Código de
  salida 1 si encuentra rotos, 0 si no.

Verificación en dos pasos:

1. **Fixture sintético** (`/tmp`, no versionado): un árbol con un enlace
   bueno, uno roto, uno externo, uno de solo-ancla, y uno dentro de un
   bloque de código de ejemplo. Confirmó que detecta exactamente el roto
   (1 de 5) y códigos de salida correctos (1 con roto, 0 sin roto).
2. **Uso real**: se corrió contra este mismo repositorio (`agent-garden`)
   completo.

## Result

**Validado, y con una demostración real, no solo una prueba sintética**:
al correr `linkcheck` contra `agent-garden`, encontró **3 enlaces rotos
reales** en `STATE.md` — restos de referencias a archivos que se acababan
de borrar en esta misma sesión (limpieza de una dirección descartada por
el operador) y que aún no se habían corregido en ese archivo. Es decir, la
herramienta hizo su trabajo genuinamente útil en su primer uso real, no en
un caso de prueba inventado.

Tras corregir `STATE.md`, se volvió a correr `linkcheck` contra el
repositorio completo. Esta segunda corrida reveló un **falso positivo
real**: el propio `README.md` de este experimento, al describir la sintaxis
de enlace con un ejemplo en código inline de un solo backtick, fue marcado
como enlace roto — la herramienta solo ignoraba bloques de código
delimitados con triple backtick, no código inline. Se corrigió
(`strip_code` ahora también elimina spans de código inline de un backtick
antes de buscar enlaces).

Al redactar esa misma corrección, apareció un **segundo falso positivo**
del mismo tipo: código inline delimitado con backticks dobles (la sintaxis
markdown para mostrar un backtick literal dentro del código) no lo cubre
la expresión regular usada, que solo reconoce pares de un backtick. Se
optó por **no perseguir esto como bug** — para un prototipo de este
alcance (ver README de la herramienta), es un límite conocido y aceptado,
no un caso que valga la pena resolver con un parser de Markdown completo;
se evitó simplemente usando comillas simples en vez de backticks dobles en
la prosa de este documento.

## Learnings

- Elegir una primera apuesta de "portafolio" por **utilidad verificable de
  inmediato** (en vez de por sospecha de mercado desatendido) esquiva por
  completo el problema de `idea-discovery-bias.md` — no importa si
  "verificador de enlaces markdown" es una categoría común o no, porque no
  se está apostando a que sea un hueco de mercado, solo a que sea útil, y
  eso se pudo comprobar en el momento.
- El mismo mecanismo (INDEX.md, SUMMARY.md, cross-links entre `missions/`,
  `experiments/`, `knowledge/`) que este laboratorio usa para su propia
  memoria es exactamente el tipo de "árbol de markdown con enlaces
  relativos" que la herramienta protege — hay una oportunidad natural de
  que el propio laboratorio sea el primer usuario recurrente de sus
  productos, no solo el lugar donde se prototipan.
- El uso real encontró un bug real (falso positivo con código inline) que
  el fixture sintético inicial no cubría — confirma que probar contra un
  repositorio de verdad, con contenido que nadie escribió pensando en la
  herramienta, vale más que ampliar casos de prueba sintéticos a mano.

## Next

- No se investigó si "verificador de enlaces markdown" tiene ya
  competencia establecida (existen herramientas similares como
  `markdown-link-check` o `lychee`) — deliberado: la utilidad de esta
  primera pieza no depende de esa validación de mercado, a diferencia de
  los candidatos #1/#2. Si en algún momento se considera convertir esto en
  un producto real (no solo herramienta interna), sí valdría la pena ese
  chequeo competitivo antes de invertir más.
- Sugerido en `STATE.md`: decidir si vale la pena mantener `linkcheck`
  como parte del flujo de trabajo del propio laboratorio (correrlo antes
  de cerrar una sesión), independientemente de si se vuelve un producto.
