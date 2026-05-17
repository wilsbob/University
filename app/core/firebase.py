import firebase_admin
from firebase_admin import credentials, firestore, auth
from app.core.config import settings

def init_firebase():
    if not firebase_admin._apps:
        cred = credentials.Certificate(settings.FIREBASE_CREDENTIAL_PATH)
        firebase_admin.initialize_app(cred)

def get_db():
    return firestore.client()

def get_auth():
    return auth
