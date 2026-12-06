# TRABAJO AUTÓNOMO 1 — SANTA CLARA GARDENS

**Estudiante:** Jhonnatan Salazar  
**Asignatura:** Programación de Middleware y Seguridad de la Base de Datos  
**Actividad:** Trabajo Autónomo 1  
**Docente:** Iveth Tello Hidalgo  
**Fecha:** 15 de noviembre de 2026

## 1. Descripción

Portal web informativo y receptivo para Santa Clara Gardens, con siete secciones: Home, Empresa, Productos, Oferta del mes, Localización, Contacto y Noticias. Implementa HTML5, CSS3, JavaScript, DOM y jQuery, acompañado de un modelo entidad-relación y scripts SQL para operaciones CRUD. El logotipo vectorial de esta versión es una adaptación académica creada para la entrega.

## 2. Estructura de carpetas

```text
TA1_Salazar_Jhonnatan/
├── index.html                     # Home
├── pages/
│   ├── empresa.html               # Descripción, servicios, horarios
│   ├── productos.html             # Catálogo con búsqueda y filtros
│   ├── oferta.html                # Variedad destacada
│   ├── localizacion.html          # Ubicación general
│   ├── contacto.html              # Validación de formulario
│   └── noticias.html              # Tarjetas dinámicas
├── css/
│   ├── styles.css                 # Estilos generales
│   └── responsive.css             # Media queries
├── js/
│   ├── jquery.min.js              # jQuery local
│   ├── datos.js                   # Catálogo informativo
│   └── main.js                    # Interacciones DOM/jQuery
├── images/                        # Logo vectorial y fotografías
├── sql/
│   ├── 01_crear_base_datos.sql    # DDL + datos de ejemplo
│
├── docs/
│   ├── modelo_entidad_relacion.md # Entidades, atributos y relaciones
│   ├── modelo_er.png              # Diagrama visual
│
├── python/
│   ├── gestor_productos.py        # Complemento opcional semana 3
│   └── requirements.txt
```

## 3. Cómo ejecutar la página web

**Opción A, la más sencilla:** abrir `index.html` en Chrome, Edge o Firefox. La librería jQuery se entrega dentro de `js/`, por lo que no es necesaria una conexión a Internet para el catálogo y sus interacciones. El enlace de Maps sí requiere Internet.

**Opción B, recomendada para presentar:** abrir la carpeta en Visual Studio Code y ejecutar Live Server sobre `index.html`. Como alternativa, desde esta carpeta ejecutar:

```bash
python -m http.server 8000
```

Luego ingresar a `http://localhost:8000/`.

## 4. Cómo ejecutar la base de datos

1. Instalar SQL Server.0.16 o superior y utilizar SQL Server Workbench u otro cliente compatible.
2. Ejecutar el contenido de `sql/01_crear_base_datos.sql` para crear seis tablas y registros de prueba.
3. Revisar `docs/modelo_entidad_relacion.md` para identificar PK, FK y cardinalidades, además de la demostración de 1FN, 2FN y 3FN en la sección 7 de la documentación.

**Importante:** el catálogo visual se carga de `js/datos.js`; no consulta SQL Server en tiempo real. Para integrar ambos sistemas en producción haría falta una API backend, autenticación y validación en el servidor. No se simula esa conexión.

## 5. Python opcional: conceptos de la semana 3

El archivo `python/gestor_productos.py` es un complemento separado que demuestra programación procedimental y modular, estructuras `if/elif/else`, bucle `while`, POO (clase `GestorProductos`) y adaptador pyodbc. No es indispensable para el sitio informativo.

```bash
python -m pip install -r python/requirements.txt
```

Antes de ejecutar `python python/gestor_productos.py`, se deben definir las variables `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD` y `DB_NAME` según el servidor local. No se incluyen contraseñas. **Atención:** el menú sí puede modificar datos reales; usar una base de datos de prueba.

## 6. Evidencias por tema

| Semana | Conceptos de la materia | Archivos que los demuestran |
|---|---|---|
| 1 — Web Interface | HTML5, etiquetas semánticas, JavaScript, DOM, jQuery, diseño receptivo | `index.html`, `pages/`, `css/`, `js/main.js` |
| 2 — Diseño de BDD | Entidades, atributos, relaciones, cardinalidades, SQL y CRUD | `docs/modelo_entidad_relacion.md`, `docs/modelo_er.png`, `sql/` |
| 3 — Python | Estructuras de control, funciones, POO, acceso a datos mediante adaptador | `python/gestor_productos.py` (ampliación opcional) |


## 7. Créditos de recursos

- Fotografías y librería jQuery: material aportado por el estudiante.
- Los ejemplos de contenido y datos SQL son de uso académico.
