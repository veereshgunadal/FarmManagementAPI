from fastapi import APIRouter, Session, HTTPException, status
from services.partner_transaction_service import PartnerTransactionService
from database import get_db

partner_transaction = APIRouter()

@user.get("/partner_transaction/{transaction_id}")
def retrieve_land_development(development_id : int, db : Session = Depends(get_db)):
    service = PartnerTransactionService(db)
    user = service.retrieve_partner_transaction(transaction_id)
    return transaction

@user.post("/partner_transaction")
def create_crop_sale(request : PostUserRequest, db : Session = Depends(get_db)):
    service = PartnerTransactionService(db)
    user = service.create_partner_transaction(financial_year_id, transaction_type, amount, description, created_by)
    return transaction

@user.patch("/partner_transaction/{transaction_id}")
def update_crop_sale(transaction_id : int, request : PostUserRequest, db : Session = Depends(get_db)):
    service = PartnerTransactionService(db)
    user = service.update_partner_transaction(transaction_id)
    return transaction

@user.delete("/partner_transaction/{transaction_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_crop_sale(transaction_id : int, db : Session = Depends(get_db)):
    service = PartnerTransactionService(db)
    service.remove_partner_transaction(transaction_id)