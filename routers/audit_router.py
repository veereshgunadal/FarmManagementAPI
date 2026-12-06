from fastapi import APIRouter, Session, HTTPException, status
from services.audit_service import AuditService
from database import get_db

audit = APIRouter()

@user.get("/audit/{audit_id}")
def retrieve_audit(audit_id : int, db : Session = Depends(get_db)):
    service = AuditService(db)
    user = service.retrieve_audit(audit_id)
    return transaction

@user.post("/audit")
def create_audit(request : PostUserRequest, db : Session = Depends(get_db)):
    service = AuditService(db)
    user = service.create_audit(table_name, record_id, old_value, new_value, modified_by)
    return transaction

@user.patch("/audit/{audit_id}")
def update_audit(audit_id : int, request : PostUserRequest, db : Session = Depends(get_db)):
    service = AuditService(db)
    user = service.update_audit(audit_id)
    return transaction

@user.delete("/audit/{audit_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_audit(audit_id : int, db : Session = Depends(get_db)):
    service = AuditService(db)
    service.remove_audit(audit_id)