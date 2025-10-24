from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas import UserCreate, Token
from app.db.session import SessionLocal
from app.services.auth_service import AuthService
from app.utils.security import decode_token, create_access_token, create_refresh_token

router = APIRouter(prefix='/auth', tags=['auth'])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
@router.post('/register', status_code=status.HTTP_201_CREATED, response_model=dict)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    svc = AuthService(db)
    user = svc.register(payload.name, payload.email, payload.password)
    return {'id': user.id, 'email': user.email}
@router.post('/login', response_model=Token)

def login(payload: dict, db: Session = Depends(get_db)):
    # payload expects {'email':..., 'password':...}
    email = payload.get('email')
    password = payload.get('password')
    svc = AuthService(db)
    out = svc.login(email, password)
    return {'access_token': out['access_token'], 'refresh_token': out['refresh_token']}

@router.post('/refresh', response_model=Token)
def refresh(token: dict, db: Session = Depends(get_db)):
    refresh_token = token.get('refresh_token')
    if not refresh_token:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='refresh_token required')
    payload = decode_token(refresh_token)
    if payload.get('type') != 'refresh':
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid token type')
    user_id = int(payload.get('sub'))
    access = create_access_token(user_id)
    refresh = create_refresh_token(user_id)
    return {'access_token': access, 'refresh_token': refresh}
    
@router.post('/logout')
def logout():
    return {'msg': 'logged out'}
