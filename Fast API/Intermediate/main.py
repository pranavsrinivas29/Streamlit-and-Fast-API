from fastapi import FastAPI
from routes import items
from database import Base, engine
from models import models 
app = FastAPI()

# Create database tables from models
Base.metadata.create_all(bind=engine)

app.include_router(items.router)