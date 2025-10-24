from pydantic import BaseModel, EmailStr, constr, conint
from typing import Optional
from datetime import datetime
from enum import Enum


class Role(str, Enum):
    user = 'user'
    admin = 'admin'

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: constr(min_length=8)

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: Role
    created_at: datetime
    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'


class ServiceCreate(BaseModel):
    title: str
    description: Optional[str]
    price: float
    duration_minutes: int
    is_active: Optional[bool] = True

class ServiceOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    price: float
    duration_minutes: int
    is_active: bool
    created_at: datetime
    class Config:
        orm_mode = True

class BookingCreate(BaseModel):
    service_id: int
    start_time: datetime

class BookingOut(BaseModel):
    id: int
    user_id: int
    service_id: int
    start_time: datetime
    end_time: datetime
    status: str
    created_at: datetime
    class Config:
        orm_mode = True


class ReviewCreate(BaseModel):
    booking_id: int
    rating: conint(ge=1, le=5)
    comment: Optional[str]


class ReviewOut(BaseModel):
    id: int
    booking_id: int
    rating: int
    comment: Optional[str]
    created_at: datetime
    class Config:
        orm_mode = True
