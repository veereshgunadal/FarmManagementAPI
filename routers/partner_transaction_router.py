from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from services.partner_transaction_service import PartnerTransactionService
from database import get_db
from schemas.partner_transaction_schema import PostPartnerTransactionRequest

partner_transaction = APIRouter()

@partner_transaction.get("/partner_transaction/{transaction_id}")
def retrieve_partner_transaction(transaction_id : int, db : Session = Depends(get_db)):
    service = PartnerTransactionService(db)
    partner_transaction = service.retrieve_partner_transaction(transaction_id)
    return partner_transaction

@partner_transaction.post("/partner_transaction")
def create_partner_transaction(request : PostPartnerTransactionRequest, db : Session = Depends(get_db)):
    transaction_date = request.transaction_date
    transaction_type = request.transaction_type
    amount = request.amount
    description = request.description
    created_by = request.created_by
    service = PartnerTransactionService(db)
    partner_transaction = service.create_partner_transaction(transaction_date, transaction_type, amount, description, created_by)
    return partner_transaction

"""
@partner_transaction.patch("/partner_transaction/{transaction_id}")
def update_crop_sale(transaction_id : int, request : PostPartnerTransactionRequest, db : Session = Depends(get_db)):
    service = PartnerTransactionService(db)
    transaction = service.update_partner_transaction(transaction_id)
    return transaction

@partner_transaction.delete("/partner_transaction/{transaction_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_crop_sale(transaction_id : int, db : Session = Depends(get_db)):
    service = PartnerTransactionService(db)
    service.remove_partner_transaction(transaction_id)
"""