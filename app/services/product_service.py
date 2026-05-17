from app.core.firebase import get_db
from fastapi import HTTPException

class ProductService:
    @staticmethod
    def get_all() -> list:
        db = get_db()
        docs = db.collection('products').stream()
        return [{'id': doc.id, **doc.to_dict()} for doc in docs]

    @staticmethod
    def get_by_id(product_id: str) -> dict:
        db = get_db()
        doc = db.collection('products').document(product_id).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail='Producto no encontrado')
        return {'id': doc.id, **doc.to_dict()}

    @staticmethod
    def create(data: dict) -> dict:
        db = get_db()
        ref = db.collection('products').document()
        ref.set(data)
        return {'id': ref.id, **data}

    @staticmethod
    def update(product_id: str, data: dict) -> dict:
        db = get_db()
        doc = db.collection('products').document(product_id).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail='Producto no encontrado')
        db.collection('products').document(product_id).update(data)
        return {'id': product_id, **data}

    @staticmethod
    def delete(product_id: str) -> dict:
        db = get_db()
        doc = db.collection('products').document(product_id).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail='Producto no encontrado')
        db.collection('products').document(product_id).delete()
        return {'message': 'Producto eliminado correctamente'}
