from fastapi import FastAPI,Request
from starlette.middleware.cors import CORSMiddleware


app = FastAPI()

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/login")
async def login(request: Request):
    data = await request.json()
    return {"data owned": data}

@app.post("/register")
async def register(request:Request):
    data = await request.json()
    return {"Hello": data}