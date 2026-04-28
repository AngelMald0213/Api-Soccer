from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from models.model_jugador import Jugador
from schemas.schema_jugador import JugadorCreate, JugadorUpdate

def get_jugadores(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Jugador).offset(skip).limit(limit).all()

def get_jugador_by_id(db: Session, jugador_id: int):
    return db.query(Jugador).filter(Jugador.id == jugador_id).first()

def get_jugador_by_nombre(db: Session, nombre: str):
    return db.query(Jugador).filter(Jugador.nombre == nombre).first()

def create_jugador(db: Session, jugador: JugadorCreate):
    db_jugador = Jugador(nombre=jugador.nombre)
    try:
        db.add(db_jugador)
        db.commit()
        db.refresh(db_jugador)
        return db_jugador
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="El nombre del jugador ya existe")

def update_jugador(db: Session, jugador_id: int, jugador_update: JugadorUpdate):
    db_jugador = get_jugador_by_id(db, jugador_id)
    if not db_jugador:
        raise HTTPException(status_code=404, detail="Jugador no encontrado")
    update_data = jugador_update.model_dump(exclude_unset=True)
    if "nombre" in update_data and update_data["nombre"] != db_jugador.nombre:
        if get_jugador_by_nombre(db, update_data["nombre"]):
            raise HTTPException(status_code=400, detail="Ya existe un jugador con ese nombre")
    for field, value in update_data.items():
        setattr(db_jugador, field, value)
    db.commit()
    db.refresh(db_jugador)
    return db_jugador

def delete_jugador(db: Session, jugador_id: int):
    db_jugador = get_jugador_by_id(db, jugador_id)
    if not db_jugador:
        raise HTTPException(status_code=404, detail="Jugador no encontrado")
    db.delete(db_jugador)
    db.commit()
    return db_jugador