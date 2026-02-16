# 1. Importaciones correctas para Firebase
import firebase_admin
from firebase_admin import credentials, firestore
from app.core.config import config  # Asegúrate de que este archivo existe

# 2. Función para obtener la base de datos
def get_firebase_db():
    # Comprobar si Firebase ya fue inicializado para evitar el error "app already exists"
    if not firebase_admin._apps:
        # Usa la ruta al JSON de credenciales que definiste en tu Config
        cred = credentials.Certificate(config.firebase_service_account_path)
        firebase_admin.initialize_app(cred)
    
    return firestore.client()

# 3. Ejemplo de cómo usarlo (esto reemplaza tu antiguo 'Registro')
db = get_firebase_db()