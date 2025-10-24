from app.repositories.service_repo import ServiceRepository
from app.models import Service

class ServiceService:
    def __init__(self, db):
        self.repo = ServiceRepository(db)

    def create(self, **data):
        svc = Service(**data)
        return self.repo.create(svc)
    
    def list(self, **filters):
        return self.repo.list(**filters)
    
    def get(self, id: int):
        return self.repo.get(id)
    
    def update(self, service: Service, **patch):
        return self.repo.update(service, **patch)
    
    def delete(self, service: Service):
        return self.repo.delete(service)
