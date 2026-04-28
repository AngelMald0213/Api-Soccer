from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from config.db import Base

class PowerUp(Base):
    __tablename__ = "power_ups"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False)
    descripcion = Column(String(255))
    jugador_id = Column(Integer, ForeignKey("jugadores.id"), nullable=False)
    fecha_obtencion = Column(DateTime, server_default=func.now())
    estado = Column(Boolean, default=True)