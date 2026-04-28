from sqlalchemy import Column, Integer, ForeignKey
from config.db import Base

class ProgresoGlobal(Base):
    __tablename__ = "progreso_global"

    id = Column(Integer, primary_key=True, index=True)
    jugador_id = Column(Integer, ForeignKey("jugadores.id"), unique=True, nullable=False)
    monedas_totales = Column(Integer, default=0)
    experiencia_acumulada = Column(Integer, default=0)
