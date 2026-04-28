from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import Optional

class EstadoNivel(str, Enum):
    bloqueado = "bloqueado"
    desbloqueado = "desbloqueado"

class NivelBase(BaseModel):
    nivel_numero: int
    tiempo: int = 0   # ← cambiado de tiempo_segundos
    estado: EstadoNivel

class NivelCreate(NivelBase):
    jugador_id: int

class NivelUpdate(BaseModel):
    tiempo: Optional[int] = None   # ← cambiado
    estado: Optional[EstadoNivel] = None

class NivelOut(NivelBase):
    id: int
    jugador_id: int
    fecha_registro: datetime

    class Config:
        from_attributes = True