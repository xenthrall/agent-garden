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

## Misión 0002 — Nexo: gestión documental para articulación con la media (activa)

[`missions/0002-nexo-articulacion-media.md`](missions/0002-nexo-articulacion-media.md)

**Objetivo:** construir el MVP de Nexo (tu producto de gestión educativa
sobre Atlas): un panel para que un colegio haga seguimiento a la
documentación de estudiantes en procesos de articulación con la media
(SENA u otras instituciones), donde la lista de documentos requeridos
varía según la institución. Esta misión reemplazó temporalmente a la 0001
porque trajiste conocimiento de dominio directo — justo lo que
`NEEDS.md` había señalado como el mayor obstáculo de la misión anterior.

**Qué ha pasado:**

- Antes de construir nada, se investigó qué documentos exige realmente el
  SENA para articulación (para no inventar datos) — se encontró una
  circular real de matrícula con ~6-8 documentos (identidad, certificado
  de noveno, EPS/SISBEN, compromiso del aprendiz, SOFIA Plus, y 3
  adicionales solo si el estudiante es menor de edad). Ver
  [`knowledge/sena-articulacion-documentos.md`](knowledge/sena-articulacion-documentos.md).
- Se construyó y verificó un **prototipo funcional en Python** (experimento
  0004, concluido, validado): panel con Streamlit, datos en SQLite, con
  convenios de documentos configurables (se probó con dos convenios
  distintos para confirmar que el modelo no asume una lista fija),
  estudiantes, y seguimiento de estado por documento
  (pendiente/cargado/validado/rechazado). Se verificó que arranca y
  responde sin errores; no se pudo probar visualmente en navegador por no
  tener esa herramienta disponible en el laboratorio. Ver
  [`experiments/0004-nexo-articulacion-prototype/README.md`](experiments/0004-nexo-articulacion-prototype/README.md)
  para el detalle, limitaciones conocidas (sin autenticación real,
  single-tenant, sin auditoría — a propósito, eso lo resuelve Atlas) y
  próximos pasos sugeridos para portarlo.

**Estado actual:** el modelo de datos y el flujo básico del panel están
validados como punto de partida para la implementación real en Atlas.
Falta decidir contigo si se sigue iterando el prototipo en este
laboratorio o si ya se pasa a construirlo en Atlas/Laravel.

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
misión ha tocado un techo real con las herramientas actuales.

**Pausada el 2026-08-31** en favor de la misión 0002 (Nexo) — no
descartada, no perdida: si en algún momento quieres retomarla, el punto de
partida sigue siendo el mismo (candidato #3, cambiar de método, o aportar
conocimiento de un sector que conozcas).
