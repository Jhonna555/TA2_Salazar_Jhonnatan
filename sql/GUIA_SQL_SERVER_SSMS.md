# Guía para SQL Server Management Studio (SSMS)

**Versión adaptada:** Microsoft SQL Server (T-SQL) + Python `pyodbc`.

## 1. Crear la base de datos
1. Abra SSMS y conéctese a su servidor SQL Server.
2. En **New Query**, abra `sql/01_crear_base_datos.sql`.
3. Ejecute **Execute (F5)**. Este archivo crea la base `ta1_santa_clara`, seis tablas y datos didácticos.
4. En el explorador de objetos, actualice **Databases** y expanda `ta1_santa_clara > Tables`.
5. Confirme las tablas: empresa, categoria, producto, oferta, consulta y noticia.

## 2. Abrir el sitio web
Desde Visual Studio Code, abra `index.html` con Live Server. Las siete páginas funcionan de forma independiente de SQL Server (el catálogo toma datos de `js/datos.js`). **El formulario de contacto no escribe en la base de datos**: es una demostración frontend.

## Aclaraciones
- SSMS es el programa de administración, mientras que **SQL Server** es el motor de datos.
- El diseño E/R y la normalización 1FN-3FN no requieren cambios: son independientes del motor.
