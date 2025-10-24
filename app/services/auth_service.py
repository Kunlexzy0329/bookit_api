from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import User, RoleEnum
from app.repositories.user_repo import UserRepository
from app.utils.security import hash_password, verify_password, create_access_token, create_refresh_token

class AuthService:
    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)

    def register(self, name: str, email: str, password: str):
        if self.user_repo.get_by_email(email):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Email already registered')
        user = User(name=name, email=email, password_hash=hash_password(password), role=RoleEnum.user)
        return self.user_repo.create(user)
    
    def login(self, email: str, password: str):
        user = self.user_repo.get_by_email(email)
        if not user or not verify_password(password, user.password_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid credentials')
        access = create_access_token(user.id)
        refresh = create_refresh_token(user.id)
        return {'access_token': access, 'refresh_token': refresh, 'user': user}
