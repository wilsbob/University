from fastapi import APIRouter, Depends, HTTPException

from app.api.v1.routes.auth import get_current_user
from app.services.client_service import ClientService

router = APIRouter(prefix="/admin/clients", tags=["Clients"])


def require_admin(current_user: dict = Depends(get_current_user)):
    if current_user["rol"] != "admin":
        raise HTTPException(status_code=403, detail="Solo administradores")
    return current_user


@router.get("/")
def get_clients(admin: dict = Depends(require_admin)):
    return ClientService.get_all_clients()


@router.get("/{uid}")
def get_client(uid: str, admin: dict = Depends(require_admin)):
    return ClientService.get_client(uid)


@router.get("/{uid}/orders")
def get_client_orders(uid: str, admin: dict = Depends(require_admin)):
    return ClientService.get_client_orders(uid)


@router.put("/{uid}/deactivate")
def deactivate_client(uid: str, admin: dict = Depends(require_admin)):
    return ClientService.deactivate_client(uid)
