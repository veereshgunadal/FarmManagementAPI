from fastapi import APIRouter, Session, HTTPException, status
from services.expense_category_service import ExpenseCategoryService
from database import get_db

expense_category = APIRouter()

@user.get("/expense_category/{category_id}")
def retrieve_expense_category(category_id : int, db : Session = Depends(get_db)):
    service = ExpenseCategoryService(db)
    user = service.retrieve_expense_category(category_id)
    return expense_category

@user.post("/expense_category")
def create_expense_category(request : PostUserRequest, db : Session = Depends(get_db)):
    service = ExpenseCategoryService(db)
    user = service.create_expense_category(category_name, expense_type, owner_percentage, partner_percentage)
    return expense_category

@user.patch("/expense_category/{category_id}")
def update_expense_category(category_id : int, request : PostUserRequest, db : Session = Depends(get_db)):
    service = ExpenseCategoryService(db)
    user = service.update_expense_category(category_id)
    return expense_category

@user.delete("/expense_category/{category_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_expense_category(category_id : int, db : Session = Depends(get_db)):
    service = ExpenseCategoryService(db)
    service.remove_expense_category(category_id)