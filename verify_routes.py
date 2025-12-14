from fastapi import FastAPI, APIRouter
from fastapi.staticfiles import StaticFiles
from fastapi.testclient import TestClient
import os

# Ensure frontend dir exists
os.makedirs("frontend", exist_ok=True)
if not os.path.exists("frontend/index.html"):
    with open("frontend/index.html", "w") as f:
        f.write("<html>Index</html>")

app = FastAPI()

# 1. Include Router First
router = APIRouter()
@router.post("/auth/signup")
def signup():
    return {"msg": "ok"}

app.include_router(router)

# 2. Mount StaticFiles at root
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

client = TestClient(app)

print(f"Testing POST /auth/signup...")
response = client.post("/auth/signup")
print(f"Status Code: {response.status_code}")
print(f"Response: {response.json() if response.ok else response.text}")
