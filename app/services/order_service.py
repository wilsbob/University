from datetime import datetime

from fastapi import HTTPException

from app.core.firebase import get_db

ESTADOS_VALIDOS = [
    "pendiente",
    "en_preparacion",
    "listo",
    "entregado",
    "cancelado",
]


class OrderService:
    @staticmethod
    def create(user_uid: str, data: dict) -> dict:
        db = get_db()
        items = data.pop("items")
        total = sum(i["cantidad"] * i["precio_unitario"] for i in items)
        order_data = {
            **data,
            "usuario_uid": user_uid,
            "estado": "pendiente",
            "total": total,
            "fecha_creacion": datetime.utcnow().isoformat(),
        }
        ref = db.collection("orders").document()
        ref.set(order_data)
        for item in items:
            ref.collection("order_items").document().set(item)
        return {"id": ref.id, **order_data, "items": items}

    @staticmethod
    def get_all() -> list:
        db = get_db()
        docs = db.collection("orders").stream()
        return [{"id": doc.id, **(doc.to_dict() or {})} for doc in docs]

    @staticmethod
    def get_by_user(user_uid: str) -> list:
        db = get_db()
        docs = db.collection("orders").where("usuario_uid", "==", user_uid).stream()
        return [{"id": doc.id, **(doc.to_dict() or {})} for doc in docs]

    @staticmethod
    def get_by_id(order_id: str) -> dict:
        db = get_db()
        doc = db.collection("orders").document(order_id).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail="Pedido no encontrado")
        items = [
            i.to_dict() for i in doc.reference.collection("order_items").stream()
        ]
        od = doc.to_dict() or {}
        return {"id": doc.id, **od, "items": items}

    @staticmethod
    def update_status(order_id: str, estado: str) -> dict:
        if estado not in ESTADOS_VALIDOS:
            raise HTTPException(status_code=400, detail="Estado inválido")
        db = get_db()
        doc = db.collection("orders").document(order_id).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail="Pedido no encontrado")
        db.collection("orders").document(order_id).update({"estado": estado})
        return {"id": order_id, "estado": estado}
