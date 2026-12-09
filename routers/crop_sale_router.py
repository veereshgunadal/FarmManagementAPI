from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from services.crop_sale_service import CropSaleService
from services.user_service import UserService
from database import get_db
from security_dependancy import get_authenticated_user

from schemas.crop_sale_schema import PostCropSaleRequest


crop_sale = APIRouter()

@crop_sale.get("/crop_sale/{crop_sale_id}")
def retrieve_crop_sale(crop_sale_id : int, db : Session = Depends(get_db)):
    service = CropSaleService(db)
    crop_sale = service.retrieve_crop_sale(crop_sale_id)
    return crop_sale

@crop_sale.get("/crop_sale")
def retrieve_all_crop_sale(financial_year_id : int, db : Session = Depends(get_db)):
    service = CropSaleService(db)
    all_crop_sale = service.retrieve_all_crop_sale(financial_year_id)
    return all_crop_sale

@crop_sale.post("/crop_sale")
def create_crop_sale(request : PostCropSaleRequest, db : Session = Depends(get_db), user_details : tuple = Depends(get_authenticated_user)):
    user_id, role = user_details
    service = UserService(db)
    user = service.retrieve_user(user_id)
    if user is None:
        raise HTTPException(status_code = 404, detail = "Customer doesnot exist")
    print(request.crop_name, request.sale_date, request.quantity, request.unit, request.total_amount, request.description)
    crop_name = request.crop_name
    sale_date = request.sale_date
    quantity = request.quantity
    total_amount = request.total_amount
    description = request.description
    user_name = user.name
    service = CropSaleService(db)
    crop_sale = service.create_crop_sale(crop_name, sale_date, quantity, total_amount, description, user_name)
    return crop_sale
"""
@crop_sale.patch("/crop_sale/{crop_sale_id}")
def update_crop_sale(crop_sale_id : int, request : PostCropSaleRequest, db : Session = Depends(get_db)):
    service = CropSaleService(db)
    crop_sale = service.update_crop_sale(crop_sale_id)
    return crop_sale

@crop_sale.delete("/crop_sale/{crop_sale_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_crop_sale(crop_sale_id : int, db : Session = Depends(get_db)):
    service = CropSaleService(db)
    service.remove_crop_sale(crop_sale_id)
"""