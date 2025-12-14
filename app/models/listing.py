from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Listing(Base):
    __tablename__ = "listings"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    price = Column(Integer)  # Price per night in cents or simple integer
    location = Column(String, index=True)
    guests = Column(Integer)
    image_url = Column(String, nullable=True)
    
    owner_id = Column(Integer, ForeignKey("users.id"))
    
    # helper for checking availability later if needed, or relationship to bookings
    bookings = relationship("Booking", back_populates="listing")
