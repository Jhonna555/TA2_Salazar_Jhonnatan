
-- TRABAJO AUTÓNOMO 2
-- Santa Clara Gardens
-- Autor: Jhonnatan Salazar
-- Creación de la tabla Contacto

USE ta1_santa_clara;
GO

IF OBJECT_ID(N'dbo.Contacto', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.Contacto (
        id_contacto INT IDENTITY(1,1) PRIMARY KEY,
        id_empresa INT NOT NULL,
        Nombre NVARCHAR(100) NOT NULL,
        Email NVARCHAR(160) NOT NULL,
        Mensaje NVARCHAR(2000) NOT NULL,
        FechaRegistro DATETIME2 NOT NULL
            DEFAULT SYSDATETIME(),

        CONSTRAINT FK_Contacto_Empresa
            FOREIGN KEY (id_empresa)
            REFERENCES dbo.empresa(id_empresa),

        CONSTRAINT CK_Contacto_Nombre
            CHECK (LEN(TRIM(Nombre)) > 0),

        CONSTRAINT CK_Contacto_Mensaje
            CHECK (LEN(TRIM(Mensaje)) > 0)
    );
END;
GO

-- Verificar la creación de la tabla
SELECT * FROM dbo.Contacto;
GO
