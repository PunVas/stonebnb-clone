from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas import booking as booking_schema
from app.crud import booking as booking_crud
from app.routers.listings import get_current_user # reuse auth dependency

router = APIRouter(tags=["Bookings"])

@router.post("/bookings", response_model=booking_schema.Booking)
def create_booking(booking: booking_schema.BookingCreate, 
                   current_user: User = Depends(get_current_user), 
                   db: Session = Depends(get_db)):
    # Validate dates
    if booking.start_date >= booking.end_date:
        raise HTTPException(status_code=400, detail="Start date must be before end date")
        
    db_booking = booking_crud.create_booking(db=db, booking=booking, user_id=current_user.id)
    if not db_booking:
        raise HTTPException(status_code=409, detail="Booking conflict: Dates already booked")
        
    return db_booking

@router.get("/bookings/me", response_model=List[booking_schema.Booking])
def read_user_bookings(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return booking_crud.get_user_bookings(db, user_id=current_user.id)
