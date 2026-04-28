from sqlalchemy.orm import Session
from models.model_progreso import ProgresoGlobal
from schemas.schema_progreso import ProgresoCreate, ProgresoUpdate

def get_progreso_by_jugador(db: Session, jugador_id: int):
    return db.query(ProgresoGlobal).filter(ProgresoGlobal.jugador_id == jugador_id).first()

def create_progreso(db: Session, progreso: ProgresoCreate):
    db_progreso = ProgresoGlobal(**progreso.model_dump())  # ← cambiado de .dict()
    db.add(db_progreso)
    db.commit()
    db.refresh(db_progreso)
    return db_progreso

def update_progreso(db: Session, jugador_id: int, progreso_update: ProgresoUpdate):
    db_progreso = get_progreso_by_jugador(db, jugador_id)
    if not db_progreso:
        return None
    update_data = progreso_update.model_dump(exclude_unset=True)  # ← cambiado de .dict()
    for field, value in update_data.items():
        setattr(db_progreso, field, value)
    db.commit()
    db.refresh(db_progreso)
    return db_progreso

def delete_progreso(db: Session, jugador_id: int):
    db_progreso = get_progreso_by_jugador(db, jugador_id)
    if db_progreso:
        db.delete(db_progreso)
        db.commit()
    return db_progreso