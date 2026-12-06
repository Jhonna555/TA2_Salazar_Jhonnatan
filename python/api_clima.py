
# =========================================================
# SANTA CLARA GARDENS
# Trabajo Autónomo 2 - Programación de Middleware
# Autor: Jhonnatan Salazar
# Módulo de consumo de API OpenWeatherMap
# =========================================================

import os
from pathlib import Path

import requests
from dotenv import load_dotenv


# Cargar las variables de entorno.
load_dotenv(Path(__file__).resolve().parents[1] / ".env")


class ErrorClima(Exception):
    """Excepción personalizada para el servicio de clima."""
    pass


def obtener_clima():
    """Consulta el clima actual mediante OpenWeatherMap."""

    api_key = os.getenv("OPENWEATHER_API_KEY")
    latitud = os.getenv("WEATHER_LAT")
    longitud = os.getenv("WEATHER_LON")

    # Verificar la configuración.
    if not api_key or not latitud or not longitud:
        raise ErrorClima(
            "Las variables de OpenWeatherMap no están configuradas."
        )

    url = "https://api.openweathermap.org/data/2.5/weather"

    # Parámetros de la solicitud HTTP.
    parametros = {
        "lat": latitud,
        "lon": longitud,
        "appid": api_key,
        "units": "metric",
        "lang": "es"
    }

    try:

        # Consumir el servicio web externo.
        respuesta = requests.get(
            url,
            params=parametros,
            timeout=10
        )

        # Controlar errores específicos de la API.
        if respuesta.status_code == 401:
            raise ErrorClima(
                "API Key incorrecta o todavía no activada."
            )

        if respuesta.status_code == 404:
            raise ErrorClima(
                "No se encontró información de la ubicación."
            )

        if respuesta.status_code == 429:
            raise ErrorClima(
                "Se alcanzó el límite de consultas de la API."
            )

        respuesta.raise_for_status()

        # Convertir la respuesta JSON en un diccionario.
        datos = respuesta.json()

        # Extraer los datos meteorológicos solicitados.
        clima = {
            "ubicacion": "Tupigachi, Ecuador",
            "temperatura": datos["main"]["temp"],
            "humedad": datos["main"]["humidity"],
            "descripcion": datos["weather"][0]["description"],
            "viento": datos["wind"]["speed"],
            "icono": datos["weather"][0]["icon"],
            "fecha_actualizacion": datos["dt"]
        }

        return clima

    except requests.exceptions.Timeout:

        raise ErrorClima(
            "El servicio de clima tardó demasiado en responder."
        ) from None

    except requests.exceptions.ConnectionError:

        raise ErrorClima(
            "No fue posible conectar con OpenWeatherMap."
        ) from None

    except requests.exceptions.RequestException:

        raise ErrorClima(
            "Error al consultar el servicio meteorológico."
        ) from None

    except (KeyError, IndexError, ValueError, TypeError):

        raise ErrorClima(
            "La API devolvió datos con un formato inesperado."
        ) from None


# =========================================================
# PRUEBA INDEPENDIENTE DEL MÓDULO
# =========================================================

if __name__ == "__main__":

    try:

        clima = obtener_clima()

        print("Consulta realizada correctamente.")
        print("-" * 40)
        print("Ubicación:", clima["ubicacion"])
        print("Temperatura:", clima["temperatura"], "°C")
        print("Humedad:", clima["humedad"], "%")
        print("Descripción:", clima["descripcion"])
        print("Viento:", clima["viento"], "m/s")

    except ErrorClima as error:

        print("Error:", error)
