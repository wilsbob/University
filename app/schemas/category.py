from typing import Optional

from pydantic import BaseModel


class CategoryCreate(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    activa: bool = True


class CategoryResponse(BaseModel):
    id: str
    nombre: str
    descripcion: Optional[str] = None
    activa: bool
