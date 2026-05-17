from fastapi import HTTPException

from app.core.firebase import get_db


class ClientService:
    @staticmethod
    def get_all_clients() -> list:
        db = get_db()
        docs = db.collection("users").where("rol", "==", "cliente").stream()
        results = []
        for doc in docs:
            data = doc.to_dict() or {}
            data.pop("password_hash", None)
            results.append({"id": doc.id, **data})
        return results

    @staticmethod
    def get_client(uid: str) -> dict:
        db = get_db()
        doc = db.collection("users").document(uid).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")
        data = doc.to_dict() or {}
        if data.get("rol") != "cliente":
            raise HTTPException(status_code=400, detail="El usuario no es un cliente")
        data.pop("password_hash", None)
        return {"id": doc.id, **data}

    @staticmethod
    def get_client_orders(uid: str) -> list:
        db = get_db()
        docs = db.collection("orders").where("usuario_uid", "==", uid).stream()
        return [{"id": doc.id, **(doc.to_dict() or {})} for doc in docs]

    @staticmethod
    def deactivate_client(uid: str) -> dict:
        db = get_db()
        doc = db.collection("users").document(uid).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")
        db.collection("users").document(uid).update({"activo": False})
        return {"message": f"Cliente {uid} desactivado"}
