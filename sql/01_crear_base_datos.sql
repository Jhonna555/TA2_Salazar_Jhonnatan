-- ============================================================
-- SANTA CLARA GARDENS | TRABAJO AUTÓNOMO 1
-- Autor: Jhonnatan Salazar
-- Motor: Microsoft SQL Server (ejecutar en SSMS)
-- Crea esquema de demostración; no modifica otras bases de datos.
-- ============================================================
USE master;
GO
IF DB_ID(N'ta1_santa_clara') IS NULL
    CREATE DATABASE ta1_santa_clara;
GO
USE ta1_santa_clara;
GO

-- 1 EMPRESA : N PRODUCTOS / CONSULTAS / NOTICIAS
IF OBJECT_ID(N'dbo.empresa', N'U') IS NULL
CREATE TABLE dbo.empresa (
    id_empresa INT IDENTITY(1,1) PRIMARY KEY,
    nombre NVARCHAR(120) NOT NULL,
    eslogan NVARCHAR(250) NOT NULL,
    localidad NVARCHAR(150) NOT NULL,
    descripcion NVARCHAR(MAX) NULL
);
GO
IF OBJECT_ID(N'dbo.categoria', N'U') IS NULL
CREATE TABLE dbo.categoria (
    id_categoria INT IDENTITY(1,1) PRIMARY KEY,
    nombre NVARCHAR(60) NOT NULL UNIQUE,
    descripcion NVARCHAR(250) NULL
);
GO
-- 1 CATEGORIA : N PRODUCTOS
IF OBJECT_ID(N'dbo.producto', N'U') IS NULL
CREATE TABLE dbo.producto (
    id_producto INT IDENTITY(1,1) PRIMARY KEY,
    id_empresa INT NOT NULL,
    id_categoria INT NOT NULL,
    nombre NVARCHAR(120) NOT NULL,
    descripcion NVARCHAR(MAX) NULL,
    imagen NVARCHAR(150) NULL,
    disponible BIT NOT NULL CONSTRAINT df_producto_disponible DEFAULT (1),
    CONSTRAINT fk_producto_empresa FOREIGN KEY (id_empresa) REFERENCES dbo.empresa(id_empresa),
    CONSTRAINT fk_producto_categoria FOREIGN KEY (id_categoria) REFERENCES dbo.categoria(id_categoria),
    CONSTRAINT uq_producto_nombre_empresa UNIQUE (id_empresa, nombre)
);
GO
-- 1 PRODUCTO : N OFERTAS HISTÓRICAS
IF OBJECT_ID(N'dbo.oferta', N'U') IS NULL
CREATE TABLE dbo.oferta (
    id_oferta INT IDENTITY(1,1) PRIMARY KEY,
    id_producto INT NOT NULL,
    titulo NVARCHAR(140) NOT NULL,
    descripcion NVARCHAR(MAX) NULL,
    fecha_inicio DATE NOT NULL,
    fecha_fin DATE NOT NULL,
    activa BIT NOT NULL CONSTRAINT df_oferta_activa DEFAULT (1),
    CONSTRAINT fk_oferta_producto FOREIGN KEY (id_producto) REFERENCES dbo.producto(id_producto),
    CONSTRAINT chk_fechas_oferta CHECK (fecha_fin >= fecha_inicio)
);
GO
IF OBJECT_ID(N'dbo.consulta', N'U') IS NULL
CREATE TABLE dbo.consulta (
    id_consulta INT IDENTITY(1,1) PRIMARY KEY,
    id_empresa INT NOT NULL,
    nombre_cliente NVARCHAR(100) NOT NULL,
    correo NVARCHAR(160) NOT NULL,
    asunto NVARCHAR(140) NOT NULL,
    mensaje NVARCHAR(MAX) NOT NULL,
    fecha_registro DATETIME2 NOT NULL CONSTRAINT df_consulta_fecha DEFAULT (SYSDATETIME()),
    estado NVARCHAR(12) NOT NULL CONSTRAINT df_consulta_estado DEFAULT (N'PENDIENTE'),
    CONSTRAINT chk_consulta_estado CHECK (estado IN (N'PENDIENTE', N'ATENDIDA')),
    CONSTRAINT fk_consulta_empresa FOREIGN KEY (id_empresa) REFERENCES dbo.empresa(id_empresa)
);
GO
IF OBJECT_ID(N'dbo.noticia', N'U') IS NULL
CREATE TABLE dbo.noticia (
    id_noticia INT IDENTITY(1,1) PRIMARY KEY,
    id_empresa INT NOT NULL,
    titulo NVARCHAR(160) NOT NULL,
    contenido NVARCHAR(MAX) NOT NULL,
    fecha_publicacion DATE NOT NULL,
    publicada BIT NOT NULL CONSTRAINT df_noticia_publicada DEFAULT (0),
    CONSTRAINT fk_noticia_empresa FOREIGN KEY (id_empresa) REFERENCES dbo.empresa(id_empresa)
);
GO

-- DATOS DE DEMOSTRACIÓN. No se duplican al ejecutar por segunda vez.
IF NOT EXISTS (SELECT 1 FROM dbo.empresa WHERE nombre=N'Santa Clara Gardens')
    INSERT INTO dbo.empresa(nombre,eslogan,localidad,descripcion)
    VALUES (N'Santa Clara Gardens',N'Más que rosas. Tranquilidad en cada pedido.',
            N'Tupigachi, Pedro Moncayo, Ecuador',N'Productor florícola ecuatoriano de rosas premium.');
GO
INSERT INTO dbo.categoria(nombre,descripcion)
SELECT v.nombre,v.descripcion
FROM (VALUES
    (N'Rosas de tonalidad roja',N'Rosas rojas'),
    (N'Rosas de tonalidad blanca',N'Rosas blancas'),
    (N'Rosas de tonalidad amarilla',N'Rosas amarillas'),
    (N'Rosas de dos tonalidades',N'Rosas bicolor'),
    (N'Rosas de tonalidad rosada',N'Rosas rosadas')
) v(nombre,descripcion)
WHERE NOT EXISTS (SELECT 1 FROM dbo.categoria c WHERE c.nombre=v.nombre);
GO
DECLARE @empresa INT = (SELECT TOP (1) id_empresa FROM dbo.empresa WHERE nombre=N'Santa Clara Gardens');
INSERT INTO dbo.producto(id_empresa,id_categoria,nombre,descripcion,imagen)
SELECT @empresa,c.id_categoria,v.nombre,v.descripcion,v.imagen
FROM (VALUES
(N'Freedom',N'Rosas de tonalidad roja',N'Rosa de color rojo intenso',N'freedom.jpg'),
(N'Explorer',N'Rosas de tonalidad roja',N'Rosa roja de presencia intensa',N'explorer.jpg'),
(N'Mondial',N'Rosas de tonalidad blanca',N'Rosa blanca elegante',N'mondial.jpg'),
(N'Tibet',N'Rosas de tonalidad blanca',N'Rosa blanca delicada',N'tibet.jpg'),
(N'Brighton',N'Rosas de tonalidad amarilla',N'Rosa amarilla luminosa',N'brighton.jpg'),
(N'High Magic',N'Rosas de dos tonalidades',N'Rosa amarilla y roja',N'high-magic.jpg'),
(N'Pink Floyd',N'Rosas de tonalidad rosada',N'Rosa rosada',N'pink-floyd.jpg')
) v(nombre,categoria,descripcion,imagen)
JOIN dbo.categoria c ON c.nombre=v.categoria
WHERE NOT EXISTS (SELECT 1 FROM dbo.producto p WHERE p.id_empresa=@empresa AND p.nombre=v.nombre);
GO
DECLARE @id_high_magic INT = (SELECT TOP (1) id_producto FROM dbo.producto WHERE nombre=N'High Magic');
IF @id_high_magic IS NOT NULL AND NOT EXISTS
    (SELECT 1 FROM dbo.oferta WHERE id_producto=@id_high_magic AND titulo=N'Variedad destacada - High Magic')
    INSERT INTO dbo.oferta(id_producto,titulo,descripcion,fecha_inicio,fecha_fin,activa)
    VALUES (@id_high_magic,N'Variedad destacada - High Magic',N'Selección informativa de noviembre de 2026',
            '20261101','20261130',1);
GO
DECLARE @empresa INT = (SELECT TOP (1) id_empresa FROM dbo.empresa WHERE nombre=N'Santa Clara Gardens');
INSERT INTO dbo.noticia(id_empresa,titulo,contenido,fecha_publicacion,publicada)
SELECT @empresa,v.titulo,v.contenido,v.fecha,0
FROM (VALUES
 (N'El cuidado detrás de cada rosa',N'Nota de demostración académica sobre cultivo.',CONVERT(date,'20261101',112)),
 (N'Colores para cada ocasión',N'Nota de demostración académica sobre variedades.',CONVERT(date,'20261102',112))
) v(titulo,contenido,fecha)
WHERE NOT EXISTS (SELECT 1 FROM dbo.noticia n WHERE n.id_empresa=@empresa AND n.titulo=v.titulo);
GO
-- Comprobación de carga
SELECT N'empresas' AS entidad,COUNT(*) AS registros FROM dbo.empresa
UNION ALL SELECT N'categorias',COUNT(*) FROM dbo.categoria
UNION ALL SELECT N'productos',COUNT(*) FROM dbo.producto
UNION ALL SELECT N'ofertas',COUNT(*) FROM dbo.oferta
UNION ALL SELECT N'noticias',COUNT(*) FROM dbo.noticia;
GO
