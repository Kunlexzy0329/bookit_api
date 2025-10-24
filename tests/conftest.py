import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.session import SessionLocal
from app.db.base import Base
from app.db.session import engine

@pytest.fixture(scope='session')
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
        
@pytest.fixture()
def db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
