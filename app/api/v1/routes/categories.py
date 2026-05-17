from fastapi import APIRouter, Depends, HTTPException

from app.api.v1.routes.auth import get_current_user
from app.schemas.category import CategoryCreate
from app.services.category_service import CategoryService

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.get("/")
def get_categories():
    return CategoryService.get_all()


@router.get("/{cat_id}")
def get_category(cat_id: str):
    return CategoryService.get_by_id(cat_id)


@router.post("/")
def create_category(
    category: CategoryCreate,
    current_user: dict = Depends(get_current_user),
):
    if current_user["rol"] != "admin":
        raise HTTPException(status_code=403, detail="Sin permisos")
    return CategoryService.create(category.model_dump())


@router.put("/{cat_id}")
def update_category(
    cat_id: str,
    category: CategoryCreate,
    current_user: dict = Depends(get_current_user),
):
    if current_user["rol"] != "admin":
        raise HTTPException(status_code=403, detail="Sin permisos")
    return CategoryService.update(cat_id, category.model_dump())


@router.delete("/{cat_id}")
def delete_category(
    cat_id: str,
    current_user: dict = Depends(get_current_user),
):
    if current_user["rol"] != "admin":
        raise HTTPException(status_code=403, detail="Sin permisos")
    return CategoryService.delete(cat_id)
