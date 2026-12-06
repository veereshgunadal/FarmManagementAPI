from repositories.partner_transaction_repo import PartnerTransactionRepository

class PartnerTransactionService():
    def __init__(self, db):
        self.db = db
        self.partner_transaction_repository = PartnerTransactionRepository(self.db)

    def retrieve_transaction(self, transaction_id):
        return self.partner_transaction_repository.retrieve_transaction(transaction_id)

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_transaction(self, financial_year_id, transaction_type, amount, description, created_by):
        return self.partner_transaction_repository.create_transaction(financial_year_id, transaction_type, amount, description, created_by)

    def update_transaction(self, transaction_id):
        return self.partner_transaction_repository.update_transaction(transaction_id)

    def remove_transaction(self, transaction_id):
        return self.partner_transaction_repository.remove_transaction(transaction_id)