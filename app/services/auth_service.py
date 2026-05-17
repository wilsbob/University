from firebase_admin import auth as firebase_auth
from app.core.firebase import get_db
from app.core.security import hash_password, verify_password, create_access_token
from fastapi import HTTPException

class AuthService:
    @staticmethod
    def register(nombre: str, email: str, password: str) -> dict:
        try:
            user = firebase_auth.create_user(email=email, password=password)
            db = get_db()
            user_data = {
                'uid': user.uid,
                'nombre': nombre,
                'email': email,
                'rol': 'cliente',
                'password_hash': hash_password(password)
            }
            db.collection('users').document(user.uid).set(user_data)
            return {'uid': user.uid, 'nombre': nombre, 'email': email, 'rol': 'cliente'}
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))

    @staticmethod
    def login(email: str, password: str) -> dict:
        db = get_db()
        users = db.collection('users').where('email', '==', email).get()
        if not users:
            raise HTTPException(status_code=401, detail='Usuario no encontrado')
        user_data = users[0].to_dict()
        if not verify_password(password, user_data.get('password_hash', '')):
            raise HTTPException(status_code=401, detail='Contraseña incorrecta')
        token = create_access_token({'uid': user_data['uid'], 'email': email, 'rol': user_data['rol']})
        return {'access_token': token, 'token_type': 'bearer'}

    @staticmethod
    def get_user(uid: str) -> dict:
        db = get_db()
        doc = db.collection('users').document(uid).get()
        if not doc.exists:
            raise HTTPException(status_code=404, detail='Usuario no encontrado')
        data = doc.to_dict()
        return {'uid': data['uid'], 'nombre': data['nombre'], 'email': data['email'], 'rol': data['rol']}