from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import OperationalError, IntegrityError
import os

# --- 1. Configuración de la Conexión ---
# Estas variables deben ser configuradas en tu entorno (Visual Studio Code tiene extensiones
# para manejar variables de entorno, o puedes exportarlas en la terminal).
DB_USER = os.getenv('DB_USER', 'app_user')  # Cambiar 'app_user' si usas otro
DB_PASSWORD = os.getenv('DB_PASSWORD', 'mi_password_segura') # CAMBIAR
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_NAME = os.getenv('DB_NAME', 'biblioteca_db')

# Cadena de conexión para MariaDB/MySQL con SQLAlchemy
DATABASE_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

# Inicialización
engine = None
Base = declarative_base() if declarative_base else None
Session = None

try:
    engine = create_engine(DATABASE_URL)
    Session = sessionmaker(bind=engine)
except Exception as e:
    # Se maneja el error de conexión en la inicialización
    print(f"❌ Error al configurar el motor de la base de datos (revisa credenciales y MariaDB): {e}")

# --- 2. Definición del Modelo ---
class Libro(Base):
    """Modelo ORM para la tabla 'libros'."""
    __tablename__ = 'libros'
    
    id = Column(Integer, primary_key=True)
    titulo = Column(String(255), nullable=False)
    autor = Column(String(100), nullable=False)
    genero = Column(String(50))
    leido = Column(Boolean, nullable=False) # Mapea a 1/0 en la DB

    def __repr__(self):
        return f"<Libro(id={self.id}, titulo='{self.titulo}', leido={self.leido})>"
        
# --- 3. Funciones CRUD con SQLAlchemy ---

def inicializar_db():
    """Crea la tabla si no existe en la base de datos."""
    if engine is None:
        print("❌ Inicialización cancelada. El motor de DB no se pudo configurar.")
        return
    try:
        # Crea las tablas (si no existen)
        Base.metadata.create_all(engine)
        print("✅ Base de datos y tabla 'libros' aseguradas.")
    except OperationalError as e:
        print(f"❌ Error de conexión (MariaDB). Verifica que el servidor esté corriendo: {e}")
    except Exception as e:
        print(f"❌ Error desconocido al inicializar la base de datos: {e}")

def agregar_libro(titulo, autor, genero, leido):
    """Agrega un nuevo libro usando SQLAlchemy."""
    session = Session()
    try:
        # El valor de 'leido' debe ser un booleano (True/False)
        nuevo_libro = Libro(titulo=titulo, autor=autor, genero=genero, leido=bool(leido))
        session.add(nuevo_libro)
        session.commit()
        return True
    except IntegrityError:
        session.rollback()
        print("Error de integridad (posiblemente título/autor vacío).")
        return False
    except Exception as e:
        session.rollback()
        print(f"Error al agregar libro: {e}")
        return False
    finally:
        session.close()

def obtener_todos_los_libros():
    """Devuelve un listado de todos los libros en formato de tupla para la CLI."""
    session = Session()
    try:
        libros = session.query(Libro).order_by(Libro.titulo).all()
        # Mapear objetos ORM a tuplas (ID, titulo, autor, genero, 1/0)
        libros_formateados = [(l.id, l.titulo, l.autor, l.genero, 1 if l.leido else 0) for l in libros]
        return libros_formateados
    except Exception as e:
        print(f"Error al obtener libros: {e}")
        return []
    finally:
        session.close()

def actualizar_libro(id, titulo, autor, genero, leido):
    """Actualiza la información de un libro existente."""
    session = Session()
    try:
        libro = session.query(Libro).filter(Libro.id == id).one_or_none()
        if libro:
            libro.titulo = titulo
            libro.autor = autor
            libro.genero = genero
            libro.leido = bool(leido)
            session.commit()
            return True
        return False
    except Exception as e:
        session.rollback()
        print(f"Error al actualizar libro: {e}")
        return False
    finally:
        session.close()

def eliminar_libro(id):
    """Elimina un libro por su ID."""
    session = Session()
    try:
        # Se usa delete() y se obtiene el número de filas eliminadas
        filas_afectadas = session.query(Libro).filter(Libro.id == id).delete()
        session.commit()
        return filas_afectadas > 0
    except Exception as e:
        session.rollback()
        print(f"Error al eliminar libro: {e}")
        return False
    finally:
        session.close()

def buscar_libros(termino):
    """Busca libros por título, autor o género."""
    session = Session()
    try:
        # Se usa .ilike() para búsquedas case-insensitive con SQL (requiere un dialecto MySQL/MariaDB configurado)
        termino_busqueda = f'%{termino}%'
        libros = session.query(Libro).filter(
            Libro.titulo.ilike(termino_busqueda) | 
            Libro.autor.ilike(termino_busqueda) | 
            Libro.genero.ilike(termino_busqueda)
        ).order_by(Libro.titulo).all()
        
        # Mapeamos a tuplas para la CLI
        libros_formateados = [(l.id, l.titulo, l.autor, l.genero, 1 if l.leido else 0) for l in libros]
        return libros_formateados
    except Exception as e:
        print(f"Error al buscar libros: {e}")
        return []
    finally:
        session.close()