from sqlalchemy.orm import Session
from models.model_nivel import NivelJugador
from schemas.schema_nivel import NivelCreate, NivelUpdate

def get_niveles_de_jugador(db: Session, jugador_id: int, skip: int = 0, limit: int = 100):
    return db.query(NivelJugador).filter(NivelJugador.jugador_id == jugador_id).offset(skip).limit(limit).all()

def get_nivel_by_id(db: Session, nivel_id: int):
    return db.query(NivelJugador).filter(NivelJugador.id == nivel_id).first()

def create_nivel(db: Session, nivel: NivelCreate):
    db_nivel = NivelJugador(**nivel.model_dump())
    db.add(db_nivel)
    db.commit()
    db.refresh(db_nivel)
    return db_nivel

def update_nivel(db: Session, nivel_id: int, nivel_update: NivelUpdate):
    db_nivel = get_nivel_by_id(db, nivel_id)
    if not db_nivel:
        return None
    update_data = nivel_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_nivel, field, value)
    db.commit()
    db.refresh(db_nivel)
    return db_nivel

def delete_nivel(db: Session, nivel_id: int):
    db_nivel = get_nivel_by_id(db, nivel_id)
    if db_nivel:
        db.delete(db_nivel)
        db.commit()
    return db_nivel