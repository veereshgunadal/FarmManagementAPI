from models import AuditModel

# For soft deletion, action can be DELETE, and 
# the record remains in the original table with is_deleted = True.

class AuditRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_audit(self, audit_id):
        audit = self.db.query(AuditModel).filter(AuditModel.crop_expense_id == crop_expense_id).first()
        return land_development

    def create_audit(self, table_name, record_id, old_value, new_value, modified_by):
        audit = AuditModel(table_name = table_name, record_id = record_id, 
                             old_value = old_value, new_value = new_value, modified_by = modified_by)
        self.db.add(audit)
        self.db.commit()
        self.db.refresh(audit)
        return audit

    def update_audit(self, audit_id):
        pass

    def remove_audit(self, audit_id):
        pass
