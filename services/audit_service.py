from repositories.audit_repo import AuditRepository

class AuditService():
    def __init__(self, db):
        self.db = db
        self.audit_repository = AuditRepository(self.db)

    def retrieve_audit(self, audit_id):
        return self.audit_repository.retrieve_audit(audit_id)

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_audit(self,  table_name, record_id, old_value, new_value, modified_by):
        return self.audit_repository.create_audit( table_name, record_id, old_value, new_value, modified_by)

    def update_audit(self, audit_id):
        return self.audit_repository.update_audit(audit_id)

    def remove_audit(self, audit_id):
        return self.audit_repository.remove_audit(audit_id)