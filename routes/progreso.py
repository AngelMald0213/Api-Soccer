from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from config.db import get_db
from crud import crud_progreso
from schemas.schema_progreso import ProgresoCreate, ProgresoUpdate, ProgresoOut
from core.dependencies import get_current_user, get_current_admin
from models.model_usuario import Usuario

router = APIRouter(prefix="/progreso", tags=["Progreso"])

# ========== CUALQUIER USUARIO AUTENTICADO PUEDE CREAR PROGRESO ==========
@router.post("/", response_model=ProgresoOut, status_code=status.HTTP_201_CREATED)
def crear_progreso(
    progreso: ProgresoCreate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """
    Crea un nuevo registro de progreso para un jugador.
    Cualquier usuario autenticado puede hacerlo.
    El body debe incluir: monedas_totales, experiencia_acumulada, jugador_id.
    """
    # Verificar si ya existe progreso para ese jugador
    existe = crud_progreso.get_progreso_by_jugador(db, progreso.jugador_id)
    if existe:
        raise HTTPException(status_code=400, detail="El jugador ya tiene un registro de progreso. Usa PUT para actualizar.")
    
    return crud_progreso.create_progreso(db, progreso)

# ========== CUALQUIER USUARIO AUTENTICADO PUEDE VER PROGRESO ==========
@router.get("/{jugador_id}", response_model=ProgresoOut)
def obtener_progreso_por_jugador(
    jugador_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """
    Obtiene el progreso de un jugador específico.
    Cualquier usuario autenticado puede consultar.
    """
    progreso = crud_progreso.get_progreso_by_jugador(db, jugador_id)
    if not progreso:
        raise HTTPException(status_code=404, detail="Progreso no encontrado para este jugador")
    return progreso

# ========== SOLO ADMIN PUEDE ACTUALIZAR O ELIMINAR (OPCIONAL) ==========
@router.put("/{jugador_id}", response_model=ProgresoOut)
def actualizar_progreso(
    jugador_id: int,
    progreso_update: ProgresoUpdate,
    db: Session = Depends(get_db),
    current_admin: Usuario = Depends(get_current_admin)  # requiere admin
):
    """
    Actualiza el progreso de un jugador. Solo administradores.
    """
    updated = crud_progreso.update_progreso(db, jugador_id, progreso_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Progreso no encontrado")
    return updated

@router.delete("/{jugador_id}")
def eliminar_progreso(
    jugador_id: int,
    db: Session = Depends(get_db),
    current_admin: Usuario = Depends(get_current_admin)  # requiere admin
):
    """
    Elimina el progreso de un jugador. Solo administradores.
    """
    deleted = crud_progreso.delete_progreso(db, jugador_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Progreso no encontrado")
    return {"detail": "Progreso eliminado"}