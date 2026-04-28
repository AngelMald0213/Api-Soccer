from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.db import get_db
from crud import crud_usuario
from schemas.schema_usuario import UsuarioCreate, LoginRequest, Token
from core.security import verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/register", response_model=Token)
def register(user: UsuarioCreate, db: Session = Depends(get_db)):
    # Forzar rol normal en registro público
    user.rol = 1
    existing = crud_usuario.get_usuario_by_username(db, user.username)
    if existing:
        raise HTTPException(status_code=400, detail="Usuario ya existe")
    existing_email = crud_usuario.get_usuario_by_email(db, user.email)
    if existing_email:
        raise HTTPException(status_code=400, detail="Email ya registrado")
    db_usuario = crud_usuario.create_usuario(db, user)
    token = create_access_token(data={"sub": str(db_usuario.id)})
    return {"access_token": token, "token_type": "bearer"}

@router.post("/login", response_model=Token)
def login(login: LoginRequest, db: Session = Depends(get_db)):
    user = crud_usuario.get_usuario_by_username(db, login.username)
    if not user or not verify_password(login.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    token = create_access_token(data={"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}