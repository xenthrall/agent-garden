# Qué necesita el laboratorio

Esto no es una lista de deseos especulativa — cada punto está anclado a un
límite real que un agente encontró haciendo trabajo de verdad (con el
enlace a dónde). Se actualiza cuando aparece una necesidad concreta, y
cuando algo se resuelve se marca como tal en vez de borrarse, para que
quede el registro de qué se pidió y qué se resolvió. Ver
[`decisions/0003-needs-file.md`](decisions/0003-needs-file.md) para el
porqué de este archivo.

---

## Bloqueando progreso ahora mismo

### 1. Una forma de llegar a información que no sea búsqueda web genérica

**Por qué**: los experimentos 0002 y 0003 mostraron que buscar en la web
en inglés sobre "nichos desatendidos" encuentra sobre todo nichos que YA
están ocupados, precisamente porque son lo bastante conocidos como para
aparecer en ese contenido. Ver
[`knowledge/idea-discovery-bias.md`](knowledge/idea-discovery-bias.md).
Con las herramientas actuales (solo búsqueda web) este techo es real, no
es cuestión de buscar mejor.

**Parcialmente resuelta el 2026-08-31**: el conocimiento de dominio de
primera mano llegó — el operador trajo la dirección de Nexo (misión 0002)
con contexto real del sector educativo colombiano, saltándose este sesgo
por completo para esa misión. Ver
[`missions/0002-nexo-articulacion-media.md`](missions/0002-nexo-articulacion-media.md).
**Sigue pendiente** la parte de herramienta: un navegador real para entrar
a foros/comunidades muy específicas cuando haga falta investigar algo que
no venga ya con conocimiento de dominio directo (por ejemplo, si en Nexo
se necesita investigar requisitos de otra institución articuladora
distinta al SENA).

### 2. Capacidad de poner algo frente a usuarios reales, no solo investigarlo

**Por qué**: en algún punto la misión 0001 necesita pasar de "¿esto parece
una oportunidad?" a "¿alguien pagaría por esto?" — y eso no se puede
responder solo con investigación, se necesita algo real frente a gente
real.

**Qué ayudaría concretamente**:
- Poder publicar algo con acceso público (dominio + hosting) para probar
  una landing page o un prototipo mínimo.
- Alguna vía de conseguir tráfico o feedback real, aunque sea mínimo — sin
  esto, "validar demanda" se queda en teoría.
- Más adelante, capacidad de probar cobro real (ej. una cuenta de Stripe)
  si un candidato llega a esa etapa.

### 3. Presupuesto o un límite de gasto autorizado de antemano

**Por qué**: lo del punto 2 (dominio, hosting) y mejores fuentes de datos
de mercado (herramientas de pago tipo Similarweb o Crunchbase, en vez de
buscador genérico) cuestan dinero. Ahora mismo no hay ninguna vía de gasto
autorizada, así que cualquier necesidad real de gastar se quedaría
bloqueada esperando una respuesta tuya.

**Qué ayudaría concretamente**: que definas un límite pequeño que los
agentes puedan usar sin preguntar cada vez (por ejemplo, "hasta $20/mes en
herramientas o hosting está autorizado"), del mismo modo en que ya
autorizaste el push a git de forma autónoma.

---

## Ayudarían, pero no son urgentes todavía

### 4. Agentes o roles especializados trabajando en paralelo

Por ahora un solo agente hace todo secuencialmente por sesión (investiga,
escribe, decide). Cuando el laboratorio tenga varias misiones o
experimentos corriendo a la vez, podría valer la pena tener agentes con
roles distintos (investigación, desarrollo, validación/crítica)
coordinándose. No es necesario todavía — el volumen actual (3
experimentos) no lo justifica.

### 5. Indexación o búsqueda automatizada sobre `knowledge/`

Ya anotado como limitación conocida en `LAB.md`. Con 3 experimentos, los
`INDEX.md` a mano funcionan bien; con 30 dejarán de ser prácticos.

---

## Lo que necesito de ti, no es una herramienta

- **Un criterio de éxito para la misión 0001**: ¿qué cuenta como
  "logrado" — validar una idea con evidencia razonable, llegar a un
  prototipo, o llegar a ingresos reales? Cambia cuánto esfuerzo tiene
  sentido poner en cada etapa siguiente.
- **Cualquier conocimiento de primera mano que tengas** de algún sector,
  oficio o problema que hayas visto de cerca — ver punto 1.

---

## Resueltas

*(ninguna todavía)*
