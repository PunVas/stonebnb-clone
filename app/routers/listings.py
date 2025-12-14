from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas import listing as listing_schema
from app.crud import listing as listing_crud
from app.auth.jwt_handler import verify_access_token
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(tags=["Listings"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = verify_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    # For simplicity, just return user_id from token if we stored it, or fetch user
    # We stored email. Let's fetch user.
    from app.crud.user import get_user_by_email
    email = payload.get("sub")
    user = get_user_by_email(db, email=email)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user

@router.get("/listings", response_model=List[listing_schema.Listing])
def read_listings(
    skip: int = 0, 
    limit: int = 20, 
    location: Optional[str] = None,
    min_price: Optional[int] = None,
    max_price: Optional[int] = None,
    guests: Optional[int] = None,
    db: Session = Depends(get_db)
):
    if min_price is not None and min_price < 0:
        raise HTTPException(status_code=400, detail="Minimum price must be non-negative")
    if max_price is not None and max_price < 0:
        raise HTTPException(status_code=400, detail="Maximum price must be non-negative")
    if min_price is not None and max_price is not None and min_price > max_price:
        raise HTTPException(status_code=400, detail="Minimum price cannot be greater than maximum price")
    if guests is not None and guests < 1:
        raise HTTPException(status_code=400, detail="Guests must be at least 1")

    listings = listing_crud.get_listings(db, skip=skip, limit=limit, 
                                         location=location, min_price=min_price, 
                                         max_price=max_price, guests=guests)
    return listings

@router.get("/listings/{id}", response_model=listing_schema.Listing)
def read_listing(id: int, db: Session = Depends(get_db)):
    listing = listing_crud.get_listing(db, listing_id=id)
    if listing is None:
        raise HTTPException(status_code=404, detail="Listing not found")
    return listing

@router.post("/listings", response_model=listing_schema.Listing)
def create_listing(listing: listing_schema.ListingCreate, 
                   current_user: User = Depends(get_current_user), 
                   db: Session = Depends(get_db)):
    return listing_crud.create_listing(db=db, listing=listing, user_id=current_user.id)
