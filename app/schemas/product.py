from pydantic import BaseModel
from typing import Optional

class ProductCreate(BaseModel):
    nombre: str
    descripcion: str
    precio: float
    categoria: str
    disponible: bool = True
    imagen_url: Optional[str] = None

class ProductResponse(BaseModel):
    id: str
    nombre: str
    descripcion: str
    precio: float
    categoria: str
    disponible: bool
    imagen_url: Optional[str] = None