"""Modelo de datos del prototipo, en SQLite via sqlite3 estandar (sin ORM).

Alcance deliberadamente minimo (ver experiments/0004.../README.md): un
colegio (single-tenant en el prototipo), convenios de articulacion con su
lista configurable de documentos requeridos, estudiantes por convenio, y
el estado de cada documento por estudiante.
"""

import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "nexo_prototype.db"

ESTADOS = ("pendiente", "cargado", "validado", "rechazado")


@contextmanager
def get_conn():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with get_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS convenios (
                id INTEGER PRIMARY KEY,
                nombre TEXT NOT NULL,
                institucion TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS tipos_documento (
                id INTEGER PRIMARY KEY,
                convenio_id INTEGER NOT NULL REFERENCES convenios(id),
                nombre TEXT NOT NULL,
                solo_menores_edad INTEGER NOT NULL DEFAULT 0,
                orden INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS estudiantes (
                id INTEGER PRIMARY KEY,
                convenio_id INTEGER NOT NULL REFERENCES convenios(id),
                nombre_completo TEXT NOT NULL,
                grado TEXT NOT NULL,
                es_menor_edad INTEGER NOT NULL DEFAULT 1
            );

            CREATE TABLE IF NOT EXISTS documentos_estudiante (
                id INTEGER PRIMARY KEY,
                estudiante_id INTEGER NOT NULL REFERENCES estudiantes(id),
                tipo_documento_id INTEGER NOT NULL REFERENCES tipos_documento(id),
                estado TEXT NOT NULL DEFAULT 'pendiente',
                nombre_archivo TEXT,
                actualizado TEXT,
                UNIQUE(estudiante_id, tipo_documento_id)
            );
            """
        )


def seed_if_empty():
    """Carga datos de ejemplo la primera vez, incluyendo dos convenios
    distintos para demostrar que la lista de documentos varia por
    institucion (hallazgo de knowledge/sena-articulacion-documentos.md)."""
    with get_conn() as conn:
        if conn.execute("SELECT COUNT(*) FROM convenios").fetchone()[0] > 0:
            return

        cur = conn.execute(
            "INSERT INTO convenios (nombre, institucion) VALUES (?, ?)",
            ("Tecnico en Sistemas - SENA 2026", "SENA"),
        )
        sena_id = cur.lastrowid

        cur = conn.execute(
            "INSERT INTO convenios (nombre, institucion) VALUES (?, ?)",
            ("Tecnico en Contabilidad - Institucion Aliada Local", "Otra institucion"),
        )
        otra_id = cur.lastrowid

        # Documentos SENA — ver knowledge/sena-articulacion-documentos.md
        sena_docs = [
            ("Fotocopia documento de identidad (150%)", 0, 1),
            ("Certificado de noveno grado", 0, 2),
            ("Certificado de afiliacion EPS o SISBEN", 0, 3),
            ("Formato de compromiso del aprendiz SENA", 0, 4),
            ("Constancia de registro en SOFIA Plus", 0, 5),
            ("Fotocopia documento de identidad del acudiente", 1, 6),
            ("Autorizacion de tratamiento de datos (acudiente)", 1, 7),
            ("Registro civil de nacimiento", 1, 8),
        ]
        for nombre, solo_menores, orden in sena_docs:
            conn.execute(
                "INSERT INTO tipos_documento (convenio_id, nombre, solo_menores_edad, orden) "
                "VALUES (?, ?, ?, ?)",
                (sena_id, nombre, solo_menores, orden),
            )

        # Convenio alterno con una lista mas corta y distinta -- a proposito,
        # para que el prototipo no asuma una unica lista universal.
        otra_docs = [
            ("Fotocopia documento de identidad", 0, 1),
            ("Certificado de estudio vigente", 0, 2),
            ("Formato de inscripcion propio de la institucion", 0, 3),
            ("Autorizacion de tratamiento de datos (acudiente)", 1, 4),
        ]
        for nombre, solo_menores, orden in otra_docs:
            conn.execute(
                "INSERT INTO tipos_documento (convenio_id, nombre, solo_menores_edad, orden) "
                "VALUES (?, ?, ?, ?)",
                (otra_id, nombre, solo_menores, orden),
            )

        estudiantes = [
            (sena_id, "Maria Fernanda Gomez", "10-A", 1),
            (sena_id, "Juan Esteban Rios", "10-A", 1),
            (sena_id, "Laura Camila Torres", "10-B", 0),
            (otra_id, "Andres Felipe Suarez", "11-A", 1),
            (otra_id, "Valentina Cardenas", "11-A", 0),
        ]
        for convenio_id, nombre, grado, es_menor in estudiantes:
            cur = conn.execute(
                "INSERT INTO estudiantes (convenio_id, nombre_completo, grado, es_menor_edad) "
                "VALUES (?, ?, ?, ?)",
                (convenio_id, nombre, grado, es_menor),
            )
            estudiante_id = cur.lastrowid
            tipos = conn.execute(
                "SELECT id, solo_menores_edad FROM tipos_documento WHERE convenio_id = ?",
                (convenio_id,),
            ).fetchall()
            for tipo in tipos:
                if tipo["solo_menores_edad"] and not es_menor:
                    continue
                conn.execute(
                    "INSERT INTO documentos_estudiante (estudiante_id, tipo_documento_id, estado) "
                    "VALUES (?, ?, 'pendiente')",
                    (estudiante_id, tipo["id"]),
                )


def listar_convenios():
    with get_conn() as conn:
        return conn.execute("SELECT * FROM convenios ORDER BY id").fetchall()


def tipos_documento_por_convenio(convenio_id):
    with get_conn() as conn:
        return conn.execute(
            "SELECT * FROM tipos_documento WHERE convenio_id = ? ORDER BY orden",
            (convenio_id,),
        ).fetchall()


def estudiantes_por_convenio(convenio_id):
    with get_conn() as conn:
        return conn.execute(
            "SELECT * FROM estudiantes WHERE convenio_id = ? ORDER BY nombre_completo",
            (convenio_id,),
        ).fetchall()


def documentos_de_estudiante(estudiante_id):
    with get_conn() as conn:
        return conn.execute(
            """
            SELECT de.*, td.nombre AS tipo_nombre, td.orden
            FROM documentos_estudiante de
            JOIN tipos_documento td ON td.id = de.tipo_documento_id
            WHERE de.estudiante_id = ?
            ORDER BY td.orden
            """,
            (estudiante_id,),
        ).fetchall()


def actualizar_estado_documento(documento_id, estado, nombre_archivo=None):
    assert estado in ESTADOS
    with get_conn() as conn:
        if nombre_archivo is not None:
            conn.execute(
                "UPDATE documentos_estudiante SET estado = ?, nombre_archivo = ?, "
                "actualizado = datetime('now') WHERE id = ?",
                (estado, nombre_archivo, documento_id),
            )
        else:
            conn.execute(
                "UPDATE documentos_estudiante SET estado = ?, actualizado = datetime('now') "
                "WHERE id = ?",
                (estado, documento_id),
            )


def porcentaje_completo(estudiante_id):
    with get_conn() as conn:
        row = conn.execute(
            """
            SELECT
                COUNT(*) AS total,
                SUM(CASE WHEN estado IN ('cargado', 'validado') THEN 1 ELSE 0 END) AS listos
            FROM documentos_estudiante
            WHERE estudiante_id = ?
            """,
            (estudiante_id,),
        ).fetchone()
        if not row["total"]:
            return 0
        return round(100 * row["listos"] / row["total"])
