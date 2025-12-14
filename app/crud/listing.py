from sqlalchemy import or_
from sqlalchemy.orm import Session
from app.models.listing import Listing
from app.schemas.listing import ListingCreate

def get_listings(db: Session, skip: int = 0, limit: int = 20, 
                 location: str = None, min_price: int = None, 
                 max_price: int = None, guests: int = None):
    query = db.query(Listing)
    
    if location:
        # Generic search across multiple fields if 'location' is provided (acting as search query)
        search = f"%{location}%"
        query = query.filter(
            or_(
                Listing.location.ilike(search),
                Listing.title.ilike(search),
                Listing.description.ilike(search)
            )
        )
    if min_price is not None:
        query = query.filter(Listing.price >= min_price)
    if max_price is not None:
        query = query.filter(Listing.price <= max_price)
    if guests is not None:
        query = query.filter(Listing.guests >= guests)
        
    return query.offset(skip).limit(limit).all()

def get_listing(db: Session, listing_id: int):
    return db.query(Listing).filter(Listing.id == listing_id).first()

def create_listing(db: Session, listing: ListingCreate, user_id: int):
    db_listing = Listing(**listing.dict(), owner_id=user_id)
    db.add(db_listing)
    db.commit()
    db.refresh(db_listing)
    return db_listing
