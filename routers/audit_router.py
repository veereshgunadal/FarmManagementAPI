from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from services.audit_service import AuditService
from database import get_db

from schemas.audit_schema import PostAuditRequest

audit = APIRouter()

@audit.get("/audit/{audit_id}")
def retrieve_audit(audit_id : int, db : Session = Depends(get_db)):
    service = AuditService(db)
    audit = service.retrieve_audit(audit_id)
    return audit

@audit.post("/audit")
def create_audit(request : PostAuditRequest, db : Session = Depends(get_db)):
    service = AuditService(db)
    audit = service.create_audit(table_name, record_id, old_value, new_value, modified_by)
    return audit

"""
@audit.patch("/audit/{audit_id}")
def update_audit(audit_id : int, request : PostAuditRequest, db : Session = Depends(get_db)):
    service = AuditService(db)
    audit = service.update_audit(audit_id)
    return audit

@audit.delete("/audit/{audit_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_audit(audit_id : int, db : Session = Depends(get_db)):
    service = AuditService(db)
    service.remove_audit(audit_id)
"""