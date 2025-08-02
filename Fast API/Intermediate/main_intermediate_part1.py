from fastapi import FastAPI, Depends
from fastapi import HTTPException, Header, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm


from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
import time

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

"""
skip: offest value to skip the first n records
limit: how many values to return
"""
def common_param(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

@app.get("/items/")
def read_items(pagination: dict = Depends(common_param)):
    return pagination


def get_current_user(token: str = ""):
    if token != "secret":
        raise HTTPException(status_code=401, detail="Invalid token")
    return {"username": "alice"}

# This will add the "Authorize" button in Swagger
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    if form_data.username == "secret" and form_data.password == "password":
        return {"access_token": "secret", "token_type": "bearer"}
    raise HTTPException(status_code=400, detail="Incorrect username or password")


def get_current_user_token(token: str = Depends(oauth2_scheme)):
    if token != "secret":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    return {"username": "admin"}


@app.get("/secure/")
def secure_endpoint(user: dict = Depends(get_current_user_token)):
    return {"message": f"Hello, {user['username']}"}

#########################################################
"""
Middleware and enabling CORS
"""
#########################################################

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    
    print(f"{request.method} {request.url.path} - {round(process_time, 4)}s")
    
    return response


origins = [
    "http://localhost:3000",  # React/Next.js frontend
    "http://localhost:4200",  # Angular
    "http://127.0.0.1:5500",  # VS Code Live Server
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # allow specific domains
    allow_credentials=True,
    allow_methods=["*"],     # allow all HTTP methods
    allow_headers=["*"],     # allow all headers
)