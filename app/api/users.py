from fastapi import APIRouter, Depends
from app.api.deps import get_current_user, get_db
from app.schemas import UserOut

router = APIRouter(prefix='')

@router.get('/me', response_model=UserOut)
def me(user = Depends(get_current_user)):
    return user

@router.patch('/me', response_model=UserOut)
def patch_me(data: dict, user = Depends(get_current_user), db = Depends(get_db)):
    if 'name' in data:
        user.name = data['name']
    db.commit()
    db.refresh(user)
    return user
