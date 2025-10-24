from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import Optional
from app.api.deps import get_db, require_admin
from app.services.service_service import ServiceService
from app.schemas import ServiceCreate, ServiceOut

router = APIRouter(prefix='/services', tags=['services'])

@router.get('', response_model=list[ServiceOut])
def list_services(q: Optional[str] = Query(None), price_min: Optional[float] = None, price_max: Optional[float] = None, active: Optional[bool] = None, db = Depends(get_db)):
    svc = ServiceService(db)
    out = svc.list(q=q, price_min=price_min, price_max=price_max, active=active)
    return out

@router.get('/{id}', response_model=ServiceOut)
def get_service(id: int, db = Depends(get_db)):
    svc = ServiceService(db)
    item = svc.get(id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Service not found')
    return item

@router.post('', response_model=ServiceOut, status_code=status.HTTP_201_CREATED)
def create_service(payload: ServiceCreate, admin = Depends(require_admin), db = Depends(get_db)):
    svc = ServiceService(db)
    return svc.create(**payload.dict())
@router.patch('/{id}', response_model=ServiceOut)
def patch_service(id: int, payload: dict, admin = Depends(require_admin), db = Depends(get_db)):
    svc = ServiceService(db)
    item = svc.get(id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return svc.update(item, **payload)

@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_service(id: int, admin = Depends(require_admin), db = Depends(get_db)):
    svc = ServiceService(db)
    item = svc.get(id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    svc.delete(item)
    return None
