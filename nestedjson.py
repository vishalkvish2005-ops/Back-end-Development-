from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Adderess(BaseModel):
    city:str
    pincode:int
    
class User(BaseModel):
    name: str
    age: int
    Adderess:Adderess


@app.post("/users-create")
def get_user(user: User):
    return {
        "message": "user-created",
        "data": user
    }
