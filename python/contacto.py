
# =========================================================
# SANTA CLARA GARDENS
# Trabajo Autónomo 2 - Programación de Middleware
# Autor: Jhonnatan Salazar
# Módulo de almacenamiento de contactos
# =========================================================

import re
from .conexion import obtener_conexion


def validar_contacto(nombre, email, mensaje):
    """Valida los datos recibidos desde el formulario."""

    if not all(isinstance(v, str) for v in (nombre, email, mensaje)):
        raise ValueError("Los campos deben contener texto.")

    nombre = nombre.strip()
    email = email.strip()
    mensaje = mensaje.strip()

    if not 3 <= len(nombre) <= 100:
        raise ValueError(
            "El nombre debe tener entre 3 y 100 caracteres."
        )

    if len(email) > 160 or not re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+", email
    ):
        raise ValueError("Ingresa un correo electrónico válido.")

    if not 10 <= len(mensaje) <= 2000:
        raise ValueError(
            "El mensaje debe tener entre 10 y 2000 caracteres."
        )

    return nombre, email, mensaje


def guardar_contacto(nombre, email, mensaje):
    """Almacena un contacto en SQL Server."""

    nombre, email, mensaje = validar_contacto(
        nombre, email, mensaje
    )

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        consulta = """
            INSERT INTO dbo.Contacto
                (id_empresa, Nombre, Email, Mensaje)
            OUTPUT INSERTED.id_contacto
            VALUES (?, ?, ?, ?)
        """

        # Identificador de Santa Clara Gardens.
        id_empresa = 1

        # Consulta parametrizada para prevenir inyección SQL.
        cursor.execute(
            consulta,
            (id_empresa, nombre, email, mensaje)
        )

        id_contacto = cursor.fetchone()[0]

        conexion.commit()

        return id_contacto

    except Exception:
        conexion.rollback()
        raise

    finally:
        conexion.close()
