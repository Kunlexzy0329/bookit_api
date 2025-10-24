from fastapi import FastAPI
from app.utils.logging import configure_logging
from app.core.config import settings
from app.api import auth, users, services as services_router, bookings as bookings_router, reviews as reviews_router
from app.db.session import engine
from app.db.base import Base

configure_logging()
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(services_router.router)
app.include_router(bookings_router.router)
app.include_router(reviews_router.router)


@app.get('/')
def root():
    return {'status': 'ok'}
