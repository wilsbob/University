from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.api.v1.routes.auth import get_current_user
from app.services.order_status_service import OrderStatusService

router = APIRouter(prefix="/orders", tags=["Order Status"])


class StatusChange(BaseModel):
    estado: str
    notas: Optional[str] = None


@router.get("/{order_id}/history")
def get_history(order_id: str, current_user: dict = Depends(get_current_user)):
    if current_user["rol"] != "admin":
        raise HTTPException(status_code=403, detail="Sin permisos")
    return OrderStatusService.get_history(order_id)


@router.put("/{order_id}/change-status")
def change_status(
    order_id: str,
    body: StatusChange,
    current_user: dict = Depends(get_current_user),
):
    if current_user["rol"] != "admin":
        raise HTTPException(status_code=403, detail="Sin permisos")
    return OrderStatusService.change_status(
        order_id,
        body.estado,
        current_user["uid"],
        body.notas,
    )
