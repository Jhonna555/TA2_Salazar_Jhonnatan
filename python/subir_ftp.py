
# =========================================================
# SANTA CLARA GARDENS
# Trabajo Autónomo 2 - Programación de Middleware
# Autor: Jhonnatan Salazar
# Transferencia de archivos mediante FTP
# =========================================================

import os
from pathlib import Path
from ftplib import FTP, all_errors, error_perm

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parents[1]

load_dotenv(BASE_DIR / ".env")


# Directorios que se pueden transferir.
CARPETAS_PERMITIDAS = (
    "css",
    "images",
    "js",
    "pages",
    "python",
    "sql",
    "docs"
)

# Archivos principales del proyecto.
ARCHIVOS_PRINCIPALES = (
    "index.html",
    "app.py",
    "README.md",
    ".gitignore",
    ".env.example"
)

# Elementos que no deben transferirse.
EXCLUIDOS = {
    ".env",
    ".venv",
    ".git",
    "__pycache__",
    ".vscode",
    ".idea"
}


def obtener_archivos():
    """Selecciona los archivos permitidos del proyecto."""

    for nombre in ARCHIVOS_PRINCIPALES:

        archivo = BASE_DIR / nombre

        if archivo.is_file():
            yield archivo

    for carpeta in CARPETAS_PERMITIDAS:

        ruta = BASE_DIR / carpeta

        if not ruta.exists():
            continue

        for archivo in ruta.rglob("*"):

            if not archivo.is_file():
                continue

            relativa = archivo.relative_to(BASE_DIR)

            if any(
                parte in EXCLUIDOS
                for parte in relativa.parts
            ):
                continue

            if archivo.name.startswith(".env"):
                continue

            if archivo.suffix.lower() in (
                ".pyc", ".log", ".bak", ".mdf", ".ldf"
            ):
                continue

            yield archivo


def crear_directorio(ftp, ruta):
    """Crea directorios remotos cuando no existen."""

    ftp.cwd("/")

    for parte in ruta.split("/"):

        if not parte:
            continue

        try:
            ftp.cwd(parte)

        except error_perm:
            ftp.mkd(parte)
            ftp.cwd(parte)


def subir_proyecto():
    """Transfiere el proyecto mediante el protocolo FTP."""

    host = os.getenv("FTP_HOST")
    puerto = int(os.getenv("FTP_PORT", "21"))
    usuario = os.getenv("FTP_USER")
    password = os.getenv("FTP_PASSWORD")
    destino = os.getenv("FTP_REMOTE_DIR", "/")

    if not host or not usuario or not password:
        raise ValueError(
            "Las credenciales FTP no están configuradas."
        )

    # Esta implementación utiliza FTP local sin cifrado.
    if host not in ("127.0.0.1", "localhost", "::1"):
        raise ValueError(
            "Utiliza FTPS para servidores remotos."
        )

    total = 0

    print("=" * 55)
    print("SANTA CLARA GARDENS - TRANSFERENCIA FTP")
    print("=" * 55)

    with FTP(timeout=30) as ftp:

        # Conexión con el servidor.
        ftp.connect(host, puerto)

        # Autenticación.
        ftp.login(usuario, password)

        ftp.set_pasv(True)

        print("Conexión FTP exitosa.")
        print("Servidor:", host)
        print("Puerto:", puerto)
        print("-" * 55)

        # Transferencia de los archivos.
        for archivo in obtener_archivos():

            relativa = archivo.relative_to(BASE_DIR)

            carpeta_remota = (
                destino.rstrip("/")
                + "/"
                + relativa.parent.as_posix()
            )

            crear_directorio(ftp, carpeta_remota)

            with archivo.open("rb") as contenido:

                respuesta = ftp.storbinary(
                    f"STOR {archivo.name}",
                    contenido
                )

            print(
                f"[OK] {relativa.as_posix()}"
                f" - {respuesta}"
            )

            total += 1

        print("-" * 55)
        print("Transferencia finalizada correctamente.")
        print("Total de archivos enviados:", total)

    return total


if __name__ == "__main__":

    try:
        subir_proyecto()

    except (ValueError, *all_errors) as error:

        print("Error en la transferencia FTP:", error)

        raise SystemExit(1)
