from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PowerUpBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    jugador_id: int   # Ahora el power-up pertenece directamente a un jugador

class PowerUpCreate(PowerUpBase):
    pass

class PowerUpUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    jugador_id: Optional[int] = None
    estado: Optional[bool] = None

class PowerUpOut(PowerUpBase):
    id: int
    fecha_obtencion: datetime
    estado: bool

    class Config:
        from_attributes = True

# Nota: Se elimina PowerUpJugadorOut y RecolectarPowerUp porque la relación es directa.
# Si necesitas un endpoint para "recolectar", simplemente sería un POST que crea un nuevo PowerUp con el jugador_id correspondiente.