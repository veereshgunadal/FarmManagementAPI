from fastapi import FastAPI
from routers.user_router import user
from routers.financial_year_router import financial_year
from routers.expense_category_router import expense_category
from routers.crop_expense_router import crop_expense
from routers.crop_sale_router import crop_sale
from routers.land_development_router import land_development
from routers.partner_transaction_router import partner_transaction
from routers.audit_router import audit

from database import Base, engine

from config import settings

app = FastAPI()

app.include_router(user)
app.include_router(financial_year)
app.include_router(expense_category)
app.include_router(crop_expense)
app.include_router(crop_sale)
app.include_router(land_development)
app.include_router(partner_transaction)
app.include_router(audit)

Base.metadata.create_all(bind=engine)
@app.get("/")
def get():
    return {"message" : " Feeling doing impossible things",
            "possible" : "within 3 days i wrote api here",
            "app_name" : settings.app_name }