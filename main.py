from fastapi import FastAPI
from app.database import engine, base
from app.models.user import User
app = FastAPI()  
base.metadata.create_all(engine)