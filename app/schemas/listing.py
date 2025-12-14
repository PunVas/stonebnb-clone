from pydantic import BaseModel
from typing import Optional

class ListingBase(BaseModel):
    title: str
    description: str
    price: int
    location: str
    guests: int
    image_url: Optional[str] = None

class ListingCreate(ListingBase):
    pass

class Listing(ListingBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True
