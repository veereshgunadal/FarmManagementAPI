from repositories.partner_transaction_repo import PartnerTransactionRepository
from repositories.financial_year_repo import FinancialYearRepository

class PartnerTransactionService():
    def __init__(self, db):
        self.db = db
        self.partner_transaction_repository = PartnerTransactionRepository(self.db)
        self.financial_year_repository = FinancialYearRepository(self.db)

    def retrieve_partner_transaction(self, transaction_id):
        return self.partner_transaction_repository.retrieve_partner_transaction(transaction_id)

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_partner_transaction(self, transaction_date, transaction_type, amount, description, created_by):
        financial_year_id = self.financial_year_repository.search_financial_year_by_date(transaction_date)
        partner_transaction = self.partner_transaction_repository.create_partner_transaction(financial_year_id, transaction_date, transaction_type, amount, description, created_by)
        self.db.commit()
        self.db.refresh(partner_transaction)
        return partner_transaction

    def update_transaction(self, transaction_id):
        return self.partner_transaction_repository.update_transaction(transaction_id)

    def remove_transaction(self, transaction_id):
        return self.partner_transaction_repository.remove_transaction(transaction_id)