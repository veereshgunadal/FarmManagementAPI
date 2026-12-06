from fastapi import APIRouter, Session, HTTPException, status
from services.crop_sale_service import CropSaleService
from database import get_db

crop_expense = APIRouter()

@user.get("/crop_sale/{crop_sale_id}")
def retrieve_crop_sale(crop_sale_id : int, db : Session = Depends(get_db)):
    service = CropSaleService(db)
    user = service.retrieve_crop_sale(crop_sale_id)
    return crop_sale

@user.post("/crop_sale")
def create_crop_sale(request : PostUserRequest, db : Session = Depends(get_db)):
    service = CropSaleService(db)
    user = service.create_crop_sale(financial_year_id, category_id, description, total_amount, owner_paid , 
                    partner_paid, owner_percentage, partner_percentage, created_at, created_by,
                    is_deleted)
    return crop_sale

@user.patch("/crop_sale/{crop_sale_id}")
def update_crop_sale(crop_sale_id : int, request : PostUserRequest, db : Session = Depends(get_db)):
    service = CropSaleService(db)
    user = service.update_crop_sale(crop_sale_id)
    return crop_sale

@user.delete("/crop_sale/{crop_sale_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_crop_sale(crop_sale_id : int, db : Session = Depends(get_db)):
    service = CropSaleService(db)
    service.remove_crop_sale(crop_sale_id)