"""SANTA CLARA GARDENS - CRUD SQL SERVER CON PYTHON (pyodbc).
Autor: Jhonnatan Salazar | Complemento de la semana 3.
Conexión segura con parámetros y manejo de errores.
La web estática es independiente de este módulo.
"""
import os
from importlib import import_module

try:
    pyodbc = import_module("pyodbc")
    PyodbcError = pyodbc.Error
except ImportError:
    pyodbc = None

    class PyodbcError(Exception):
        """Error when the optional SQL Server driver package is unavailable."""


class GestorProductos:
    """CRUD de productos con conexión SQL Server usando ODBC."""

    def __init__(self):
        if pyodbc is None:
            raise PyodbcError("Instale la dependencia con: pip install pyodbc")
        driver = os.getenv("DB_DRIVER", "ODBC Driver 18 for SQL Server")
        servidor = os.getenv("DB_SERVER", r"localhost\SQLEXPRESS")
        base = os.getenv("DB_NAME", "ta1_santa_clara")
        # Windows Authentication por defecto; no se almacena contraseña.
        if os.getenv("DB_USER"):
            autenticacion = "UID={};PWD={};".format(
                os.environ["DB_USER"],
                os.getenv("DB_PASSWORD", "")
            )
        else:
            autenticacion = "Trusted_Connection=yes;"
        cadena = (f"DRIVER={{{driver}}};SERVER={servidor};DATABASE={base};"
                  f"{autenticacion}Encrypt=yes;TrustServerCertificate=yes;"
                  "Connection Timeout=5;")
        self.conexion = pyodbc.connect(cadena, autocommit=False)

    def listar(self):
        """READ: consulta productos junto con la categoría."""
        cursor = self.conexion.cursor()
        try:
            cursor.execute("""SELECT p.id_producto,p.nombre,c.nombre AS color_categoria,
                              p.disponible FROM dbo.producto p
                              JOIN dbo.categoria c ON c.id_categoria=p.id_categoria
                              ORDER BY p.nombre""")
            return [dict(zip([col[0] for col in cursor.description], row))
                    for row in cursor.fetchall()]
        finally:
            cursor.close()

    def crear(self, nombre, id_categoria, descripcion=""):
        """CREATE con parámetros ? (sin concatenación de valores)."""
        cursor = self.conexion.cursor()
        try:
            cursor.execute("""INSERT INTO dbo.producto(id_empresa,id_categoria,nombre,descripcion)
                            OUTPUT INSERTED.id_producto
                            VALUES ((SELECT TOP (1) id_empresa FROM dbo.empresa
                                     WHERE nombre=?),?,?,?)""",
                           "Santa Clara Gardens", id_categoria, nombre, descripcion)
            identificador = cursor.fetchone()[0]
            # Consume los resultados antes del COMMIT.
            self.conexion.commit()
            return identificador
        except Exception:
            self.conexion.rollback()
            raise
        finally:
            cursor.close()

    def actualizar(self, id_producto, nombre, descripcion):
        """UPDATE por clave primaria."""
        cursor = self.conexion.cursor()
        try:
            cursor.execute("""UPDATE dbo.producto SET nombre=?,descripcion=?
                            WHERE id_producto=?""", nombre, descripcion, id_producto)
            cantidad = cursor.rowcount
            self.conexion.commit()
            return cantidad
        except Exception:
            self.conexion.rollback()
            raise
        finally:
            cursor.close()

    def eliminar(self, id_producto):
        """DELETE por clave primaria (puede fallar ante una FK protegida)."""
        cursor = self.conexion.cursor()
        try:
            cursor.execute(
                "DELETE FROM dbo.producto WHERE id_producto=?",
                id_producto
            )
            cantidad = cursor.rowcount
            self.conexion.commit()
            return cantidad
        except Exception:
            self.conexion.rollback()
            raise
        finally:
            cursor.close()

    def cerrar(self):
        self.conexion.close()


def main():
    """Menú: while, if/elif/else, excepciones y POO."""
    gestor = GestorProductos()
    try:
        while True:
            print("\nSANTA CLARA GARDENS - MENÚ CRUD SQL SERVER")
            print("1. Listar | 2. Crear | 3. Actualizar | 4. Eliminar | 0. Salir")
            opcion = input("Opción: ").strip()
            try:
                if opcion == "1":
                    for producto in gestor.listar():
                        print(producto)
                elif opcion == "2":
                    nombre = input("Nombre: ").strip()
                    categoria = int(input("ID de categoría (consulte las categorías en SQL): "))
                    if not nombre or categoria < 1:
                        print("Datos inválidos.")
                        continue
                    print("Creado ID:", gestor.crear(nombre, categoria))
                elif opcion == "3":
                    identificador = int(input("ID del producto: "))
                    nombre = input("Nuevo nombre: ").strip()
                    descripcion = input("Nueva descripción: ").strip()
                    if not nombre:
                        print("El nombre es obligatorio.")
                        continue
                    print(
                        "Filas actualizadas:",
                        gestor.actualizar(identificador, nombre, descripcion)
                    )
                elif opcion == "4":
                    identificador = int(input("ID a eliminar: "))
                    if input("Confirmar eliminación escribiendo SI: ") == "SI":
                        print("Filas eliminadas:", gestor.eliminar(identificador))
                elif opcion == "0":
                    break
                else:
                    print("Selecciona una opción válida.")
            except (ValueError, PyodbcError) as error:
                print("Operación no completada:", error)
    finally:
        gestor.cerrar()


if __name__ == "__main__":
    try:
        main()
    except PyodbcError as error:
        print("No fue posible conectarse a SQL Server:", error)
