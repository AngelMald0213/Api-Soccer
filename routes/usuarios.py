from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from config.db import get_db
from crud import crud_usuario
from schemas.schema_usuario import UsuarioCreate, UsuarioUpdate, UsuarioOut
from core.dependencies import get_current_user, get_current_admin
from models.model_usuario import Usuario

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

# ========== SOLO ADMIN ==========
@router.get("/", response_model=list[UsuarioOut])
def listar_usuarios(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin: Usuario = Depends(get_current_admin)
):
    return crud_usuario.get_usuarios(db, skip, limit)

# ========== ENDPOINT PÚBLICO (sin autenticación, sin forzar rol) ==========
@router.post("/", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED)
def crear_usuario_publico(
    usuario: UsuarioCreate,
    db: Session = Depends(get_db)
):
    """Registro público. El rol se toma del cuerpo de la petición (1 o 2)."""
    # Verificar si ya existe
    existing = crud_usuario.get_usuario_by_username(db, usuario.username)
    if existing:
        raise HTTPException(status_code=400, detail="Nombre de usuario ya existe")
    existing_email = crud_usuario.get_usuario_by_email(db, usuario.email)
    if existing_email:
        raise HTTPException(status_code=400, detail="Email ya registrado")
    
    # NO se fuerza el rol: se usa el que venga en `usuario.rol`
    return crud_usuario.create_usuario(db, usuario)

# ========== SOLO ADMIN (actualizar y eliminar) ==========
@router.put("/{usuario_id}", response_model=UsuarioOut)
def actualizar_usuario(
    usuario_id: int,
    usuario_update: UsuarioUpdate,
    db: Session = Depends(get_db),
    current_admin: Usuario = Depends(get_current_admin)
):
    return crud_usuario.update_usuario(db, usuario_id, usuario_update)

@router.delete("/{usuario_id}")
def eliminar_usuario(
    usuario_id: int,
    db: Session = Depends(get_db),
    current_admin: Usuario = Depends(get_current_admin)
):
    crud_usuario.delete_usuario(db, usuario_id)
    return {"detail": "Usuario eliminado"}

# ========== USUARIO NORMAL O ADMIN ==========
@router.get("/me", response_model=UsuarioOut)
def mi_perfil(current_user: Usuario = Depends(get_current_user)):
    return current_user

@router.get("/{usuario_id}", response_model=UsuarioOut)
def obtener_usuario(
    usuario_id: int,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.rol != 2 and current_user.id != usuario_id:
        raise HTTPException(status_code=403, detail="No autorizado")
    usuario = crud_usuario.get_usuario_by_id(db, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario