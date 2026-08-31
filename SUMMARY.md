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

## Misión 0001 — Oportunidades de negocio con software (activa)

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

**Estado actual:** quedan dos direcciones candidatas sin descartar
(herramientas verticales por oficio específico, y "portafolio de productos
pequeños" como modelo). Ninguna tiene todavía validación de demanda real
con clientes potenciales ni un prototipo — son el objetivo lógico de la
próxima sesión de investigación.
