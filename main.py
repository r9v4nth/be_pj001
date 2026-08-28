from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="SimpleChat API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

DEMO_USER = {"username": "revanth", "password": "123456", "name": "Revanth"}
DEMO_TOKEN = "demo-token-123"


class LoginRequest(BaseModel):
    username: str
    password: str


class MessageRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"success": True, "message": "SimpleChat API is running"}


@app.get("/health")
def health():
    return {"success": True, "status": "healthy"}


@app.post("/login")
def login(data: LoginRequest):
    if data.username != DEMO_USER["username"] or data.password != DEMO_USER["password"]:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return {
        "success": True,
        "message": "Login successful",
        "token": DEMO_TOKEN,
        "user": {"username": DEMO_USER["username"], "name": DEMO_USER["name"]},
    }


def require_auth(authorization: str | None):
    if authorization != f"Bearer {DEMO_TOKEN}":
        raise HTTPException(status_code=401, detail="Unauthorized")


@app.get("/profile")
def profile(authorization: str | None = Header(default=None)):
    require_auth(authorization)
    return {
        "success": True,
        "user": {
            "username": DEMO_USER["username"],
            "name": DEMO_USER["name"],
            "status": "online",
        },
    }


@app.post("/echo")
def echo(data: MessageRequest, authorization: str | None = Header(default=None)):
    require_auth(authorization)
    return {"success": True, "message": data.message, "from": DEMO_USER["username"]}
