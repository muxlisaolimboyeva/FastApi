from typing import Optional, List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


@app.get('/')
def read_root():
    return {"message": "Hello World"}


# Routing (Endpointlar)
@app.get("/users")
def get_users():
    return ['Ali', 'Vali']


@app.get('/products')
def get_products():
    return ['Phone', 'Laptop']


# Path Parameter  ( /users/5 → {"user_id": 5} )
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}


# Query Parameter ( /items/?skip=5&limit=20 )
@app.get('/items/')
def read_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}


class User(BaseModel):
    id: Optional[int] = None
    name: str
    age: int


db: List[User] = []


# CREATE (POST)
@app.post('/users')
def create_users(user: User):
    user.id = len(db) + 1
    db.append(user)
    return {"message": "User created", "data": user}


# READ (GET)
@app.get("/users")
def get_users():
    return db


# UPDATE (PUT)
@app.put('/users/{user_id}')
def update_user(user_id: int, updated_user: User):
    for index, user in enumerate(db):
        if user.id == user_id:
            updated_user.id = user_id
            db[index] = updated_user
            return {"message": "Update", "data": updated_user}
    raise HTTPException(status_code=404, detail="User not fount")


# DELETE
@app.delete('/users/{user_id}')
def delete_user(user_id: int):
    for index, user in enumerate(db):
        if user.id == user_id:
            db.pop(index)
            return {"message": "Deleted"}
    raise HTTPException(status_code=404, detail="User not found")

