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

# Ui integration
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Request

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

# static files
app.mount("/static", StaticFiles(directory="static"), name= "static")
templates = Jinja2Templates(directory="templates")

# ui home page
@app.get("/login")
def login_page(request : Request):
    return templates.TemplateResponse("login.html", {"request":request})

@app.get("/home", response_class=HTMLResponse)
def get_home(request : Request):
    return templates.TemplateResponse("dashboard.html",{"request":request})

@app.get("/crop_sales", response_class=HTMLResponse)
def crop_sales_page(request : Request):
    return templates.TemplateResponse("crop_sales.html",{"request":request})

@app.get("/crop_expenses", response_class=HTMLResponse)
def crop_expenses_page(request : Request):
    return templates.TemplateResponse("crop_expenses.html",{"request": request})

@app.get("/land_developments", response_class=HTMLResponse)
def land_developments_page(request : Request):
    return templates.TemplateResponse("land_developments.html",{"request": request})

@app.get("/financial_summary", response_class=HTMLResponse)
def financial_summary_page(request : Request):
    return templates.TemplateResponse("financial_summary.html",{"request": request})

@app.get("/partner_transactions", response_class=HTMLResponse)
def partner_transactions_page(request : Request):
    return templates.TemplateResponse("partner_transactions.html",{"request": request})