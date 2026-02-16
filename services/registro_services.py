from uuid import UUID
from datetime import datetime, timezone
from fastapi import HTTPException
from firebase_admin import firestore
from app.core.config import config

# Función auxiliar para obtener la colección
def _collection():
    db = firestore.client()
    # Usamos la variable de entorno que definiste para el nombre de la colección
    return db.collection(config.table_registro)

def list_registros():
    try:
        # Obtenemos todos los documentos de la colección
        docs = _collection().stream()
        registros = []
        for doc in docs:
            data = doc.to_dict()
            data["id"] = doc.id # Firestore usa IDs de cadena, no UUID directamente
            registros.append(data)
        return registros
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al listar: {str(e)}")

def get_registro(registro_id: str): # Firestore usa IDs tipo string
    doc_ref = _collection().document(str(registro_id))
    doc = doc_ref.get()
    if not doc.exists:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return {**doc.to_dict(), "id": doc.id}

def create_registro(registro_data: dict):
    try:
        # Añadimos timestamp de creación
        registro_data["created_at"] = datetime.now(timezone.utc)
        
        # .add() genera un ID automático de Firebase
        update_time, doc_ref = _collection().add(registro_data)
        
        return {"id": doc_ref.id, "created_at": registro_data["created_at"]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear: {str(e)}")

def update_registro(registro_id: str, registro_data: dict):
    try:
        doc_ref = _collection().document(str(registro_id))
        # .update() solo modifica los campos enviados
        doc_ref.update(registro_data)
        return {"message": "Actualizado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=404, detail="No se pudo actualizar o no existe")

def delete_registro(registro_id: str):
    try:
        doc_ref = _collection().document(str(registro_id))
        doc_ref.delete()
        return {"message": "Eliminado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al eliminar: {str(e)}")