from fastapi import APIRouter, Depends, HTTPException, status
from app.api.deps import get_db, get_current_user
from app.services.review_service import ReviewService
from app.schemas import ReviewCreate, ReviewOut

router = APIRouter(prefix='/reviews', tags=['reviews'])

@router.post('', response_model=ReviewOut, status_code=status.HTTP_201_CREATED)
def create_review(payload: ReviewCreate, user = Depends(get_current_user), db = Depends(get_db)):
    svc = ReviewService(db)
    return svc.create_review(user.id, payload.booking_id, payload.rating, payload.comment)

@router.get('/service/{service_id}', response_model=list[ReviewOut])
def list_service_reviews(service_id: int, db = Depends(get_db)):
    svc = ReviewService(db)
    return svc.list_for_service(service_id)

@router.patch('/{id}', response_model=ReviewOut)
def patch_review(id: int, payload: dict, user = Depends(get_current_user), db = Depends(get_db)):
    svc = ReviewService(db)
    review = svc.get(id)
    if not review:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return svc.update(review, user.id, **payload)

@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_review(id: int, user = Depends(get_current_user), db = Depends(get_db)):
    svc = ReviewService(db)
    review = svc.get(id)
    if not review:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    svc.delete(review, user.id, is_admin=(user.role.value == 'admin'))
    return None
