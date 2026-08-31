---
title: Documentos requeridos — articulación media técnica SENA (Colombia)
sources: [external web research 2026-08-31, see citations below]
updated: 2026-08-31
---

## Qué es

La "articulación con la media" es un programa del SENA (Colombia) mediante
el cual estudiantes de grados 10° y 11° cursan, dentro de su colegio, un
técnico del SENA en paralelo al bachillerato, obteniendo doble titulación.
El colegio debe tener un convenio vigente con una regional del SENA;
requisitos institucionales incluyen infraestructura adecuada, pago de ARL
para los aprendices, y cumplimiento de SG-SST (resolución 0312 de 2019).
Fuente: [sena.edu.co — Articulación con la Media](https://www.sena.edu.co/es-co/formacion/Paginas/articulacionMedia.aspx),
[proyecto de resolución del manual de articulación (SENA, PDF)](https://www.sena.edu.co/es-co/transparencia/ProyectoNorma/proy_res_manual_articul_con_la_media_y_deroga_res_1113.pdf).

Requisito del estudiante: haber cursado y aprobado noveno grado, y estar
matriculado en un colegio con convenio activo.

## Documentos típicos de matrícula (SENA, vía articulación)

Reconstruido a partir de una circular real de matrícula ("Circular -
Matrículas SENA - 9°", tecnicopiloto.edu.co) y fuentes secundarias
coincidentes — **tratar como ejemplo representativo, no como lista oficial
universal**: varía por regional/centro SENA y por convenio específico, tal
como anticipó el operador del laboratorio.

1. Fotocopia del documento de identidad del estudiante, ampliada al 150%
   y legible.
2. Certificado de noveno grado / constancia de estudio vigente.
3. Certificado de afiliación a EPS o SISBEN vigente.
4. Formato de Compromiso del Aprendiz SENA, diligenciado y firmado.
5. Registro/inscripción en la plataforma SOFIA Plus del SENA.
6. Si el estudiante es menor de edad (caso típico en grado 10°-11°):
   - Fotocopia ampliada y legible del documento de identidad del
     acudiente/padre de familia.
   - Formato de autorización de tratamiento de datos, firmado por el
     acudiente.
   - Copia del registro civil de nacimiento del estudiante.

Esto coincide con lo que describió el operador ("como 6 documentos"),
con la variación adicional de menor/mayor de edad.

## Cómo aplica al prototipo (Nexo)

Este listado se usó como el "convenio" de ejemplo por defecto en
[experimento 0004](../experiments/0004-nexo-articulacion-prototype/README.md).
El modelo de datos del prototipo trata la lista de documentos requeridos
como **configurable por convenio**, precisamente porque esta investigación
confirma que la lista varía según la institución articuladora (SENA vs.
otras) y según si el estudiante es menor de edad — no debe quedar
hardcodeada como una única lista universal, ni en el prototipo ni en la
futura implementación en Atlas/Nexo.

## Fuentes

- [sena.edu.co — Articulación con la Media / Doble titulación](https://www.sena.edu.co/es-co/formacion/Paginas/articulacionMedia.aspx)
- [Proyecto de resolución — manual de articulación con la media (SENA, PDF)](https://www.sena.edu.co/es-co/transparencia/ProyectoNorma/proy_res_manual_articul_con_la_media_y_deroga_res_1113.pdf)
- Circular "Matrículas SENA - 9°" (tecnicopiloto.edu.co) — circular escolar
  real citando documentos de matrícula.
- Contenido secundario/blog coincidente (requisitos y documentos de
  articulación, varios colegios) — tratado como corroborante, no como
  fuente primaria, consistente con
  [knowledge/market-research-methodology.md](market-research-methodology.md).
