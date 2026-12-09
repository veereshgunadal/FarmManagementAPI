from repositories.crop_expense_repo import CropExpenseRepository
from repositories.financial_year_repo import FinancialYearRepository
from repositories.expense_category_repo import ExpenseCategoryRepository
from repositories.crop_expense_repo import CropExpenseRepository
from repositories.partner_transaction_repo import PartnerTransactionRepository

class CropExpenseService():
    def __init__(self, db):
        self.db = db
        self.crop_expense_repository = CropExpenseRepository(self.db)
        self.financial_year_repository = FinancialYearRepository(self.db)
        self.category_expense_repository = ExpenseCategoryRepository(self.db)
        self.crop_expense_repository = CropExpenseRepository(self.db)
        self.partner_transaction_repository = PartnerTransactionRepository(self.db)

    def retrieve_crop_expense(self, crop_expense_id):
        return self.crop_expense_repository.retrieve_crop_expense(crop_expense_id)

    def retrieve_all_crop_expense(self, financial_year_id):
        return self.crop_expense_repository.retrieve_all_crop_expense(financial_year_id)

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_crop_expense(self, expense_date, category_name, description, total_amount, owner_paid,
                    partner_paid, user_name):
        financial_year_id = self.financial_year_repository.search_financial_year_by_date(expense_date)
        category_expense = self.category_expense_repository.search_by_category_name(category_name)
        category_id = category_expense.category_id
        owner_percentage = category_expense.owner_percentage
        partner_percentage = category_expense.partner_percentage
         
        #main logic

        # 1 creating the any crop expense
        crop_expense = self.crop_expense_repository.create_crop_expense(financial_year_id, category_id, description, total_amount, owner_paid, partner_paid, owner_percentage, partner_percentage, expense_date, user_name)
        
        # calculating partner and owner how much need to pay and how much still they need to pay
        partner_resp_amount = total_amount * (partner_percentage/100)
        owner_resp_amount = total_amount * (owner_percentage/100)
        
        # first actual balance pending in positive
        #partner_balance = partner_resp_amount - partner_paid
        #owner_balance = owner_resp_amount - owner_paid

        # i want to make negative if owner or parnter paid less than there resposible amount, it help in calculating sum
        partner_balance = partner_paid - partner_resp_amount
        owner_balance = owner_paid - owner_resp_amount

        # 1 creating the partner account how much still need to pay
        partner_transaction = self.partner_transaction_repository.create_partner_transaction(financial_year_id, expense_date, category_name, partner_balance, description, user_name)
        
        self.db.commit()
        self.db.refresh(crop_expense)
        self.db.refresh(partner_transaction)
        return crop_expense

    def update_crop_expense(self, crop_expense_id):
        return self.crop_expense_repository.update_crop_expense(crop_expense_id)

    def remove_crop_expense(self, crop_expense_id):
        return self.crop_expense_repository.remove_crop_expense(crop_expense_id)