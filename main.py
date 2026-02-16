import firebase_admin
from firebase_admin import credentials
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.types import ExceptionHandler
from typing import cast

# Importaciones de tu proyecto
from app.routes import registro
from app.core.exception import validation_exception_handler
from app.core.config import config  # Aquí es donde viven tus keys de Firebase

# --- INICIALIZACIÓN DE FIREBASE ---
if not firebase_admin._apps:
    # Usamos la ruta al JSON de credenciales que definiste en tu Config
    # Asegúrate de que el archivo .json esté en la carpeta raíz
    cred = credentials.Certificate(config.firebase_service_account_path)
    firebase_admin.initialize_app(cred)
# ----------------------------------

app = FastAPI()

# Manejador de errores
app.add_exception_handler(
    RequestValidationError, 
    cast(ExceptionHandler, validation_exception_handler)
)

# Rutas
app.include_router(registro.router)

@app.get("/")
def home():
    return {"status": "Conectado a Firebase", "proyecto": config.firebase_project_id}