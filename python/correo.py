
# =========================================================
# SANTA CLARA GARDENS
# Trabajo Autónomo 2 - Programación de Middleware
# Autor: Jhonnatan Salazar
# Módulo de envío de correo electrónico
# =========================================================

import os
import ssl
import smtplib

from pathlib import Path
from email.message import EmailMessage
from email.utils import formataddr
from dotenv import load_dotenv


# Cargar las variables de entorno.
load_dotenv(Path(__file__).resolve().parents[1] / ".env")


def enviar_acuse_recibido(nombre, email, id_contacto):
    """Envía un correo de confirmación al usuario."""

    servidor = os.getenv("SMTP_HOST", "smtp.gmail.com")
    puerto = int(os.getenv("SMTP_PORT", "587"))
    usuario = os.getenv("SMTP_USER")
    password = os.getenv("SMTP_PASSWORD")

    # Verificar que las credenciales estén configuradas.
    if not usuario or not password:
        raise ValueError(
            "Las credenciales SMTP no están configuradas."
        )

    # Construcción del correo electrónico.
    correo = EmailMessage()

    correo["Subject"] = (
        "Confirmación de contacto - Santa Clara Gardens"
    )

    correo["From"] = formataddr(
        ("Santa Clara Gardens", usuario)
    )

    correo["To"] = email

    correo.set_content(
        f"""Estimado/a {nombre}:

Gracias por contactar con Santa Clara Gardens.

Hemos recibido correctamente tu mensaje y nuestro
equipo atenderá tu solicitud lo antes posible.

Número de referencia: {id_contacto}

Agradecemos tu interés y la confianza depositada
en nuestra empresa.

Saludos cordiales,

Santa Clara Gardens
Tupigachi - Pedro Moncayo, Ecuador

http://127.0.0.1:5000/index.html

Este correo ha sido generado automáticamente.
"""
    )

    # Configuración de una conexión segura.
    contexto_ssl = ssl.create_default_context()

    # Conexión y envío mediante SMTP.
    with smtplib.SMTP(
        servidor, puerto, timeout=15
    ) as smtp:

        smtp.ehlo()
        smtp.starttls(context=contexto_ssl)
        smtp.ehlo()

        smtp.login(usuario, password)

        smtp.send_message(correo)

    return True
