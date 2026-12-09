from models import PartnerTransactionModel
from sqlalchemy import func


# expense adjustments should be generated automatically from crop_expenses. 
#Users should not manually add those adjustments.
# Manual entries in this table are for actual repayments or other agreed settlements.

class PartnerTransactionRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_partner_transaction(self, transaction_id):
        partner_transaction = self.db.query(PartnerTransactionModel).filter(PartnerTransactionModel.transaction_id == transaction_id).first()
        return partner_transaction

    def get_partner_balance(self, financial_year_id):
        total_partner_balance = self.db.query(func.sum(PartnerTransactionModel.amount).filter(PartnerTransactionModel.financial_year_id == financial_year_id)).scalar()
        return total_partner_balance
 
#transaction_type	String	expense_adjustment
    def create_partner_transaction(self, financial_year_id, transaction_date, transaction_type, amount, description, created_by):
        partner_transaction = PartnerTransactionModel(financial_year_id = financial_year_id, transaction_date = transaction_date, transaction_type = transaction_type, amount = amount, 
                                             description = description, created_by = created_by)
        self.db.add(partner_transaction)
        return partner_transaction

    def update_transaction(self):
        pass

    def remove_transaction(self):
        pass
