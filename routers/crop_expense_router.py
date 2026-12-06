from fastapi import APIRouter, Session, HTTPException, status
from services.crop_expense_service import CropExpenseService
from database import get_db

crop_expense = APIRouter()

@user.get("/crop_expense/{crop_expense_id}")
def retrieve_crop_expense(crop_expense_id : int, db : Session = Depends(get_db)):
    service = CropExpenseService(db)
    user = service.retrieve_crop_expense(crop_expense_id)
    return crop_expense

@user.post("/crop_expense")
def create_crop_expense(request : PostUserRequest, db : Session = Depends(get_db)):
    service = CropExpenseService(db)
    user = service.create_crop_expense(financial_year_id, category_id, description, total_amount, owner_paid , 
                    partner_paid, owner_percentage, partner_percentage, created_at, created_by,
                    is_deleted)
    return crop_expense

@user.patch("/crop_expense/{crop_expense_id}")
def update_crop_expense(crop_expense_id : int, request : PostUserRequest, db : Session = Depends(get_db)):
    service = CropExpenseService(db)
    user = service.update_crop_expense(crop_expense_id)
    return crop_expense

@user.delete("/crop_expense/{crop_expense_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_crop_expense(crop_expense_id : int, db : Session = Depends(get_db)):
    service = CropExpenseService(db)
    service.remove_crop_expense(crop_expense_id)