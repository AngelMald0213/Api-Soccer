from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from config.db import Base

class Jugador(Base):
    __tablename__ = "jugadores"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)   # nombre del jugador
    # otros campos que ya tenías (progreso, power-ups, niveles se manejan aparte)
    fecha_creacion = Column(DateTime, server_default=func.now())
    estado = Column(Boolean, default=True)