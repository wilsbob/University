from fastapi import HTTPException

from app.core.firebase import get_db


class CategoryService:
    @staticmethod
    def get_all() -> list:
        db = get_db()
        docs = db.collection("categories").stream()
        return [{"id": doc.id, **(doc.to_dict() or {})} for doc in docs]

    @staticmethod
    def get_by_id(cat_id: str) -> dict:
        db = get_db()
        doc = db.collection("categories").document(cat_id).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail="Categoría no encontrada")
        return {"id": doc.id, **(doc.to_dict() or {})}

    @staticmethod
    def create(data: dict) -> dict:
        db = get_db()
        ref = db.collection("categories").document()
        ref.set(data)
        return {"id": ref.id, **data}

    @staticmethod
    def update(cat_id: str, data: dict) -> dict:
        db = get_db()
        doc = db.collection("categories").document(cat_id).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail="Categoría no encontrada")
        db.collection("categories").document(cat_id).update(data)
        return {"id": cat_id, **data}

    @staticmethod
    def delete(cat_id: str) -> dict:
        db = get_db()
        doc = db.collection("categories").document(cat_id).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail="Categoría no encontrada")
        db.collection("categories").document(cat_id).delete()
        return {"message": "Categoría eliminada"}
