from fastapi import APIRouter, Depends, HTTPException

from app.api.v1.routes.auth import get_current_user
from app.schemas.order import OrderCreate, OrderStatusUpdate
from app.services.order_item_service import OrderItemService
from app.services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/")
def create_order(
    order: OrderCreate,
    current_user: dict = Depends(get_current_user),
):
    return OrderService.create(current_user["uid"], order.model_dump())


@router.get("/")
def get_orders(current_user: dict = Depends(get_current_user)):
    if current_user["rol"] == "admin":
        return OrderService.get_all()
    return OrderService.get_by_user(current_user["uid"])


@router.get("/{order_id}/items/{item_id}")
def get_order_item(
    order_id: str,
    item_id: str,
    current_user: dict = Depends(get_current_user),
):
    return OrderItemService.get_item(order_id, item_id)


@router.get("/{order_id}/items")
def get_order_items(
    order_id: str,
    current_user: dict = Depends(get_current_user),
):
    order = OrderService.get_by_id(order_id)
    if current_user["rol"] != "admin" and order["usuario_uid"] != current_user["uid"]:
        raise HTTPException(status_code=403, detail="Sin permisos")
    return OrderItemService.get_items(order_id)


@router.get("/{order_id}")
def get_order(order_id: str, current_user: dict = Depends(get_current_user)):
    order = OrderService.get_by_id(order_id)
    if current_user["rol"] != "admin" and order["usuario_uid"] != current_user["uid"]:
        raise HTTPException(status_code=403, detail="Sin permisos")
    return order


@router.put("/{order_id}/status")
def update_order_status(
    order_id: str,
    status: OrderStatusUpdate,
    current_user: dict = Depends(get_current_user),
):
    if current_user["rol"] != "admin":
        raise HTTPException(status_code=403, detail="Sin permisos")
    return OrderService.update_status(order_id, status.estado)
