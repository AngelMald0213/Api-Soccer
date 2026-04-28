from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.auth import router as auth_router
from routes.usuarios import router as usuarios_router
from routes.jugadores import router as jugadores_router
from routes.progreso import router as progreso_router
from routes.powerups import router as powerups_router
from routes.niveles import router as niveles_router
from config.db import engine, Base
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="API Soccer",
    description="API para gestión de jugadores y progreso",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Crear tablas
Base.metadata.create_all(bind=engine)

# Incluir routers
app.include_router(auth_router)
app.include_router(usuarios_router)
app.include_router(jugadores_router)
app.include_router(progreso_router)
app.include_router(powerups_router)
app.include_router(niveles_router)

@app.get("/")
def root():
    return {"message": "API Soccer funcionando correctamente"}