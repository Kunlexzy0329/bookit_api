from fastapi import HTTPException, status
from app.repositories.review_repo import ReviewRepository
from app.repositories.booking_repo import BookingRepository
from app.models import Review, BookingStatus


class ReviewService:
    def __init__(self, db):
        self.repo = ReviewRepository(db)
        self.booking_repo = BookingRepository(db)

    def create_review(self, user_id: int, booking_id: int, rating: int, comment: str = None):
        booking = self.booking_repo.get(booking_id)
        if not booking:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Booking not found')
        if booking.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Not owner of booking')
        if booking.status != BookingStatus.completed:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Can only review completed bookings')
        if self.repo.get_by_booking(booking_id):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Booking already reviewed')
        review = Review(booking_id=booking_id, rating=rating, comment=comment)
        return self.repo.create(review)
    
    def list_for_service(self, service_id: int):
        return self.repo.list_for_service(service_id)
    
    def get(self, id: int):
        return self.repo.get(id)
    
    def update(self, review, user_id: int, **patch):
        booking = self.booking_repo.get(review.booking_id)
        if booking.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Not owner')
        return self.repo.update(review, **patch)
    
    def delete(self, review, user_id: int, is_admin: bool = False):
        booking = self.booking_repo.get(review.booking_id)
        if booking.user_id != user_id and not is_admin:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Not authorized')
        self.repo.delete(review)
