from fastapi import APIRouter, Session, HTTPException, status
from services.land_development_service import LandDevelopmentService
from database import get_db

crop_expense = APIRouter()

@user.get("/land_development/{development_id}")
def retrieve_land_development(development_id : int, db : Session = Depends(get_db)):
    service = LandDevelopmentService(db)
    user = service.retrieve_land_development(development_id)
    return land_development

@user.post("/land_development")
def create_crop_sale(request : PostUserRequest, db : Session = Depends(get_db)):
    service = LandDevelopmentService(db)
    user = service.create_land_development(category_id, description, amount, created_by, is_deleted)
    return land_development

@user.patch("/land_development/{development_id}")
def update_crop_sale(development_id : int, request : PostUserRequest, db : Session = Depends(get_db)):
    service = LandDevelopmentService(db)
    user = service.update_land_development(development_id)
    return land_development

@user.delete("/land_development/{development_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_crop_sale(development_id : int, db : Session = Depends(get_db)):
    service = LandDevelopmentService(db)
    service.remove_land_development(development_id)