from models import CropExpenseModel

class CropExpenseRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_crop_expense(self, crop_expense_id):
        crop_expense = self.db.query(CropExpenseModel).filter(CropExpenseModel.crop_expense_id == crop_expense_id).all()
        return crop_expense

    def create_crop_expense(self, financial_year_id, category_id, description, total_amount, owner_paid , 
                    partner_paid, owner_percentage, partner_percentage, created_at, created_by,
                    is_deleted):
        crop_expense = CropExpenseModel(financial_year_id = financial_year_id, category_id = category_id, 
                             description = description, total_amount = total_amount, owner_paid = owner_paid,
                             partner_paid = partner_paid, owner_percentage = owner_percentage, 
                             partner_percentage = partner_percentage, created_at = created_at, created_by = created_by,
                             )
        self.db.add(crop_expense)
        self.db.commit()
        self.db.refresh(crop_expense)
        return crop_expense

    def update_crop_expense(self, crop_expense_id):
        pass

    def remove_crop_expense(self):
        pass
