from fastapi import APIRouter, Session, HTTPException, status
from services.user_service import UserService

from database import get_db

user = APIRouter()

@user.post("/user/postlogin")
def login(request : PostUserLogin, db : Session = Depends(get_db)):
    access_token = ""
    return access_token

@user.get("/user/{user_id}")
def retrieve_user(user_id : int, db : Session = Depends(get_db)):
    service = UserService(db)
    user = service.retrieve_user(user_id)
    return user

@user.post("/user")
def create_user(request : PostUserRequest, db : Session = Depends(get_db)):
    service = UserService(db)
    user = service.create_user(username, password, name, role)
    return user

@user.patch("/user/{user_id}")
def update_user(user_id : int, request : PostUserRequest, db : Session = Depends(get_db)):
    service = UserService(db)
    user = service.update_user(user_id)
    return user

@user.delete("/user/{user_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_user(user_id : int, db : Session = Depends(get_db)):
    service = UserService(db)
    service.remove_user(user_id)