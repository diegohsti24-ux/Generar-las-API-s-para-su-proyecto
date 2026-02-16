from pydantic import BaseModel
from datetime import datetime,date
from uuid import UUID


class Registro(BaseModel):
    id: UUID
    nombre: str
    apellido: str
    email: str
    fecha_nacimiento: date
    created_at: datetime
    updated_at: datetime

class RegistroCreate(BaseModel):
    nombre: str
    apellido: str
    email: str
    fecha_nacimiento: date

class RegistroOut(BaseModel):
    id: UUID
    nombre: str
    apellido: str
    email: str
    fecha_nacimiento: date

class RegistroListOut(BaseModel):
    total: int
    items: list[RegistroOut]

class OneRegistroOut(BaseModel):
    item: RegistroOut