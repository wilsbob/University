from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.schemas.auth import UserRegister, UserLogin, UserResponse, TokenResponse
from app.services.auth_service import AuthService
from app.core.security import decode_token

router = APIRouter(prefix='/auth', tags=['Auth'])
security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = decode_token(token)
    if payload is None:
        raise HTTPException(status_code=401, detail='Token inválido o expirado')
    return payload

@router.post('/register', response_model=UserResponse)
def register(user: UserRegister):
    return AuthService.register(user.nombre, user.email, user.password)

@router.post('/login', response_model=TokenResponse)
def login(credentials: UserLogin):
    return AuthService.login(credentials.email, credentials.password)

@router.get('/me', response_model=UserResponse)
def me(current_user: dict = Depends(get_current_user)):
    return AuthService.get_user(current_user['uid'])