from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional
from app.api.deps import get_db, get_current_user
from app.services.booking_service import BookingService
from app.schemas import BookingCreate, BookingOut

router = APIRouter(prefix='/bookings', tags=['bookings'])
@router.post('', response_model=BookingOut, status_code=status.HTTP_201_CREATED)
def create_booking(payload: BookingCreate, user = Depends(get_current_user), db = Depends(get_db)):
    svc = BookingService(db)
    booking = svc.create_booking(user.id, payload.service_id, payload.start_time)
    return booking

@router.get('', response_model=list[BookingOut])
def list_bookings(user = Depends(get_current_user), db = Depends(get_db)):
    svc = BookingService(db)
    if user.role.value == 'admin':
        out = svc.list_all()
    else:
        out = svc.list_for_user(user.id)
    return out

@router.get('/{id}', response_model=BookingOut)
def get_booking(id: int, user = Depends(get_current_user), db = Depends(get_db)):
    svc = BookingService(db)
    b = svc.get_booking(id)
    if not b:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    if user.role.value != 'admin' and b.user_id != user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
    return b

@router.patch('/{id}', response_model=BookingOut)
def patch_booking(id: int, payload: dict, user = Depends(get_current_user), db = Depends(get_db)):
    svc = BookingService(db)
    booking = svc.get_booking(id)
    if not booking:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    if user.role.value == 'admin':
        return svc.update_booking_admin(booking, **payload)
    else:
        return svc.update_booking_user(booking, user.id, **payload)
    
@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_booking(id: int, user = Depends(get_current_user), db = Depends(get_db)):
    svc = BookingService(db)
    booking = svc.get_booking(id)
    if not booking:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    if user.role.value == 'admin':
        svc.delete_booking_admin(booking)
    else:
        svc.delete_booking_user(booking, user.id)
    return None
