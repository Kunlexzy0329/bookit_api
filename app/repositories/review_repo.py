from sqlalchemy.orm import Session
from app.models import Review

class ReviewRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, review: Review):
        self.db.add(review)
        self.db.commit()
        self.db.refresh(review)
        return review
    
    def get_by_booking(self, booking_id: int):
        return self.db.query(Review).filter(Review.booking_id == booking_id).first()
    
    def list_for_service(self, service_id: int):
        return self.db.query(Review).join(Review.booking).filter(Review.booking.has(service_id=service_id)).all()
    
    def get(self, id: int):
        return self.db.query(Review).filter(Review.id == id).first()
    
    def update(self, review: Review, **patch):
        for k, v in patch.items():
            setattr(review, k, v)
        self.db.commit()
        self.db.refresh(review)
        return review
    
    def delete(self, review: Review):
        self.db.delete(review)
        self.db.commit()
