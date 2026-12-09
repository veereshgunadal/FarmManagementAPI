from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from services.land_development_service import LandDevelopmentService
from services.user_service import UserService

from database import get_db

from security_dependancy import get_authenticated_user
from schemas.land_development_schema import PostLandDevelopmentRequest

land_development = APIRouter()

@land_development.get("/land_development/{development_id}")
def retrieve_land_development(development_id : int, db : Session = Depends(get_db)):
    service = LandDevelopmentService(db)
    land_development = service.retrieve_land_development(development_id)
    return land_development

@land_development.get("/land_development")
def retrieve_all_land_development(financial_year_id : int, db : Session = Depends(get_db)):
    service = LandDevelopmentService(db)
    land_development = service.retrieve_all_land_development(financial_year_id)
    return land_development

@land_development.post("/land_development")
def create_crop_sale(request : PostLandDevelopmentRequest, db : Session = Depends(get_db), user_details : tuple = Depends(get_authenticated_user)):
    user_id, role = user_details
    service = UserService(db)
    user = service.retrieve_user(user_id)
    if user is None:
        raise HTTPException(status_code = 404, detail = "Customer doest not exist")
    user_name = user.name
    category_name = request.category_name
    expense_date = request.expense_date
    description = request.description
    amount = request.amount
    service = LandDevelopmentService(db)
    land_development = service.create_land_development(category_name, expense_date, description, amount, user_name)
    return land_development

"""
@land_development.patch("/land_development/{development_id}")
def update_crop_sale(development_id : int, request : PostLandDevelopmentRequest, db : Session = Depends(get_db)):
    service = LandDevelopmentService(db)
    land_development = service.update_land_development(development_id)
    return land_development

@land_development.delete("/land_development/{development_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_crop_sale(development_id : int, db : Session = Depends(get_db)):
    service = LandDevelopmentService(db)
    service.remove_land_development(development_id)
"""