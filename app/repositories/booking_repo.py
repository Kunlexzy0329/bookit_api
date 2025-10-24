from sqlalchemy.orm import Session
from app.models import Booking

class BookingRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, booking: Booking):
        self.db.add(booking)
        self.db.commit()
        self.db.refresh(booking)
        return booking
    
    def get(self, id: int):
        return self.db.query(Booking).filter(Booking.id == id).first()
    
    def list_for_user(self, user_id: int):
        return self.db.query(Booking).filter(Booking.user_id == user_id).all()
    
    def list_all(self, status=None, from_dt=None, to_dt=None):
        qry = self.db.query(Booking)
        if status:
            qry = qry.filter(Booking.status == status)
        if from_dt:
            qry = qry.filter(Booking.start_time >= from_dt)
        if to_dt:
            qry = qry.filter(Booking.start_time <= to_dt)
        return qry.all()
    
    def update(self, booking: Booking, **patch):
        for k, v in patch.items():
            setattr(booking, k, v)
        self.db.commit()
        self.db.refresh(booking)
        return booking
    
    def delete(self, booking: Booking):
        self.db.delete(booking)
        self.db.commit()
