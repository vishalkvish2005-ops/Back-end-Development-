from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

app = FastAPI()


# Custom Exception
class UserNotFoundException(Exception):
    def __init__(self, name: str):
        self.name = name
        super().__init__(f"User {name} not found")


# Global Exception Handler
@app.exception_handler(UserNotFoundException)
async def user_not_found_handler(
    request: Request,
    exc: UserNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "error": f"User {exc.name} not found"
        }
    )


# HTTPException
@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id != 1:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {"id": 1, "name": "Vishal"}


# Custom Exception API
@app.get("/user/{name}")
def get_user_by_name(name: str):
    if name.lower() != "vishal":
        raise UserNotFoundException(name)

    return {"name": name}