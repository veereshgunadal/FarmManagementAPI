from fastapi import APIRouter, Session, HTTPException, status
from services.financial_year_service import FinancialYearService

from database import get_db

financial_year = APIRouter()

@user.get("/financial_year/{user_id}")
def retrieve_financial_year(user_id : int, db : Session = Depends(get_db)):
    service = FinancialYearService(db)
    user = service.retrieve_financial_year(financial_year_id)
    return user

@user.post("/financial_year")
def create_financial_year(request : PostUserRequest, db : Session = Depends(get_db)):
    service = FinancialYearService(db)
    user = service.create_financial_year(year_name, start_date, end_date)
    return financial_year

@user.patch("/financial_year/{financial_year_id}")
def update_financial_year_id(financial_year_id : int, request : PostUserRequest, db : Session = Depends(get_db)):
    service = FinancialYearService(db)
    user = service.update_financial_year(financial_year_id)
    return financial_year

@user.delete("/user/{financial_year_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_financial_year(financial_year_id : int, db : Session = Depends(get_db)):
    service = FinancialYearService(db)
    service.remove_financial_year(financial_year_id)