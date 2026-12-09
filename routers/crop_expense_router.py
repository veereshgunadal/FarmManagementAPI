from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from services.crop_expense_service import CropExpenseService
from services.expense_category_service import ExpenseCategoryService
from services.user_service import UserService
from database import get_db

from security_dependancy import get_authenticated_user

from schemas.crop_expense_schema import PostCropExpenseRequest

crop_expense = APIRouter()

@crop_expense.get("/crop_expense/{crop_expense_id}")
def retrieve_crop_expense(crop_expense_id : int, db : Session = Depends(get_db)):
    service = CropExpenseService(db)
    crop_expense = service.retrieve_crop_expense(crop_expense_id)
    return crop_expense

@crop_expense.get("/crop_expense")
def retrieve_all_crop_expense(financial_year_id : int, db : Session = Depends(get_db)):
    service = CropExpenseService(db)
    all_crop_expense = service.retrieve_all_crop_expense(financial_year_id)
    return all_crop_expense

@crop_expense.post("/crop_expense")
def create_crop_expense(request : PostCropExpenseRequest, db : Session = Depends(get_db), user_details : tuple = Depends(get_authenticated_user)):
    user_id, role = user_details
    service = UserService(db)
    user = service.retrieve_user(user_id)
    if user is None:
        raise HTTPException(status_code = 404, detail = "Customer doesnot exist")
    expense_date = request.expense_date
    category_name = request.category_name
    description = request.description
    total_amount = request.total_amount
    owner_paid = request.owner_paid
    partner_paid = request.partner_paid
    service = CropExpenseService(db)
    user_name = user.name
    crop_expense = service.create_crop_expense(expense_date, category_name, description, total_amount, owner_paid, partner_paid, user_name)
    return crop_expense

"""
@crop_expense.patch("/crop_expense/{crop_expense_id}")
def update_crop_expense(crop_expense_id : int, request : PostCropExpenseRequest, db : Session = Depends(get_db)):
    service = CropExpenseService(db)
    crop_expense = service.update_crop_expense(crop_expense_id)
    return crop_expense

@crop_expense.delete("/crop_expense/{crop_expense_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_crop_expense(crop_expense_id : int, db : Session = Depends(get_db)):
    service = CropExpenseService(db)
    service.remove_crop_expense(crop_expense_id)
"""