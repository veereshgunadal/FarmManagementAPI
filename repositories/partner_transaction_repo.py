from models import PartnerTransactionModel


# expense adjustments should be generated automatically from crop_expenses. 
#Users should not manually add those adjustments.
# Manual entries in this table are for actual repayments or other agreed settlements.

class PartnerTransactionRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_transaction(self, transaction_id):
        transaction = self.db.query(PartnerTransactionModel).filter(PartnerTransactionModel.user_id == user_id).all()
        return transaction

#transaction_type	String	expense_adjustment
    def create_transaction(self, financial_year_id, transaction_type, amount, description, created_by):
        transaction = PartnerTransactionModel(financial_year_id = financial_year_id, transaction_type = transaction_type, amount = amount, 
                                             description = description, created_by = created_by)
        self.db.add(transaction)
        self.db.commit()
        self.db.refresh(transaction)
        return transaction

    def update_transaction(self):
        pass

    def delete_transaction(self):
        pass
