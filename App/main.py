from fastapi import FastAPI
from pydantic import BaseModel
from App.routes.auth import router as auth_router
from App.database.connection import engine
from App.database.base import Base
from App.models.user import User 

Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(auth_router)

class UserSchema(BaseModel):
   name:str
   email:str



@app.get("/")
def home():
 return {"message": "Welcome to my Cloud!"}

@app.get("/about")
def about():
    return {"message": "This is the about page!"}

@app.get("/status")
def status():
   return{"Status": "This application is running smoothly!"}

@app.get("/dashboard")
def dashboard():
   return{"message": "This is the dashboard page!"}

