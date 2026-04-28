from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.db import get_db
from crud import crud_powerup
from schemas.schema_powerup import PowerUpCreate, PowerUpUpdate, PowerUpOut
from core.dependencies import get_current_user, get_current_admin
from models.model_usuario import Usuario

router = APIRouter(prefix="/powerups", tags=["Power-ups"])

# ========== ENDPOINTS PÚBLICOS / PARA CUALQUIER USUARIO AUTENTICADO ==========

@router.get("/", response_model=list[PowerUpOut])
def listar_powerups(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """Lista todos los power-ups (sin filtrar por jugador). Cualquier usuario autenticado puede verlos."""
    return crud_powerup.get_powerups(db, skip, limit)

@router.get("/jugador/{jugador_id}", response_model=list[PowerUpOut])
def powerups_por_jugador(
    jugador_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """Obtiene todos los power-ups que pertenecen a un jugador específico."""
    return crud_powerup.get_powerups_by_jugador(db, jugador_id)

# ========== ENDPOINTS SOLO PARA ADMIN ==========

@router.post("/", response_model=PowerUpOut)
def crear_powerup(
    powerup: PowerUpCreate,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_current_admin)
):
    """Crea un nuevo power-up y lo asigna a un jugador (requiere jugador_id en el body). Solo admin."""
    return crud_powerup.create_powerup(db, powerup)

@router.put("/{powerup_id}", response_model=PowerUpOut)
def actualizar_powerup(
    powerup_id: int,
    powerup_update: PowerUpUpdate,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_current_admin)
):
    """Actualiza un power-up existente. Solo admin."""
    updated = crud_powerup.update_powerup(db, powerup_id, powerup_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Power-up no encontrado")
    return updated

@router.delete("/{powerup_id}")
def eliminar_powerup(
    powerup_id: int,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_current_admin)
):
    """Elimina un power-up de la base de datos. Solo admin."""
    deleted = crud_powerup.delete_powerup(db, powerup_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Power-up no encontrado")
    return {"detail": "Power-up eliminado"}

# ========== ENDPOINT PARA RECOLECTAR UN POWER-UP (cualquier usuario autenticado) ==========
# Nota: Aquí se asume que el usuario tiene un jugador asociado. 
# Si tu lógica es diferente (por ejemplo, se pasa jugador_id en el body), ajústalo.

@router.post("/recolectar", response_model=PowerUpOut)
def recolectar_powerup(
    powerup_data: PowerUpCreate,   # Debe incluir nombre, descripción y jugador_id
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """
    Permite a un usuario autenticado recolectar un nuevo power-up para un jugador.
    El body debe contener: nombre, descripción, jugador_id.
    (Si quieres que el power-up sea uno del catálogo, cambia la lógica)
    """
    # Verificar que el jugador existe (opcional, se podría delegar al CRUD)
    # Aquí asumimos que el CRUD lanzará error de integridad si el jugador_id no es válido.
    return crud_powerup.create_powerup(db, powerup_data)