
# =========================================================
# SANTA CLARA GARDENS
# Trabajo Autónomo 2 - Programación de Middleware
# Autor: Jhonnatan Salazar
# Servidor de aplicaciones Flask
# =========================================================

from pathlib import Path

from flask import Flask, request, jsonify, send_from_directory

from python.contacto import guardar_contacto
from python.correo import enviar_acuse_recibido
from python.api_clima import obtener_clima, ErrorClima

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__, static_folder=None)

app.config["MAX_CONTENT_LENGTH"] = 32 * 1024


# =========================================================
# RUTAS DEL FRONTEND
# =========================================================

@app.route("/")
@app.route("/index.html")
def inicio():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/pages/<path:archivo>")
def paginas(archivo):
    return send_from_directory(BASE_DIR / "pages", archivo)


@app.route("/css/<path:archivo>")
def estilos(archivo):
    return send_from_directory(BASE_DIR / "css", archivo)


@app.route("/js/<path:archivo>")
def javascript(archivo):
    return send_from_directory(BASE_DIR / "js", archivo)


@app.route("/images/<path:archivo>")
def imagenes(archivo):
    return send_from_directory(BASE_DIR / "images", archivo)



# =========================================================
# API REST - CONTACTO
# =========================================================

@app.route("/api/contacto", methods=["POST"])
def registrar_contacto():

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "ok": False,
            "mensaje": "Los datos deben enviarse en formato JSON."
        }), 400

    try:

        nombre = datos.get("nombre", "")
        email = datos.get("email", "")
        mensaje = datos.get("mensaje", "")

        # Guardar primero en SQL Server.
        id_contacto = guardar_contacto(
            nombre, email, mensaje
        )

    except ValueError as error:

        return jsonify({
            "ok": False,
            "mensaje": str(error)
        }), 400

    except Exception:

        app.logger.exception(
            "Error al guardar el contacto."
        )

        return jsonify({
            "ok": False,
            "mensaje": "No fue posible guardar el mensaje."
        }), 500

    # Enviar el correo después de guardar el contacto.
    try:

        enviar_acuse_recibido(
            nombre.strip(),
            email.strip(),
            id_contacto
        )

        app.logger.info(
            "Acuse de recibido enviado. Contacto ID: %s",
            id_contacto
        )

        return jsonify({
            "ok": True,
            "mensaje": (
                "Tu mensaje se ha registrado correctamente. "
                "Hemos enviado una confirmación a tu correo."
            ),
            "id_contacto": id_contacto,
            "correo_enviado": True
        }), 201

    except Exception:

        app.logger.exception(
            "No se pudo enviar el correo del contacto ID: %s",
            id_contacto
        )

        return jsonify({
            "ok": True,
            "mensaje": (
                "Tu mensaje se ha registrado correctamente, "
                "pero no pudimos enviar el correo de confirmación."
            ),
            "id_contacto": id_contacto,
            "correo_enviado": False
        }), 201


# =========================================================
# API REST - CLIMA
# =========================================================

@app.route("/api/clima", methods=["GET"])
def consultar_clima():

    try:

        clima = obtener_clima()

        app.logger.info(
            "Consulta meteorológica realizada correctamente."
        )

        return jsonify({
            "ok": True,
            "clima": clima
        }), 200

    except ErrorClima as error:

        app.logger.warning(
            "Error en el servicio meteorológico: %s",
            error
        )

        return jsonify({
            "ok": False,
            "mensaje": str(error)
        }), 503

    except Exception:

        app.logger.exception(
            "Error interno al consultar el clima."
        )

        return jsonify({
            "ok": False,
            "mensaje": "No fue posible obtener el clima."
        }), 500


# =========================================================
# INICIO DEL SERVIDOR
# =========================================================

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
