from fastapi import HTTPException

from app.core.firebase import get_db


class OrderItemService:
    @staticmethod
    def get_items(order_id: str) -> list:
        db = get_db()
        order_ref = db.collection("orders").document(order_id)
        if not order_ref.get().exists:
            raise HTTPException(status_code=404, detail="Pedido no encontrado")
        items = order_ref.collection("order_items").stream()
        return [{"id": item.id, **(item.to_dict() or {})} for item in items]

    @staticmethod
    def get_item(order_id: str, item_id: str) -> dict:
        db = get_db()
        doc = (
            db.collection("orders")
            .document(order_id)
            .collection("order_items")
            .document(item_id)
            .get()
        )
        if not doc.exists:
            raise HTTPException(status_code=404, detail="Item no encontrado")
        return {"id": doc.id, **(doc.to_dict() or {})}
