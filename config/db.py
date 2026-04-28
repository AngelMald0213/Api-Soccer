"""Este archivo permite conectar con la base de datos usando variables de entorno"""
from sqlalchemy import create_engine
import pymysql
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "1234")
DB_NAME = os.getenv("DB_NAME", "soccer")

def create_database_if_not_exists():
    connection = None
    try:
        connection = pymysql.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        )
        with connection.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
            print(f"✅ Base de datos '{DB_NAME}' verificada/creada correctamente.")
    except pymysql.MySQLError as e:
        print(f"❌ Error al crear/verificar la base de datos: {e}")
        raise
    finally:
        if connection:
            connection.close()

create_database_if_not_exists()

SQLALCHEMY_DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True, pool_recycle=3600)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    """Dependencia para obtener una sesión de base de datos"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    """
    Crea todas las tablas definidas en los modelos.
    Debes importar todos tus modelos ANTES de llamar a esta función.
    Ejemplo de uso:
        from config.db import create_tables
        from models import model_usuario, model_jugador, model_progreso, model_powerup, model_nivel
        create_tables()
    """
    # Esta función asume que los modelos ya fueron importados en otro lugar
    # y que Base.metadata ya conoce todas las tablas.
    Base.metadata.create_all(bind=engine)
    print("✅ Todas las tablas fueron creadas/verificadas.")

# Opcional: si la variable de entorno AUTO_CREATE_TABLES = 'true', se crean las tablas automáticamente
if os.getenv("AUTO_CREATE_TABLES", "false").lower() == "true":
    import warnings
    warnings.warn("AUTO_CREATE_TABLES está activado. Asegúrate de que todos los modelos estén importados antes de configurar esta variable.")
    # Nota: poner `create_tables()` aquí puede fallar porque los modelos aún no se importaron.
    # Por eso se recomienda llamar a create_tables() manualmente después de importar los modelos.