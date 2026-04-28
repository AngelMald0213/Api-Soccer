from sqlalchemy import Column, Integer, ForeignKey, Enum, DateTime
from sqlalchemy.sql import func
from config.db import Base
import enum

class EstadoNivel(str, enum.Enum):
    bloqueado = "bloqueado"
    desbloqueado = "desbloqueado"

class NivelJugador(Base):
    __tablename__ = "niveles_jugador"

    id = Column(Integer, primary_key=True, index=True)
    jugador_id = Column(Integer, ForeignKey("jugadores.id"))
    nivel_numero = Column(Integer, nullable=False)
    tiempo = Column(Integer, default=0)  
    estado = Column(Enum(EstadoNivel), nullable=False)
    fecha_registro = Column(DateTime, server_default=func.now())