from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from services.financial_year_service import FinancialYearService
from schemas.financial_year_schema import PostFinancialYearRequest

from services.user_service import UserService

from security_dependancy import get_authenticated_user

from database import get_db

financial_year = APIRouter()

@financial_year.get("/financial_year/{financial_year_id}")
def retrieve_financial_year(financial_year_id : int, db : Session = Depends(get_db)):
    service = FinancialYearService(db)
    financial_year = service.retrieve_financial_year(financial_year_id)
    return financial_year

@financial_year.get("/financial_year")
def retrieve_all_financial_year(db : Session = Depends(get_db)):
    service = FinancialYearService(db)
    financial_year = service.retrieve_all_financial_year()
    return financial_year

@financial_year.get("/financial_year_summary")
def retrieve_financial_year_summary(financial_year_id : int, db : Session = Depends(get_db)):
    service = FinancialYearService(db)
    financial_year_summary = service.retrieve_financial_year_summary(financial_year_id)
    return financial_year_summary

# note : is_closed request field is there for this method
# in schema , i made default as False
# in models , i made default as False
# no need to take of in roter, service, repo level, in request it fill auto and come in db auto
@financial_year.post("/financial_year")
def create_financial_year(request : PostFinancialYearRequest, db : Session = Depends(get_db), user_details : tuple = Depends(get_authenticated_user)):
    service = UserService(db)
    user_id , role = user_details
    user = service.retrieve_user(user_id)
    if user.user_id !=  user_id:
        raise HTTPException(status_code = 401, detail = "Unauthorised")
    if role != "Admin":
        raise HTTPException(status_code = 403, detail = "Access Denied")

    year_name = request.year_name
    start_date = request.start_date
    end_date = request.end_date
    service = FinancialYearService(db)
    financial_year = service.create_financial_year(year_name, start_date, end_date)
    return financial_year



"""
@financial_year.patch("/financial_year/{financial_year_id}")
def update_financial_year_id(financial_year_id : int, request : PostFinancialYearRequest, db : Session = Depends(get_db)):
    service = FinancialYearService(db)
    financial_year = service.update_financial_year(financial_year_id)
    return financial_year

@financial_year.delete("/user/{financial_year_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_financial_year(financial_year_id : int, db : Session = Depends(get_db)):
    service = FinancialYearService(db)
    service.remove_financial_year(financial_year_id)
"""