from datetime import timedelta
from fastapi import HTTPException, status
from app.repositories.booking_repo import BookingRepository
from app.repositories.service_repo import ServiceRepository
from app.models import Booking, BookingStatus

class BookingService:
    def __init__(self, db):
        self.db = db
        self.repo = BookingRepository(db)
        self.service_repo = ServiceRepository(db)

    def _get_service_end(self, start_time, duration_minutes):
        return start_time + timedelta(minutes=duration_minutes)
    def _is_conflicting(self, service_id: int, start_time, end_time) -> bool:
        q = self.db.query(Booking).filter(
            Booking.service_id == service_id,
            Booking.status != BookingStatus.cancelled,
            Booking.start_time < end_time,
            Booking.end_time > start_time,
        )
        return self.db.query(q.exists()).scalar()
    
    def create_booking(self, user_id: int, service_id: int, start_time):
        service = self.service_repo.get(service_id)
        if not service or not service.is_active:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Service not found or inactive')
        end_time = self._get_service_end(start_time, service.duration_minutes)
        if self._is_conflicting(service_id, start_time, end_time):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Booking conflict')
        booking = Booking(user_id=user_id, service_id=service_id, start_time=start_time, end_time=end_time)
        return self.repo.create(booking)
    
    def get_booking(self, booking_id: int):
        return self.repo.get(booking_id)
    
    def list_for_user(self, user_id: int):
        return self.repo.list_for_user(user_id)
    
    def list_all(self, **filters):
        return self.repo.list_all(**filters)
    
    def update_booking_user(self, booking, user_id: int, **patch):
        if booking.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Not owner')
        if booking.status not in (BookingStatus.pending, BookingStatus.confirmed):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Cannot modify booking in current status')
        if 'start_time' in patch:
            new_start = patch['start_time']
            service = self.service_repo.get(booking.service_id)
            new_end = self._get_service_end(new_start, service.duration_minutes)
            q = self.db.query(Booking).filter(
                Booking.service_id == booking.service_id,
                Booking.id != booking.id,
                Booking.status != BookingStatus.cancelled,
                Booking.start_time < new_end,
                Booking.end_time > new_start,
            )
            if self.db.query(q.exists()).scalar():
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Booking conflict')
            patch['end_time'] = new_end
        return self.repo.update(booking, **patch)
    
    def update_booking_admin(self, booking, **patch):
        return self.repo.update(booking, **patch)
    
    def delete_booking_user(self, booking, user_id: int):
        if booking.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Not owner')
        from datetime import datetime
        if booking.start_time <= datetime.utcnow():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Cannot delete booking after start time')
        self.repo.delete(booking)
        
    def delete_booking_admin(self, booking):
        self.repo.delete(booking)
