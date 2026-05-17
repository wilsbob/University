from datetime import datetime
from typing import Optional

from fastapi import HTTPException

from app.core.firebase import get_db

ESTADOS_VALIDOS = [
    "pendiente",
    "en_preparacion",
    "listo",
    "entregado",
    "cancelado",
]


class OrderStatusService:
    @staticmethod
    def get_history(order_id: str) -> list:
        db = get_db()
        entries = (
            db.collection("orders")
            .document(order_id)
            .collection("status_history")
            .order_by("fecha")
            .stream()
        )
        return [{"id": e.id, **(e.to_dict() or {})} for e in entries]

    @staticmethod
    def change_status(
        order_id: str,
        nuevo_estado: str,
        admin_uid: str,
        notas: Optional[str] = None,
    ) -> dict:
        if nuevo_estado not in ESTADOS_VALIDOS:
            raise HTTPException(status_code=400, detail="Estado inválido")
        db = get_db()
        order_ref = db.collection("orders").document(order_id)
        if not order_ref.get().exists:
            raise HTTPException(status_code=404, detail="Pedido no encontrado")
        order_ref.update({"estado": nuevo_estado})
        entry = {
            "estado": nuevo_estado,
            "fecha": datetime.utcnow().isoformat(),
            "cambiado_por": admin_uid,
            "notas": notas,
        }
        order_ref.collection("status_history").document().set(entry)
        return {"id": order_id, "nuevo_estado": nuevo_estado}
