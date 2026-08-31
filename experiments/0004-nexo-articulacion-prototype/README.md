---
id: 0004
mission: 0002
title: "Nexo — prototipo de gestión documental para articulación con la media"
status: concluded
outcome: validated
started: 2026-08-31
ended: 2026-08-31
---

## Question / hypothesis

¿Qué modelo de datos y flujo básico necesita el módulo de "Gestión
Documental para Articulación con la Media" del MVP de Nexo (ver
[misión 0002](../../missions/0002-nexo-articulacion-media.md))? Concretamente:
¿alcanza con modelar "convenio → lista configurable de documentos
requeridos → estudiante → estado de cada documento" para representar el
caso real (SENA y otras instituciones, con listas de documentos que
varían, incluyendo documentos exclusivos para menores de edad)?

## Why this, why now

El operador dio la dirección de producto directamente (Nexo/Atlas) junto
con la descripción funcional del MVP: un panel donde un instructor
consulta y descarga los documentos de sus estudiantes para articularlos,
con la lista de documentos variando según la institución. Pidió
explícitamente un prototipo en Python, aclarando que es solo para dar
"la noción de lo que sea útil" antes de portarlo a Atlas (Laravel). Antes
de construir, se investigó la lista real de documentos que exige el SENA
(no inventarla) — ver
[knowledge/sena-articulacion-documentos.md](../../knowledge/sena-articulacion-documentos.md).

## Method

Proyecto Python gestionado con `uv` (`uv init --app`, `uv add streamlit`),
en este mismo directorio:

- `models.py` — capa de datos con `sqlite3` puro (sin ORM, deliberado por
  simplicidad de prototipo): tablas `convenios`, `tipos_documento`
  (documentos requeridos por convenio, con bandera `solo_menores_edad`),
  `estudiantes`, `documentos_estudiante` (estado por estudiante/documento:
  pendiente/cargado/validado/rechazado). Incluye `seed_if_empty()` con dos
  convenios de ejemplo — uno con la lista real investigada del SENA (8
  documentos, 3 de ellos solo para menores de edad) y otro con una lista
  distinta y más corta, a propósito, para no dejar la lista hardcodeada
  como si fuera universal.
- `app.py` — panel Streamlit: selector de convenio, pestaña de resumen
  (lista de documentos requeridos + tabla de avance por estudiante) y
  pestaña de ficha de estudiante (subida de archivo por documento,
  cambio de estado a validado/rechazado, barra de progreso).

Verificación realizada (no solo "se ve bien"):

1. Lógica de datos probada de forma aislada por consola (`uv run python
   -c ...`): sembrado, cálculo de documentos por estudiante respetando
   `solo_menores_edad` (una estudiante mayor de edad recibe 5 de 8
   documentos SENA en vez de 8, correctamente excluyendo los 3 exclusivos
   de menores), actualización de estado y cálculo de porcentaje completo
   (2 de 8 documentos listos → 25%, correcto).
2. Servidor real levantado en modo headless (`uv run streamlit run app.py
   --server.headless true`), verificado con `curl` (HTTP 200 en la raíz,
   `ok` en `/_stcore/health`) y revisión del log del proceso (sin errores
   ni tracebacks). No se pudo verificar visualmente en navegador (sin esa
   herramienta disponible en este laboratorio — ver
   [NEEDS.md](../../NEEDS.md)), así que esta es una verificación de que
   arranca y responde correctamente, no una validación de UX.

## Result

**Validado**: el modelo de cuatro entidades (convenio → tipo de documento
→ estudiante → documento de estudiante) representa el caso real sin
necesitar ajustes durante la construcción, incluyendo la variación por
institución y la regla de "solo si es menor de edad" que surgió de la
investigación del SENA. El panel funcional cubre el flujo que describió
el operador: un instructor selecciona un convenio, ve qué documentos
faltan por estudiante, y puede cargar/validar/rechazar cada documento.

Limitaciones conocidas del prototipo (intencionales, no bugs — quedan
para la implementación real en Atlas):

- Sin autenticación real (cualquiera que abra el panel ve todo).
- Single-tenant (un solo colegio implícito) — Atlas resuelve
  multi-tenancy.
- Archivos guardados en disco local sin ningún control de acceso ni
  almacenamiento seguro.
- Sin auditoría de quién cambió el estado de un documento ni cuándo, más
  allá del timestamp `actualizado`.

## Learnings

- El modelo de datos base (convenio con documentos configurables,
  documento con bandera de aplicabilidad como "solo menores de edad") es
  el punto de partida recomendado para el módulo real en Atlas/Nexo — no
  hace falta un modelo más complejo para este alcance de MVP.
- Vale la pena que "documento requerido" sea una entidad propia del
  convenio (no una lista fija en código), porque la investigación de
  dominio confirmó que varía por institución — si se hubiera hardcodeado
  una sola lista, no habría servido para el segundo convenio de ejemplo.
- El estado de documento necesita al menos 4 valores (pendiente / cargado
  / validado / rechazado), no solo un booleano "subido o no" — la
  distinción entre "cargado" y "validado" importa porque alguien
  (instructor/coordinador) debe revisar el documento antes de darlo por
  válido.

## Next

Sugerido para cuando se retome esta misión o se porte a Atlas:

- Definir en Atlas si "convenio" debe modelarse como una entidad
  reutilizable entre colegios (catálogo de instituciones articuladoras
  con sus plantillas de documentos) o si cada colegio define los suyos
  desde cero — el prototipo no tomó esa decisión, solo modeló un convenio
  por colegio.
- Decidir el flujo de notificación (¿el sistema avisa al estudiante o
  acudiente qué falta?) — no estaba en el alcance descrito por el
  operador y no se prototipó.
- Si se sigue iterando el prototipo antes de portar a Atlas: agregar un
  segundo rol (coordinador que solo valida, vs. instructor que solo
  carga) sería el siguiente paso lógico de UX, ya insinuado por la
  distinción cargado/validado en el modelo actual.
