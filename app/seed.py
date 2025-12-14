from app.database import SessionLocal, engine
from app.models.user import User
from app.models.listing import Listing
from app.models.booking import Booking
from app.auth.hashing import Hash

def seed():
    # Create tables just in case
    # Base.metadata.create_all(bind=engine) # Assumed created by main
    
    db = SessionLocal()
    
    # 1. Create Users
    users_data = [
        {"email": "host@airbnb.com", "password": "password123"},
        {"email": "guest@airbnb.com", "password": "password123"},
    ]
    
    users = []
    for u in users_data:
        existing = db.query(User).filter(User.email == u["email"]).first()
        if not existing:
            print(f"Creating user {u['email']}")
            new_user = User(email=u["email"], hashed_password=Hash.bcrypt(u["password"]))
            db.add(new_user)
            db.commit() # Commit to get ID
            db.refresh(new_user)
            users.append(new_user)
        else:
            print(f"User {u['email']} exists")
            users.append(existing)
            
    host_id = users[0].id
    
    # 2. Create Listings
    listings_data = [
        {
            "title": "Cozy Apartment in NYC",
            "description": "Beautiful 1BR apartment in the heart of Manhattan. Walking distance to Central Park.",
            "price": 150,
            "location": "New York, NY",
            "guests": 2,
            "owner_id": host_id,
            "image_url": "https://images.unsplash.com/photo-1493809842364-78817add7ffb?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
        },
        {
            "title": "Beachfront Villa in Miami",
            "description": "Stunning ocean views, private pool, and direct beach access. Perfect for vacations.",
            "price": 450,
            "location": "Miami, FL",
            "guests": 6,
            "owner_id": host_id,
            "image_url": "https://images.unsplash.com/photo-1499793983690-e29da59ef1c2?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
        },
        {
            "title": "Modern Loft in San Francisco",
            "description": "Spacious loft with industrial design. Close to tech hubs and great coffee shops.",
            "price": 200,
            "location": "San Francisco, CA",
            "guests": 3,
            "owner_id": host_id,
            "image_url": "https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
        },
        {
            "title": "Mountain Cabin in Colorado",
            "description": "Rustic cabin with fireplace and hot tub. Ideal for ski trips or summer hiking.",
            "price": 300,
            "location": "Aspen, CO",
            "guests": 8,
            "owner_id": host_id,
            "image_url": "https://images.unsplash.com/photo-1449156493391-d2cfa28e468b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
        },
        {
            "title": "Charming Studio in Paris",
            "description": "Romantic studio near the Eiffel Tower. Authentic Parisian experience.",
            "price": 120,
            "location": "Paris, France",
            "guests": 2,
            "owner_id": host_id,
            "image_url": "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
        },
        {
            "title": "Luxury Penthouse in Dubai",
            "description": "Sky-high luxury with panoramic views of the Burj Khalifa.",
            "price": 800,
            "location": "Dubai, UAE",
            "guests": 4,
            "owner_id": host_id,
            "image_url": "https://images.unsplash.com/photo-1512918760532-3ed64bc8066e?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
        }
    ]
    
    for l in listings_data:
        existing = db.query(Listing).filter(Listing.title == l["title"]).first()
        if not existing:
            print(f"Creating listing: {l['title']}")
            new_listing = Listing(**l)
            db.add(new_listing)
        else:
            print(f"Listing {l['title']} exists")
            
    db.commit()
    db.close()
    print("Database seeded successfully!")

if __name__ == "__main__":
    seed()
