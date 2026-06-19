# Airbnb Core Clone

A robust, production-style property search and booking application built with FastAPI, SQLAlchemy, and a minimal vanilla JS frontend.

## Features

- **Authentication**: Secure JWT-based signup and login.
- **Listings**: Browse properties with filtering (Location, Price, Guests).
- **Bookings**: Atomic booking logic preventing invalid overlapping reservations.
- **Frontend**: Clean, responsive UI without heavy frameworks.
- **Infrastructure**: Dockerized backend and CI/CD with GitHub Actions.

## Tech Stack

- **Backend**: Python 3.10+, FastAPI, SQLAlchemy, SQLite.
- **Frontend**: HTML5, CSS3, Vanilla JavaScript.
- **Testing**: Pytest.
- **DevOps**: Docker, Docker Compose, GitHub Actions.

## 🚀 Deployment (Render.com)

This project is configured for easy deployment on [Render](https://render.com).

1.  **Push to GitHub**: Ensure your code is in a GitHub repository.
2.  **Create Web Service**:
    *   Go to Render Dashboard > New > Web Service.
    *   Connect your repository.
    *   Render will detect `render.yaml` (Blueprint) or `Dockerfile`.
3.  **Persistence**:
    *   The `render.yaml` blueprint requests a **Disk** (`sqlite-data`) to persist the database.
    *   This ensures your data isn't lost when the server restarts.
4.  **Seed Data**:
    *   Once deployed, use the **Shell** tab in Render to run:
        ```bash
        python -m app.seed
        ```
    *   Or add it as a Build Command if you want it to run on every deploy (careful with duplicates, though standard seed scripts check existence).

## Architecture & Conflict Prevention

### Atomic Booking Logic
We strictly prevent double bookings by checking for overlaps within a transaction:
`StartNew < EndExisting AND EndNew > StartExisting`

If this condition is met for any existing booking for the same listing, the new booking is rejected with a `409 Conflict`.

## Setup & Running Locally

### Prerequisites
- Docker & Docker Compose

### Run with Docker (Recommended)
1. Clone the repo.
2. Run:
   ```bash
   docker-compose up --build
   ```
3. Open `http://localhost:8000/` in your browser.

### Run Manually
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start server:
   ```bash
   uvicorn app.main:app --reload
   ```
3. Open `frontend/index.html` or access via `http://localhost:8000/` if serving static files.

## Testing
Run unit tests:
```bash
pytest
```

## API Documentation
Once running, visit `http://localhost:8000/docs` for the interactive Swagger UI.

### Example API Calls
**Signup:**
`POST /auth/signup`
```json
{
  "email": "user@example.com",
  "password": "securepassword"
}
```

**Create Booking:**
`POST /bookings` (Auth required)
```json
{
  "listing_id": 1,
  "start_date": "2023-12-20",
  "end_date": "2023-12-25"
}
```



this counts as a change 
