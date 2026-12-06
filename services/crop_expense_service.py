from repositories.crop_expense_repo import CropExpenseRepository

class CropExpenseService():
    def __init__(self, db):
        self.db = db
        self.crop_expense_repository = CropExpenseRepository(self.db)

    def retrieve_crop_expense(self, crop_expense_id):
        return self.crop_expense_repository.retrieve_crop_expense(crop_expense_id)

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_crop_expense(self, financial_year_id, category_id, description, total_amount, owner_paid , 
                    partner_paid, owner_percentage, partner_percentage, created_at, created_by,
                    is_deleted):
        return self.crop_expense_repository.create_crop_expense(financial_year_id, category_id, description, total_amount, owner_paid , 
                    partner_paid, owner_percentage, partner_percentage, created_at, created_by,
                    is_deleted)

    def update_crop_expense(self, crop_expense_id):
        return self.crop_expense_repository.update_crop_expense(crop_expense_id)

    def remove_crop_expense(self, crop_expense_id):
        return self.crop_expense_repository.remove_crop_expense(crop_expense_id)