from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from models.model_powerup import PowerUp
from schemas.schema_powerup import PowerUpCreate, PowerUpUpdate

def get_powerups(db: Session, skip: int = 0, limit: int = 100):
    """Lista todos los power-ups (sin filtrar por jugador)"""
    return db.query(PowerUp).offset(skip).limit(limit).all()

def get_powerup_by_id(db: Session, powerup_id: int):
    return db.query(PowerUp).filter(PowerUp.id == powerup_id).first()

def get_powerups_by_jugador(db: Session, jugador_id: int):
    """Obtiene todos los power-ups de un jugador específico"""
    return db.query(PowerUp).filter(PowerUp.jugador_id == jugador_id).all()

def create_powerup(db: Session, powerup: PowerUpCreate):
    """Crea un nuevo power-up asignado a un jugador (requiere jugador_id en el schema)"""
    db_powerup = PowerUp(**powerup.model_dump())   # .dict() cambió a .model_dump() en Pydantic v2
    try:
        db.add(db_powerup)
        db.commit()
        db.refresh(db_powerup)
        return db_powerup
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Error al crear power-up (verifica que el jugador_id exista)")

def update_powerup(db: Session, powerup_id: int, powerup_update: PowerUpUpdate):
    db_powerup = get_powerup_by_id(db, powerup_id)
    if not db_powerup:
        raise HTTPException(status_code=404, detail="Power-up no encontrado")
    update_data = powerup_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_powerup, field, value)
    db.commit()
    db.refresh(db_powerup)
    return db_powerup

def delete_powerup(db: Session, powerup_id: int):
    db_powerup = get_powerup_by_id(db, powerup_id)
    if not db_powerup:
        raise HTTPException(status_code=404, detail="Power-up no encontrado")
    db.delete(db_powerup)
    db.commit()
    return db_powerup