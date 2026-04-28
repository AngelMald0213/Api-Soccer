import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.db import SessionLocal, Base, engine
from models.model_rol import Rol
from models.model_usuario import Usuario
from models.model_jugador import Jugador
from models.model_progreso import ProgresoGlobal
from models.model_powerup import PowerUp
from models.model_nivel import NivelJugador, EstadoNivel
from core.security import get_password_hash
from datetime import datetime

# Crear tablas si no existen (por seguridad)
Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    print("🌱 Iniciando seed de la base de datos...\n")

    # ======================
    # 1. ROLES
    # ======================
    roles_data = {
        1: {"nombre": "usuario_normal", "descripcion": "Usuario con permisos limitados"},
        2: {"nombre": "administrador", "descripcion": "Usuario con todos los permisos"}
    }
    for rol_id, data in roles_data.items():
        rol = db.query(Rol).filter(Rol.id == rol_id).first()
        if not rol:
            rol = Rol(id=rol_id, nombre=data["nombre"], descripcion=data["descripcion"])
            db.add(rol)
            print(f"✅ Rol '{data['nombre']}' (id={rol_id}) creado")
    db.commit()

    # ======================
    # 2. USUARIOS
    # ======================
    # Administrador (rol_id=2)
    admin = db.query(Usuario).filter(Usuario.username == "admin").first()
    if not admin:
        admin = Usuario(
            username="admin",
            email="admin@example.com",
            password_hash=get_password_hash("admin123"),
            rol_id=2,
            estado=True
        )
        db.add(admin)
        print("✅ Usuario ADMIN creado: admin / admin123")
    else:
        print("⚠️ Admin ya existe")

    # Usuario normal (rol_id=1)
    user_normal = db.query(Usuario).filter(Usuario.username == "usuario1").first()
    if not user_normal:
        user_normal = Usuario(
            username="usuario1",
            email="usuario1@example.com",
            password_hash=get_password_hash("123456"),
            rol_id=1,
            estado=True
        )
        db.add(user_normal)
        print("✅ Usuario NORMAL creado: usuario1 / 123456")
    else:
        print("⚠️ Usuario1 ya existe")
    db.commit()

    # ======================
    # 3. JUGADORES (independientes de los usuarios)
    # ======================
    jugadores_data = [
        "Lionel Messi",
        "Cristiano Ronaldo",
        "Kylian Mbappé",
        "Erling Haaland",
        "Neymar Jr"
    ]
    jugadores = []
    for nombre in jugadores_data:
        existe = db.query(Jugador).filter(Jugador.nombre == nombre).first()
        if not existe:
            jug = Jugador(nombre=nombre, fecha_creacion=datetime.now(), estado=True)
            db.add(jug)
            db.flush()
            jugadores.append(jug)
            print(f"✅ Jugador '{nombre}' creado")
        else:
            jugadores.append(existe)
    db.commit()

    # ======================
    # 4. PROGRESO GLOBAL para cada jugador
    # ======================
    for jug in jugadores:
        existe = db.query(ProgresoGlobal).filter(ProgresoGlobal.jugador_id == jug.id).first()
        if not existe:
            # Asignar valores según el jugador
            if jug.nombre == "Lionel Messi":
                monedas, exp = 2500, 3200
            elif jug.nombre == "Cristiano Ronaldo":
                monedas, exp = 2400, 3100
            elif jug.nombre == "Kylian Mbappé":
                monedas, exp = 2000, 2800
            elif jug.nombre == "Erling Haaland":
                monedas, exp = 1800, 2600
            else:
                monedas, exp = 1500, 2200
            progreso = ProgresoGlobal(
                jugador_id=jug.id,
                monedas_totales=monedas,
                experiencia_acumulada=exp
            )
            db.add(progreso)
            print(f"✅ Progreso para {jug.nombre}: monedas={monedas}, exp={exp}")
    db.commit()

    # ======================
    # 5. POWER-UPS (asignados directamente a jugadores)
    # ======================
    powerups_lista = [
        {"nombre": "Doble monedas", "descripcion": "Duplica las monedas durante 30 segundos", "jugador_nombre": "Lionel Messi"},
        {"nombre": "Escudo", "descripcion": "Inmunidad por 10 segundos", "jugador_nombre": "Lionel Messi"},
        {"nombre": "Extra vida", "descripcion": "Revive una vez después de morir", "jugador_nombre": "Lionel Messi"},
        {"nombre": "Super velocidad", "descripcion": "Aumenta la velocidad al máximo", "jugador_nombre": "Cristiano Ronaldo"},
        {"nombre": "Congelamiento", "descripcion": "Congela a los rivales por 5 segundos", "jugador_nombre": "Cristiano Ronaldo"},
        {"nombre": "Doble monedas", "descripcion": "Duplica las monedas durante 30 segundos", "jugador_nombre": "Kylian Mbappé"},
        {"nombre": "Super velocidad", "descripcion": "Aumenta la velocidad al máximo", "jugador_nombre": "Neymar Jr"},
        {"nombre": "Escudo", "descripcion": "Inmunidad por 10 segundos", "jugador_nombre": "Erling Haaland"}
    ]
    for item in powerups_lista:
        jug = db.query(Jugador).filter(Jugador.nombre == item["jugador_nombre"]).first()
        if jug:
            # Evitar duplicados exactos (mismo nombre y mismo jugador)
            existe = db.query(PowerUp).filter(
                PowerUp.nombre == item["nombre"],
                PowerUp.jugador_id == jug.id
            ).first()
            if not existe:
                pu = PowerUp(
                    nombre=item["nombre"],
                    descripcion=item["descripcion"],
                    jugador_id=jug.id,
                    fecha_obtencion=datetime.now(),
                    estado=True
                )
                db.add(pu)
                print(f"✅ Power-up '{item['nombre']}' asignado a {jug.nombre}")
    db.commit()

    # ======================
    # 6. NIVELES DE JUGADOR
    # ======================
    niveles_por_jugador = {
        "Lionel Messi": [
            (1, 120, EstadoNivel.bloqueado),
            (2, 240, EstadoNivel.bloqueado),
            (3, 360, EstadoNivel.bloqueado),
            (4, 0, EstadoNivel.oh_no)       # Falló en nivel 4
        ],
        "Cristiano Ronaldo": [
            (1, 115, EstadoNivel.bloqueado),
            (2, 230, EstadoNivel.bloqueado),
            (3, 0, EstadoNivel.oh_no)
        ],
        "Kylian Mbappé": [
            (1, 130, EstadoNivel.bloqueado),
            (2, 260, EstadoNivel.bloqueado),
            (3, 390, EstadoNivel.bloqueado),
            (4, 520, EstadoNivel.bloqueado),
            (5, 0, EstadoNivel.oh_no)
        ],
        "Erling Haaland": [
            (1, 110, EstadoNivel.bloqueado),
            (2, 0, EstadoNivel.oh_no)
        ],
        "Neymar Jr": [
            (1, 125, EstadoNivel.bloqueado),
            (2, 250, EstadoNivel.bloqueado),
            (3, 0, EstadoNivel.oh_no)
        ]
    }
    for nombre, niveles in niveles_por_jugador.items():
        jug = db.query(Jugador).filter(Jugador.nombre == nombre).first()
        if jug:
            for nivel_num, tiempo, estado in niveles:
                existe = db.query(NivelJugador).filter_by(
                    jugador_id=jug.id,
                    nivel_numero=nivel_num
                ).first()
                if not existe:
                    nuevo_nivel = NivelJugador(
                        jugador_id=jug.id,
                        nivel_numero=nivel_num,
                        tiempo_segundos=tiempo,
                        estado=estado,
                        fecha_registro=datetime.now()
                    )
                    db.add(nuevo_nivel)
            print(f"✅ Niveles registrados para {nombre}")
    db.commit()

    print("\n🎉 ¡SEED COMPLETADO EXITOSAMENTE!")
    print("📊 Resumen de datos insertados:")
    print("   - Roles: usuario_normal (id=1), administrador (id=2)")
    print("   - Usuarios: admin (rol_id=2), usuario1 (rol_id=1)")
    print("   - Jugadores: 5")
    print("   - Progreso: 5 registros (uno por jugador)")
    print("   - Power-ups: asignados directamente a jugadores (sin tabla intermedia)")
    print("   - Niveles: historial de niveles completados/fallidos")

except Exception as e:
    print(f"❌ Error durante el seed: {e}")
    db.rollback()
finally:
    db.close()