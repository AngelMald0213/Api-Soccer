from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class JugadorBase(BaseModel):
    nombre: str

class JugadorCreate(JugadorBase):
    pass

class JugadorUpdate(BaseModel):
    nombre: Optional[str] = None
    estado: Optional[bool] = None

class JugadorOut(JugadorBase):
    id: int
    fecha_creacion: datetime
    estado: bool

    class Config:
        from_attributes = True