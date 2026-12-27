
from fastapi import FastAPI

app = FastAPI()

# Query Parameters
@app.get("/products")
def get_product(price: int = 100):
    return {"price": price}


# Multiple Query Parameters
@app.get("/users")
def get_user(user_id: int = 0, user_name: str = None):
    return {
        "user_id": user_id,
        "user_name": user_name
    }
