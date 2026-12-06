
import os
from pathlib import Path

import pyodbc
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")


def obtener_conexion():
    """Establece una conexión con SQL Server."""

    driver = os.getenv(
        "DB_DRIVER", "ODBC Driver 18 for SQL Server"
    )
    servidor = os.getenv("DB_SERVER", r"localhost\SQLEXPRESS")
    base_datos = os.getenv("DB_NAME", "ta1_santa_clara")

    cadena = (
        f"DRIVER={{{driver}}};"
        f"SERVER={servidor};"
        f"DATABASE={base_datos};"
        "Trusted_Connection=yes;"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
    )

    return pyodbc.connect(cadena, timeout=5)


if __name__ == "__main__":
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("SELECT DB_NAME()")

        print("Conexión exitosa con SQL Server.")
        print("Base de datos:", cursor.fetchone()[0])

        cursor.close()
        conexion.close()

    except pyodbc.Error as error:
        print("Error de conexión:", error)
