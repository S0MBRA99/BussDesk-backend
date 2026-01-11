from fastapi import FastAPI, Request
from starlette.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, EmailStr
from app.database import init_db


# To start app use: uvicorn main:app --reload

app = FastAPI()

origins = [
    "http://localhost:3000",
]
# Create tables
init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def redirect_to_auth():
    return RedirectResponse(url="/auth")

@app.post("/login")
async def login(request: Request):
    data = await request.json()
    required = [
        "email",
        "password"
    ]
    for key in required:
        if key not in data:
            return {"msn": f"bad request no {key} send"}
        if not data[key]:
            return {"msn": f"bad request no content in {key} send"}
    return {"data owned": data}

@app.post("/register/user")
async def register_user(request: Request):
    data = await request.json()
    required = [
        "userName",
        "userEmail",
        "userPhone",
        "userPassword"
    ]
    for key in required:
        if key not in data:
            return {"msn": f"bad request no {key} send"}
        if not data[key]:
            return {"msn": f"bad request no content in {key} send"}
    return {"data owned": data}

@app.post("/register/company")
async def register_company(request: Request):
    data = await request.json()
    required = [
        "companyName",
        "companyEmail",
        "password",
        "adminName",
        "companyPhone",
        "country"
    ]
    for key in required:
        if key not in data:
            return {"msn": f"bad request no {key} send"}
        if not data[key]:
            return {"msn": f"bad request no content in {key} send"}
    return {"data owned": data}
