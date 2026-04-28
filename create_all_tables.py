# create_all_tables.py
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importa TODOS tus modelos (¡no olvides ninguno!)
from models.model_usuario import Usuario
from models.model_jugador import Jugador
from models.model_progreso import ProgresoGlobal
from models.model_powerup import PowerUp, PowerUpJugador
from models.model_nivel import NivelJugador
from models.model_rol import Rol   

# Luego, crea las tablas usando la función que definimos en config.db
from config.db import create_tables

if __name__ == "__main__":
    print("📦 Creando/verificando todas las tablas...")
    create_tables()   # esta función ejecuta Base.metadata.create_all(bind=engine)
    print("✅ Tablas creadas correctamente.")
    print("📋 Tablas generadas: roles, usuarios, jugadores, progreso_global, power_ups, power_ups_jugador, niveles_jugador")