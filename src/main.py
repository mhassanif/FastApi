from fastapi import FastAPI, HTTPException
from typing import List
from uuid import UUID
from models import User,Gender,Role

app = FastAPI()

db: List[User] = [
    User(
         id=UUID("f2ce0473-6c8f-4516-8a80-1cb042421718"),
         first_name="Jamila",
         last_name="Ahmed",
         gender=Gender.female,
         roles=[Role.student]
         ),
    User(
         id=UUID("1998c3ff-0084-476f-a4d1-3aa7f76efb5e"),
         first_name="Alex",
         last_name="Jones",
         gender=Gender.male,
         roles=[Role.admin,Role.user]
         )
]

@app.get("/")
async def root():
    return {"Hello": "Hassan"}

@app.get("/api/v1/users")
async def fetch_users():
     return db


@app.post("/api/v1/users")
async def register_user(user: User):
     db.append(user)
     return {"id":user.id}

@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id:UUID):
     for user in db:
          if user.id==user_id:
               db.remove(user)
               return user_id
     raise HTTPException(
          status_code=404,
          detail=f"user with id {user_id} does not exist"
     )