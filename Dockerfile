FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app
COPY frontend/ ./frontend 
# We copy frontend effectively to serve it if valid, 
# or just because we might want to serve static files from FastAPI.
# However, our main.py doesn't serve StaticFiles yet.
# I should add StaticFiles support to main.py so the frontend works in Docker.

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
