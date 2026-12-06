# Modelo de datos — Santa Clara Gardens

**Autor:** Jhonnatan Salazar  
**Asignatura:** Programación de Middleware y Seguridad de la Base de Datos  
**Actividad:** Trabajo Autónomo 1

## 1. Modelo conceptual

La empresa administra productos (rosas), sus categorías, ofertas temporales, noticias institucionales y consultas que podría recibir de clientes. El modelo se ha diseñado para ejemplificar operaciones CRUD y una base de datos relacional. **La página entregada es informativa y no está conectada a estas tablas.**

## 2. Entidades y atributos

| Entidad | Clave primaria (PK) | Atributos principales | Claves foráneas (FK) |
|---|---|---|---|
| `empresa` | `id_empresa` | nombre, eslogan, localidad, descripcion | — |
| `categoria` | `id_categoria` | nombre, descripcion | — |
| `producto` | `id_producto` | nombre, descripcion, imagen, disponible | `id_empresa`, `id_categoria` |
| `oferta` | `id_oferta` | titulo, descripcion, fecha_inicio, fecha_fin, activa | `id_producto` |
| `consulta` | `id_consulta` | nombre_cliente, correo, asunto, mensaje, fecha_registro, estado | `id_empresa` |
| `noticia` | `id_noticia` | titulo, contenido, fecha_publicacion, publicada | `id_empresa` |

## 3. Relaciones y cardinalidades

1. **Empresa (1) — (N) Producto:** una empresa ofrece varios productos; cada producto pertenece a una empresa.
2. **Categoría (1) — (N) Producto:** una categoría clasifica varios productos; cada producto tiene una categoría.
3. **Producto (1) — (N) Oferta:** un producto puede aparecer en distintas ofertas históricas; cada oferta destaca un producto.
4. **Empresa (1) — (N) Consulta:** una empresa puede recibir varias consultas; cada consulta se dirige a una empresa.
5. **Empresa (1) — (N) Noticia:** una empresa puede publicar varias noticias; cada noticia pertenece a una empresa.

**Participación:** todas las entidades subordinadas requieren su FK (`NOT NULL`); las entidades principales pueden tener cero registros subordinados. Las cardinalidades completas son `Empresa (1) — Producto (0..N)`, `Categoría (1) — Producto (0..N)`, `Producto (1) — Oferta (0..N)`, `Empresa (1) — Consulta (0..N)` y `Empresa (1) — Noticia (0..N)`.

## 4. Diagrama entidad-relación (notación pata de cuervo)

Puedes visualizar el diagrama con la vista previa Mermaid de Visual Studio Code o en un editor compatible.

```mermaid
erDiagram
    EMPRESA ||--o{ PRODUCTO : ofrece
    CATEGORIA ||--o{ PRODUCTO : clasifica
    PRODUCTO ||--o{ OFERTA : aparece_en
    EMPRESA ||--o{ CONSULTA : recibe
    EMPRESA ||--o{ NOTICIA : publica

    EMPRESA {
      int id_empresa PK
      varchar nombre
      varchar eslogan
      varchar localidad
      text descripcion
    }
    CATEGORIA {
      int id_categoria PK
      varchar nombre
      varchar descripcion
    }
    PRODUCTO {
      int id_producto PK
      int id_empresa FK
      int id_categoria FK
      varchar nombre
      text descripcion
      varchar imagen
      boolean disponible
    }
    OFERTA {
      int id_oferta PK
      int id_producto FK
      varchar titulo
      text descripcion
      date fecha_inicio
      date fecha_fin
      boolean activa
    }
    CONSULTA {
      int id_consulta PK
      int id_empresa FK
      varchar nombre_cliente
      varchar correo
      varchar asunto
      text mensaje
      timestamp fecha_registro
      varchar estado
    }
    NOTICIA {
      int id_noticia PK
      int id_empresa FK
      varchar titulo
      text contenido
      date fecha_publicacion
      boolean publicada
    }
```

## 5. Integridad de datos

- Las PK son autoincrementales y únicas.
- Las FK representan las relaciones, con `ON UPDATE CASCADE` y `ON DELETE RESTRICT` para prevenir borrados accidentales.
- `categoria.nombre` es único; el nombre de producto es único dentro de la empresa.
- `oferta` impide fechas de fin anteriores a las de inicio mediante `CHECK` (SQL Server.0.16+).
- Las entradas de ejemplo son académicas y no equivalen a publicaciones comerciales reales.

## 6. CRUD

| Operación | Instrucción | Ejemplo del proyecto |
|---|---|---|
| Create | `INSERT INTO` | Crear una rosa de prueba |
| Read | `SELECT ... JOIN` | Listar rosa con categoría |
| Update | `UPDATE ... WHERE` | Actualizar descripción y disponibilidad |
| Delete | `DELETE ... WHERE` | Eliminar rosa de prueba |

El archivo `sql/02_operaciones_crud.sql` muestra las cuatro operaciones, consultas adicionales y una transacción de demostración protegida con `ROLLBACK`.

## 7. Normalización del modelo relacional (1FN, 2FN y 3FN)

La rúbrica del Trabajo Autónomo 1 asigna **3 puntos** a la normalización. Se verifica el diseño mediante dependencias funcionales y ejemplos de anomalías evitadas. Se usa la definición habitual de normalización de una base relacional; no se afirma normalización de órdenes superiores sin probarla.

### Primera forma normal (1FN)

Cada tabla tiene clave primaria y cada columna contiene un solo valor del dominio declarado; no se almacenan grupos repetidos ni listas de valores separados por comas. Por ejemplo, una fila de `producto` representa una variedad y usa un único `id_categoria`. Si una empresa ofrece siete variedades, se registran siete filas en `producto`, en lugar de siete columnas `producto1`, `producto2`, etc.

### Segunda forma normal (2FN)

Las seis tablas tienen una clave primaria **simple** (`id_empresa`, `id_categoria`, `id_producto`, `id_oferta`, `id_consulta`, `id_noticia`). Por lo tanto, todos sus atributos no clave dependen de toda la clave primaria y no existen dependencias parciales respecto de una clave primaria compuesta. Por ejemplo, en `producto`, `nombre`, `descripcion`, `imagen`, `disponible`, `id_empresa` e `id_categoria` se identifican por `id_producto`.

### Tercera forma normal (3FN)

Se evitan dependencias transitivas entre atributos no clave. La etiqueta del color/categoría **no está duplicada** dentro de `producto`: se guarda únicamente `id_categoria` y se obtiene `categoria.nombre` mediante `JOIN`. Tampoco se repite `empresa.nombre` dentro de `producto`, `consulta` o `noticia`, ni `producto.nombre` dentro de `oferta`.

| Dependencia funcional principal | Tabla que la conserva | Prevención de anomalías |
|---|---|---|
| `id_empresa → nombre, eslogan, localidad, descripcion` | `empresa` | Cambiar el eslogan una sola vez |
| `id_categoria → nombre, descripcion` | `categoria` | Cambiar el nombre de una categoría sin actualizar productos |
| `id_producto → id_empresa, id_categoria, nombre, descripcion, imagen, disponible` | `producto` | Evitar repetir categorías o datos de empresa |
| `id_oferta → id_producto, titulo, descripcion, fecha_inicio, fecha_fin, activa` | `oferta` | Mantener ofertas históricas sin duplicar datos del producto |
| `id_consulta → id_empresa, nombre_cliente, correo, asunto, mensaje, fecha_registro, estado` | `consulta` | Mantener cada mensaje como registro independiente |
| `id_noticia → id_empresa, titulo, contenido, fecha_publicacion, publicada` | `noticia` | Evitar repetir la descripción institucional por noticia |

**Ejemplo de mejora concreta:** en una versión preliminar `producto` tenía tanto `id_categoria` como `color='Rojo'`, mientras `categoria.nombre='Rojo'`. Esto abría la posibilidad de inconsistencias al actualizar solo una de las columnas. En la versión entregable se elimina `producto.color` y se obtiene el valor mediante una consulta relacional.

```sql
SELECT p.id_producto, p.nombre, c.nombre AS color_categoria
FROM producto AS p
INNER JOIN categoria AS c ON c.id_categoria = p.id_categoria;
```

**Restricciones de integridad:** `PRIMARY KEY` para identificar registros, `FOREIGN KEY` para referencias válidas, `NOT NULL` para campos obligatorios, `UNIQUE` para evitar nombres de categoría duplicados y `CHECK` para rangos válidos de fechas en ofertas. Las cardinalidades pueden verificarse en el diagrama y en las restricciones SQL.

**Alcance:** el presente análisis asume que una variedad corresponde a una categoría cromática y que los demás atributos describen a su entidad; si la aplicación evolucionara hacia múltiples colores por variedad, se introduciría una relación muchos-a-muchos con tabla intermedia. La web informativa muestra datos estáticos de ejemplo, independientes del script SQL.
