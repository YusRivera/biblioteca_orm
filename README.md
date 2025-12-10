# 📚 Gestor de Biblioteca Personal: Migración a MariaDB y SQLAlchemy (ORM)

Este proyecto es una refactorización de la aplicación original de gestión de biblioteca personal. Se ha migrado el motor de base de datos de **SQLite** a **MariaDB** y se ha adoptado **SQLAlchemy** como Object-Relational Mapper (ORM) para la gestión de datos.

## 🎯 Requisitos Funcionales

La aplicación permite gestionar libros con las siguientes funcionalidades, persistiendo los datos en MariaDB:

* Agregar nuevo libro (Título, Autor, Género, Estado de lectura).
* Actualizar información de un libro.
* Eliminar un libro existente.
* Ver listado completo de libros.
* Buscar libros por Título, Autor o Género.

## 🛠️ Prerrequisitos

Para ejecutar esta aplicación, necesitas tener instalados:

1.  **Python 3.x**
2.  **MariaDB Server** (o MySQL Server) en ejecución.

## 🗄️ Configuración de la Base de Datos (MariaDB)

La aplicación **no crea la base de datos**. Debe crearse manualmente en el servidor MariaDB antes de la ejecución.

### A. Crear la Base de Datos y el Usuario

Abre la consola de comandos de MariaDB (`mysql -u root -p`) y ejecuta los siguientes comandos SQL para crear el esquema y un usuario dedicado:

```sql
-- 1. Crear la base de datos para el proyecto
CREATE DATABASE biblioteca_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- 2. Crear un usuario dedicado (Reemplaza 'mi_password_segura' con tu contraseña real)
CREATE USER 'app_user'@'localhost' IDENTIFIED BY 'mi_password_segura';

-- 3. Asignar permisos al nuevo usuario
GRANT ALL PRIVILEGES ON biblioteca_db.* TO 'app_user'@'localhost';

-- 4. Aplicar cambios
FLUSH PRIVILEGES;

-- 5. Salir
EXIT;

### B. Dependencias de Python (requirements.txt)

El proyecto requiere las siguientes librerías. Asegúrate de que tu archivo requirements.txt contenga:

SQLAlchemy>=2.0.0
mysql-connector-python

🚀 Instrucciones de Ejecución
Sigue estos pasos en la terminal de tu entorno de desarrollo (Visual Studio Code):

1. Instalación de Dependencias
Ejecuta este comando para instalar las librerías necesarias:
pip install -r requirements.txt

2. Configuración de Variables de Entorno
Debes configurar las variables de entorno para que la aplicación pueda conectarse al servidor MariaDB.

En Linux/macOS:
export DB_USER='app_user'
export DB_PASSWORD='mi_password_segura' # USA TU CONTRASEÑA REAL
export DB_HOST='localhost'
export DB_NAME='biblioteca_db'

En Windows (PowerShell):
$env:DB_USER="app_user"
$env:DB_PASSWORD="mi_password_segura" # USA TU CONTRASEÑA REAL
$env:DB_HOST="localhost"
$env:DB_NAME="biblioteca_db"

3. Iniciar la Aplicación
Una vez configuradas las variables, ejecuta el archivo principal. Al iniciarse, la tabla libros se creará automáticamente dentro de la base de datos MariaDB:

python main.py
