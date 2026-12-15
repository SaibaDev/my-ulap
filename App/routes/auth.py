from fastapi import APIRouter
from pydantic import BaseModel

class User(BaseModel):
   name:str
   email:str


router=APIRouter()

@router.get("/auth")

def auth():
    return{"message": "This is the auth page!"}

@router.post("/auth/register")
def register(user:User):
    return{
        "message": "USER REGISTRATION SUCCESSFUL",
        "name": user.name,
        "email": user.email
    }
