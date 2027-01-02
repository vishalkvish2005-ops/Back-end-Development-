
from fastapi import FastAPI, status,HTTPException

app = FastAPI()

@app.post("/create_user", status_code=status.HTTP_201_CREATED)
def create_user():
    return {"message": "user created"}


@app.get("/users")
def get_users():
    return{
        "status":"success",
        "message":"user_fatched",
        "data":{"name":"vishal"

        }
    }


@app.get("/users/{user_id}")
def get_users(user_id:int):
    if user_id !=1:
        raise HTTPException(
            status_code=404,
            detail="user not found"


        )
    return{
        "name":"vishal",
        "id":1,
        
    }