from pydantic import BaseModel
from datetime import date

class BookingBase(BaseModel):
    start_date: date
    end_date: date
    listing_id: int

class BookingCreate(BookingBase):
    pass

class Booking(BookingBase):
    id: int
    user_id: int

    class Config:
        orm_mode = True
