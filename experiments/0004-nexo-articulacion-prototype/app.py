"""Prototipo: panel de instructor para gestion documental de articulacion
con la media (Nexo, experimento 0004). Ver README.md de este experimento
para alcance y contexto.

Ejecutar con: uv run streamlit run app.py
"""

from pathlib import Path

import streamlit as st

import models

st.set_page_config(page_title="Nexo — Articulación con la media", layout="wide")

models.init_db()
models.seed_if_empty()

UPLOADS_DIR = Path(__file__).parent / "data" / "uploads"
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

ESTADO_EMOJI = {
    "pendiente": "⚪ Pendiente",
    "cargado": "🟡 Cargado (sin validar)",
    "validado": "🟢 Validado",
    "rechazado": "🔴 Rechazado",
}

st.title("Nexo — Articulación con la media")
st.caption(
    "Prototipo exploratorio (experimento 0004) — panel de instructor para "
    "consultar y hacer seguimiento a la documentación de estudiantes en "
    "procesos de articulación. No es el producto final; el objetivo es "
    "validar el modelo de datos y el flujo antes de portarlo a Atlas/Nexo."
)

convenios = models.listar_convenios()
convenio_labels = {c["id"]: f"{c['nombre']} ({c['institucion']})" for c in convenios}

with st.sidebar:
    st.header("Convenio de articulación")
    convenio_id = st.selectbox(
        "Selecciona el convenio",
        options=list(convenio_labels.keys()),
        format_func=lambda cid: convenio_labels[cid],
    )
    st.caption(
        "La lista de documentos requeridos depende del convenio "
        "seleccionado — no es una lista fija. Ver "
        "knowledge/sena-articulacion-documentos.md en el laboratorio."
    )

tipos = models.tipos_documento_por_convenio(convenio_id)
estudiantes = models.estudiantes_por_convenio(convenio_id)

tab_resumen, tab_estudiante = st.tabs(["Resumen del convenio", "Ficha de estudiante"])

with tab_resumen:
    st.subheader("Documentos requeridos en este convenio")
    st.table(
        [
            {
                "#": t["orden"],
                "Documento": t["nombre"],
                "Solo si es menor de edad": "Sí" if t["solo_menores_edad"] else "No",
            }
            for t in tipos
        ]
    )

    st.subheader("Avance por estudiante")
    filas = []
    for e in estudiantes:
        filas.append(
            {
                "Estudiante": e["nombre_completo"],
                "Grado": e["grado"],
                "Menor de edad": "Sí" if e["es_menor_edad"] else "No",
                "% documentación lista": models.porcentaje_completo(e["id"]),
            }
        )
    st.dataframe(filas, use_container_width=True, hide_index=True)

with tab_estudiante:
    if not estudiantes:
        st.info("Este convenio no tiene estudiantes registrados todavía.")
    else:
        estudiante_labels = {e["id"]: e["nombre_completo"] for e in estudiantes}
        estudiante_id = st.selectbox(
            "Estudiante",
            options=list(estudiante_labels.keys()),
            format_func=lambda eid: estudiante_labels[eid],
        )

        docs = models.documentos_de_estudiante(estudiante_id)
        completo = models.porcentaje_completo(estudiante_id)
        st.progress(completo / 100, text=f"{completo}% de la documentación lista")

        for doc in docs:
            with st.container(border=True):
                col_info, col_estado, col_accion = st.columns([3, 2, 3])

                with col_info:
                    st.markdown(f"**{doc['tipo_nombre']}**")
                    if doc["nombre_archivo"]:
                        st.caption(f"Archivo: {doc['nombre_archivo']}")

                with col_estado:
                    st.markdown(ESTADO_EMOJI[doc["estado"]])

                with col_accion:
                    archivo = st.file_uploader(
                        "Cargar documento",
                        key=f"upload_{doc['id']}",
                        label_visibility="collapsed",
                    )
                    if archivo is not None:
                        destino = UPLOADS_DIR / f"{estudiante_id}_{doc['tipo_documento_id']}_{archivo.name}"
                        destino.write_bytes(archivo.getvalue())
                        models.actualizar_estado_documento(doc["id"], "cargado", archivo.name)
                        st.success(f"Cargado: {archivo.name}")
                        st.rerun()

                    if doc["estado"] == "cargado":
                        b1, b2 = st.columns(2)
                        if b1.button("Validar", key=f"validar_{doc['id']}"):
                            models.actualizar_estado_documento(doc["id"], "validado")
                            st.rerun()
                        if b2.button("Rechazar", key=f"rechazar_{doc['id']}"):
                            models.actualizar_estado_documento(doc["id"], "rechazado")
                            st.rerun()
