from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.db import get_db
from crud import crud_jugador
from schemas.schema_jugador import JugadorCreate, JugadorUpdate, JugadorOut
from core.dependencies import get_current_user, get_current_admin
from models.model_usuario import Usuario

router = APIRouter(prefix="/jugadores", tags=["Jugadores"])

# Todos los usuarios autenticados pueden ver la lista de jugadores
@router.get("/", response_model=list[JugadorOut])
def listar_jugadores(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    return crud_jugador.get_jugadores(db, skip, limit)

@router.get("/{jugador_id}", response_model=JugadorOut)
def obtener_jugador(jugador_id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    jugador = crud_jugador.get_jugador_by_id(db, jugador_id)
    if not jugador:
        raise HTTPException(status_code=404, detail="Jugador no encontrado")
    return jugador

# Solo admin puede crear, actualizar, eliminar
@router.post("/", response_model=JugadorOut)
def crear_jugador(jugador: JugadorCreate, db: Session = Depends(get_db), _: Usuario = Depends(get_current_admin)):
    return crud_jugador.create_jugador(db, jugador)

@router.put("/{jugador_id}", response_model=JugadorOut)
def actualizar_jugador(jugador_id: int, jugador_update: JugadorUpdate, db: Session = Depends(get_db), _: Usuario = Depends(get_current_admin)):
    return crud_jugador.update_jugador(db, jugador_id, jugador_update)

@router.delete("/{jugador_id}")
def eliminar_jugador(jugador_id: int, db: Session = Depends(get_db), _: Usuario = Depends(get_current_admin)):
    crud_jugador.delete_jugador(db, jugador_id)
    return {"detail": "Jugador eliminado"}