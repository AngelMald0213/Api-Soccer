from pydantic import BaseModel
from typing import Optional

class ProgresoBase(BaseModel):
    monedas_totales: int = 0
    experiencia_acumulada: int = 0

class ProgresoCreate(ProgresoBase):
    jugador_id: int

class ProgresoUpdate(BaseModel):
    monedas_totales: Optional[int] = None
    experiencia_acumulada: Optional[int] = None

class ProgresoOut(ProgresoBase):
    id: int
    jugador_id: int

    class Config:
        from_attributes = True