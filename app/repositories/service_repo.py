from sqlalchemy.orm import Session
from app.models import Service


class ServiceRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, service: Service):
        self.db.add(service)
        self.db.commit()
        self.db.refresh(service)
        return service
    
    def list(self, q=None, price_min=None, price_max=None, active=None):
        qry = self.db.query(Service)
        if q:
            qry = qry.filter(Service.title.ilike(f'%{q}%'))
        if price_min is not None:
            qry = qry.filter(Service.price >= price_min)
        if price_max is not None:
            qry = qry.filter(Service.price <= price_max)
        if active is not None:
            qry = qry.filter(Service.is_active == active)
        return qry.all()
    
    def get(self, id: int):
        return self.db.query(Service).filter(Service.id == id).first()
    
    def update(self, service: Service, **patch):
        for k, v in patch.items():
            setattr(service, k, v)
        self.db.commit()
        self.db.refresh(service)
        return service
    
    def delete(self, service: Service):
        self.db.delete(service)
        self.db.commit()
