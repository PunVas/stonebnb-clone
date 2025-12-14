from sqlalchemy.orm import Session
from datetime import date
from app.models.booking import Booking
from app.schemas.booking import BookingCreate

def create_booking(db: Session, booking: BookingCreate, user_id: int):
    # Conflict check
    # Existing booking overlaps if (StartA <= EndB) and (EndA >= StartB)
    # Here: New Booking (Start, End). Existing (E_Start, E_End).
    # Overlap if: Start < E_End AND End > E_Start
    
    conflict = db.query(Booking).filter(
        Booking.listing_id == booking.listing_id,
        Booking.start_date < booking.end_date,
        Booking.end_date > booking.start_date
    ).first()
    
    if conflict:
        return None
        
    db_booking = Booking(**booking.dict(), user_id=user_id)
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking

def get_user_bookings(db: Session, user_id: int):
    return db.query(Booking).filter(Booking.user_id == user_id).all()
