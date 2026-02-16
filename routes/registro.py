from fastapi import APIRouter
from firebase_admin import firestore
from app.core.config import config

router = APIRouter(prefix="/registro", tags=["Registro"])

@router.post("/")
async def crear_registro(datos: dict):
    # 1. Obtener el cliente de la base de datos
    db = firestore.client()
    
    # 2. Guardar en la colección definida en tu .env (ej: "registros")
    # .add() crea un ID automático
    nuevo_doc = db.collection(config.table_registro).add(datos)
    
    return {"message": "Guardado con éxito", "id": nuevo_doc[1].id}