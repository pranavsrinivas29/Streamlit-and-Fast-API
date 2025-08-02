from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI() 

@app.get("/")
def read_root():
    return "Hello People!"

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item id": item_id}


@app.get("/search")
def search_item(q: str= ""):
    return {"query": q}

class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True
    
@app.post("/items/")
def create_item(item: Item):
    return {"item": item}

@app.post("/response_model/", response_model=Item)
def respond(item: Item):
    return Item


# Full model with sensitive data
class UserInDB(BaseModel):
    username: str
    email: str
    password: str  # sensitive!

# Output model (filtered)
class UserPublic(BaseModel):
    username: str
    email: str

@app.get("/user/", response_model=UserPublic)
def get_user():
    # Simulate DB record
    user = UserInDB(username="john", email="john@example.com", password="secret123")
    return user

@app.post("/post_user", response_model=UserPublic)
def post_user(user: UserInDB):
    return user