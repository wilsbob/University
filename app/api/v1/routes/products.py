from fastapi import APIRouter, HTTPException, Depends
from app.schemas.product import ProductCreate, ProductResponse
from app.services.product_service import ProductService
from app.api.v1.routes.auth import get_current_user

router = APIRouter(prefix='/products', tags=['Products'])

@router.get('/')
def get_products():
    return ProductService.get_all()

@router.get('/{product_id}')
def get_product(product_id: str):
    return ProductService.get_by_id(product_id)

@router.post('/')
def create_product(
    product: ProductCreate,
    current_user: dict = Depends(get_current_user)
):
    try:
        if current_user['rol'] != 'admin':
            raise HTTPException(status_code=403, detail='No tienes permisos para crear productos')
        return ProductService.create(product.model_dump())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put('/{product_id}')
def update_product(
    product_id: str,
    product: ProductCreate,
    current_user: dict = Depends(get_current_user)
):
    if current_user['rol'] != 'admin':
        raise HTTPException(status_code=403, detail='Sin permisos')
    return ProductService.update(product_id, product.model_dump())

@router.delete('/{product_id}')
def delete_product(
    product_id: str,
    current_user: dict = Depends(get_current_user)
):
    if current_user['rol'] != 'admin':
        raise HTTPException(status_code=403, detail='Sin permisos')
    return ProductService.delete(product_id)
