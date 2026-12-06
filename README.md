# Trabajo Autónomo 2 — Santa Clara Gardens

**Estudiante:** Jhonnatan Salazar  
**Asignatura:** Programación de Middleware y Seguridad de la Base de Datos  
**Docente:** Iveth Tello Hidalgo  
**Fecha:** 6 de diciembre de 2026  
**Universidad:** Universidad Internacional del Ecuador (UIDE)

## Descripción
Continuación del TA1: portal de rosas con ocho secciones. Flask integra el formulario de contacto con SQL Server mediante pyodbc, envía un acuse por SMTP con STARTTLS y consume OpenWeatherMap mediante HTTP y JSON. El script FTP transfiere el proyecto a FileZilla Server local. El catálogo continúa utilizando `js/datos.js`; no consulta SQL Server en tiempo real.

## Estructura
- `app.py`: rutas públicas y API REST.
- `pages/`, `css/`, `js/`, `images/`: interfaz web.
- `python/`: conexión, contacto, correo, clima, FTP, gestor CRUD y dependencias.
- `sql/`: scripts de creación de la base y la tabla Contacto.
- `docs/`: modelo E/R, diagrama e informe académico.

## Instalación en Windows
Requisitos: Python (probado con 3.14), Git, SQL Server 2017 o posterior, SSMS y Microsoft ODBC Driver 18 para SQL Server. Para correo y clima se necesita Internet; para FTP, FileZilla Server local.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r python/requirements.txt
Copy-Item .env.example .env
```
Si PowerShell impide activar el entorno, ejecutar `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`. No sobrescribir un `.env` ya configurado.

## Base de datos y configuración
1. Ejecutar `sql/01_crear_base_datos.sql` y luego `sql/02_crear_tabla_contacto.sql` en SSMS. La base se llama `ta1_santa_clara`.
2. Verificar que Santa Clara Gardens tenga `id_empresa=1` (valor empleado por el módulo de contacto).
3. Ajustar `DB_SERVER` a la instancia local; la conexión usa autenticación de Windows. El certificado se acepta para desarrollo local.
4. Configurar `SMTP_USER` y `SMTP_PASSWORD` con una contraseña de aplicación de Gmail, `OPENWEATHER_API_KEY` y coordenadas `WEATHER_LAT=0.05`, `WEATHER_LON=-78.18` (aproximadas).
5. Para FTP configurar `FTP_HOST=127.0.0.1`, `FTP_PORT=21`, `FTP_USER`, `FTP_PASSWORD`, `FTP_REMOTE_DIR=/`. Crear usuario local con permisos Read + Write sobre `C:\FTP_TA2`, permitir FTP convencional únicamente en loopback.

```powershell
python python/conexion.py
python python/api_clima.py
python app.py
```
Abrir http://127.0.0.1:5000/ . No utilizar Live Server para probar las API.

## API y pruebas
- `POST /api/contacto`: JSON con `nombre`, `email`, `mensaje`. HTTP 201 si se guarda, 400 ante validación fallida y 500 ante error de almacenamiento. `correo_enviado` indica si SMTP funcionó; un fallo SMTP no revierte el registro.
- `GET /api/clima`: HTTP 200 con temperatura, humedad, descripción, viento, icono y fecha; 503 ante fallo del servicio externo.
- Consultar `SELECT * FROM dbo.Contacto ORDER BY id_contacto DESC;` en SSMS para verificar persistencia.
- `python python/subir_ftp.py`: transfiere los archivos permitidos con `ftplib`, excluyendo credenciales y entorno virtual.

## Seguridad y alcance
No publicar `.env`, contraseñas, datos personales de contactos, `.venv` ni archivos de caché. SQL parametrizado, validación de entrada y STARTTLS para correo. Flask en modo debug y FTP sin cifrado se reservan para pruebas locales; no constituyen un despliegue productivo. El enlace del correo apunta a localhost y solo funciona en la máquina anfitriona. Para producción usar servidor WSGI, HTTPS, FTPS y certificado válido, permisos mínimos y controles antiabuso.

## Documentación y repositorio
- [Modelo entidad-relación](docs/modelo_entidad_relacion.md)
- [Diagrama E/R](docs/modelo_er.png)
- [Informe TA2](docs/Informe_TA2_Salazar_Jhonnatan.pdf)
- Repositorio: https://github.com/Jhonna555/TA2_Salazar_Jhonnatan
