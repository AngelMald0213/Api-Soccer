from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from config.db import get_db
from crud import crud_nivel
from schemas.schema_nivel import NivelCreate, NivelUpdate, NivelOut
from core.dependencies import get_current_user, get_current_admin
from models.model_usuario import Usuario

router = APIRouter(prefix="/niveles", tags=["Niveles"])

@router.post("/", response_model=NivelOut, status_code=status.HTTP_201_CREATED)
def crear_nivel(
    nivel: NivelCreate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    return crud_nivel.create_nivel(db, nivel)

@router.get("/jugador/{jugador_id}", response_model=list[NivelOut])
def niveles_por_jugador(
    jugador_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    return crud_nivel.get_niveles_de_jugador(db, jugador_id, skip, limit)

@router.get("/{nivel_id}", response_model=NivelOut)
def obtener_nivel(
    nivel_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    nivel = crud_nivel.get_nivel_by_id(db, nivel_id)
    if not nivel:
        raise HTTPException(status_code=404, detail="Nivel no encontrado")
    return nivel

@router.put("/{nivel_id}", response_model=NivelOut)
def actualizar_nivel(
    nivel_id: int,
    nivel_update: NivelUpdate,
    db: Session = Depends(get_db),
    current_admin: Usuario = Depends(get_current_admin)
):
    updated = crud_nivel.update_nivel(db, nivel_id, nivel_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Nivel no encontrado")
    return updated

@router.delete("/{nivel_id}")
def eliminar_nivel(
    nivel_id: int,
    db: Session = Depends(get_db),
    current_admin: Usuario = Depends(get_current_admin)
):
    deleted = crud_nivel.delete_nivel(db, nivel_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Nivel no encontrado")
    return {"detail": "Nivel eliminado"}