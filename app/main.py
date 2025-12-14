from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.models import user, listing, booking

# Create tables (for simplicity in development)
Base.metadata.create_all(bind=engine)

from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Stonebnb API")

origins = [
    "http://localhost",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.routers import auth, listings, bookings
app.include_router(auth.router)
app.include_router(listings.router)
app.include_router(bookings.router)

app.mount("/static", StaticFiles(directory="frontend"), name="static")

# Also mount root to frontend for index.html convenience if desired, 
# or just rely on user opening file. 
# But for a "web app" it's better if the server serves the HTML.
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
