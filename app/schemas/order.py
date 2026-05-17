from typing import List, Optional

from pydantic import BaseModel


class OrderItemInput(BaseModel):
    producto_id: str
    cantidad: int
    precio_unitario: float


class OrderCreate(BaseModel):
    items: List[OrderItemInput]
    direccion_entrega: Optional[str] = None
    notas: Optional[str] = None


class OrderStatusUpdate(BaseModel):
    estado: str
