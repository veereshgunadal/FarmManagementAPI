from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from services.user_service import UserService
from security import create_access_token

from schemas.user_schema import PostUserLogin, PostUserRequest

from database import get_db

user = APIRouter()

@user.post("/user/postlogin")
def login(request : PostUserLogin, db : Session = Depends(get_db)):
    user_id = request.user_id
    password = request.password
    role = request.role
    service = UserService(db)
    user = service.retrieve_user(user_id)

    if user is None:
        raise HTTPException(status_code = 404, detail = "User does not exist")

    if user.password != password or user.role != role:
        raise HTTPException(status_code = 400, detail = "Invalid credentials")
    access_token = create_access_token(user_id, role)
    return {"access_token" : access_token}

@user.get("/user/{user_id}")
def retrieve_user(user_id : int, db : Session = Depends(get_db)):
    service = UserService(db)
    user = service.retrieve_user(user_id)
    return user

@user.post("/user")
def create_user(request : PostUserRequest, db : Session = Depends(get_db)):
    username = request.username
    password = request.password
    name = request.name
    role = request.role
    service = UserService(db)
    user = service.create_user(username, password, name, role)
    return user

"""
@user.patch("/user/{user_id}")
def update_user(user_id : int, request : PostUserRequest, db : Session = Depends(get_db)):
    service = UserService(db)
    user = service.update_user(user_id)
    return user

@user.delete("/user/{user_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_user(user_id : int, db : Session = Depends(get_db)):
    service = UserService(db)
    service.remove_user(user_id)
"""