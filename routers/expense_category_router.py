from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from services.expense_category_service import ExpenseCategoryService
from database import get_db
from services.user_service import UserService
from schemas.expense_category_schema import PostExpenseCategoryRequest

from security_dependancy import get_authenticated_user

expense_category = APIRouter()

@expense_category.get("/expense_category/{category_id}")
def retrieve_expense_category(category_id : int, db : Session = Depends(get_db)):
    service = ExpenseCategoryService(db)
    expense_category = service.retrieve_expense_category(category_id)
    return expense_category

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

# for ui added this , to show dropdown list to select categoty id by catrgory name
@expense_category.get("/expense_category")
def retrieve_all_expense_category(db : Session = Depends(get_db)):
    service = ExpenseCategoryService(db)
    expense_category = service.retrieve_all_expense_category()
    return expense_category

@expense_category.post("/expense_category")
def create_expense_category(request : PostExpenseCategoryRequest, db : Session = Depends(get_db), user_details : tuple = Depends(get_authenticated_user)):
    service = UserService(db)
    user_id, role = user_details
    user = service.retrieve_user(user_id)
    if user.user_id != user_id:
        raise HTTPException(status_code = 401, detail="Unauthorised")
    if user.role != "Admin":
        raise HTTPException(status_code = 403, detail="Access denied") 
    category_name = request.category_name
    expense_type = request.expense_type
    owner_percentage = request.owner_percentage
    partner_percentage = request.partner_percentage   
    service = ExpenseCategoryService(db)
    expense_category = service.create_expense_category(category_name, expense_type, owner_percentage, partner_percentage)
    return expense_category

"""
@expense_category.patch("/expense_category/{category_id}")
def update_expense_category(category_id : int, request : PostExpenseCategoryRequest, db : Session = Depends(get_db)):
    service = ExpenseCategoryService(db)
    expense_category = service.update_expense_category(category_id)
    return expense_category

@expense_category.delete("/expense_category/{category_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_expense_category(category_id : int, db : Session = Depends(get_db)):
    service = ExpenseCategoryService(db)
    service.remove_expense_category(category_id)
"""