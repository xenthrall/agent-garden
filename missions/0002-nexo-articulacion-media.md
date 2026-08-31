---
id: 0002
title: "Nexo — gestión documental para articulación con la media (MVP)"
status: active
started: 2026-08-31
ended:
supersedes:
---

## Statement

Construir, de forma iterativa, el producto **Nexo**: una plataforma de
gestión educativa modular y multi-tenant para instituciones educativas
colombianas, sobre una base ya existente del operador llamada **Atlas**
(boilerplate Laravel con arquitectura modular, multi-tenancy,
autenticación/identidad, gestión de usuarios/accesos, e infraestructura
administrativa compartida).

Contexto proporcionado por el operador (documento "Nexo"):

> Nexo aims to provide a scalable platform for managing academic and
> administrative processes across different types of educational
> institutions. The product is designed as a collection of independent
> modules that can evolve according to the needs of each institution.
> Nexo is built on Atlas, which provides the underlying platform
> capabilities [...] Nexo focuses on the educational domain while Atlas
> remains responsible for the underlying technical foundation.

Relación Atlas → Nexo:

```text
Atlas
└── Nexo
    ├── Document Management   <- MVP inicial (esta misión)
    ├── Academic Management
    ├── Enrollment
    ├── Scheduling
    ├── Attendance
    └── Future educational modules
```

**El MVP inicial de Nexo, y el foco de esta misión, es Gestión Documental
para Articulación con la Media** (secondary education articulation
document management): permitir que un colegio registre, organice,
consulte y haga seguimiento a la documentación de estudiantes durante el
proceso de articulación (p. ej. con el SENA u otras instituciones que
ofrecen articulación con la media técnica).

Idea de producto tal como la describió el operador: un colegio adquiere
el sistema; un instructor/profesor entra a un panel desde el cual puede
consultar y descargar los documentos necesarios de sus estudiantes para
articularlos con una institución (p. ej. el SENA exige unos ~6 documentos
para articular un estudiante de grado décimo a un técnico) — y esa lista
de documentos requeridos **varía según la institución articuladora**, no
es fija.

## Why

El operador ya tiene conocimiento de dominio de primera mano, un
boilerplate técnico (Atlas, Laravel) y convicción sobre esta dirección —
justo el tipo de input que
[NEEDS.md](../NEEDS.md) había señalado como faltante para superar el
sesgo de descubrimiento encontrado en la [misión 0001](0001-revenue-opportunities.md)
(ver [knowledge/idea-discovery-bias.md](../knowledge/idea-discovery-bias.md)).
Esta misión reemplaza temporalmente el modo "investigar oportunidades" por
un modo "construir un producto concreto ya validado por conocimiento de
dominio real".

## Scope / non-goals

- El trabajo de esta misión en el laboratorio es **prototipar, no
  construir el producto final**. El operador fue explícito: el prototipo
  en este repositorio busca dar la noción de qué es útil, para
  después portarlo a Atlas/Nexo (Laravel) — no es el código de producción.
- El prototipo se construye en **Python** (con `uv`), no en Laravel/PHP ni
  Node — esas herramientas (Laravel vía Composer, npm/Node) están
  disponibles en el equipo del operador pero son para la implementación
  final en Atlas, fuera de este laboratorio.
- Alcance funcional del MVP a prototipar:
  - Gestión de "convenios" de articulación (SENA u otra institución), cada
    uno con su propia lista configurable de documentos requeridos — ver
    [knowledge/sena-articulacion-documentos.md](../knowledge/sena-articulacion-documentos.md).
  - Registro de estudiantes por convenio/cohorte.
  - Seguimiento del estado de cada documento por estudiante (pendiente /
    cargado / validado / rechazado).
  - Panel para que un instructor/profesor consulte el estado de
    documentación de sus estudiantes y suba/descargue documentos.
- Explícitamente fuera de alcance en el prototipo (son responsabilidad de
  Atlas, no de Nexo ni de este prototipo): multi-tenancy real, autenticación
  robusta, gestión de usuarios/roles a nivel de plataforma, facturación,
  y los módulos futuros de Nexo (académico, matrícula, horarios,
  asistencia, calificaciones, etc.) — mencionados en el documento del
  operador como fases posteriores, no como parte de este MVP.
- Validar con instituciones educativas reales (mencionado en el documento
  del operador como parte del MVP) está fuera del alcance de lo que este
  laboratorio puede hacer directamente — ver
  [NEEDS.md](../NEEDS.md) sobre limitaciones de contacto con usuarios
  reales.

## Progress log

- 2026-08-31: Misión abierta. Investigación rápida sobre documentos reales
  exigidos por el SENA para articulación, para no inventar datos —
  ver [knowledge/sena-articulacion-documentos.md](../knowledge/sena-articulacion-documentos.md).
  Primer experimento propuesto:
  [0004 — prototipo de gestión documental](../experiments/0004-nexo-articulacion-prototype/README.md).
- 2026-08-31: Experimento 0004 concluido (validado). Prototipo funcional en
  Python (`uv` + Streamlit + SQLite): convenios con lista configurable de
  documentos requeridos, estudiantes, y estado de documento por estudiante
  (pendiente/cargado/validado/rechazado). El modelo de cuatro entidades
  representó el caso real (SENA + un convenio distinto) sin ajustes.
  Servidor verificado arrancando sin errores (headless + `curl` + log),
  aunque sin verificación visual en navegador (herramienta no disponible —
  ver [NEEDS.md](../NEEDS.md)). Ver experimento para limitaciones
  conocidas (sin auth real, single-tenant, sin auditoría) y próximos pasos
  al portar a Atlas.

## Outcome

No concluida — el prototipo del MVP inicial (gestión documental) está
validado; queda pendiente decidir con el operador si se itera más el
prototipo o se pasa directamente a implementación en Atlas.
