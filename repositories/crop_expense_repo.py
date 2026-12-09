from models import CropExpenseModel
from sqlalchemy import func

class CropExpenseRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_crop_expense(self, crop_expense_id):
        crop_expense = self.db.query(CropExpenseModel).filter(CropExpenseModel.crop_expense_id == crop_expense_id).first()
        return crop_expense

    def retrieve_all_crop_expense(self, financial_year_id):
        all_crop_expense = self.db.query(CropExpenseModel).filter(CropExpenseModel.financial_year_id == financial_year_id).all()
        return all_crop_expense

    def retrieve_total_expense(self, financial_year_id):
        # total_amount sum for particular financial year id
        total_expense = self.db.query(func.sum(CropExpenseModel.total_amount).filter(CropExpenseModel.financial_year_id == financial_year_id)).scalar()
        return total_expense

    def create_crop_expense(self, financial_year_id, category_id, description, total_amount, owner_paid , 
                    partner_paid, owner_percentage, partner_percentage, created_at, created_by):
        crop_expense = CropExpenseModel(financial_year_id = financial_year_id, category_id = category_id, 
                             description = description, total_amount = total_amount, owner_paid = owner_paid,
                             partner_paid = partner_paid, owner_percentage = owner_percentage, 
                             partner_percentage = partner_percentage, created_at = created_at, created_by = created_by)
        self.db.add(crop_expense)

        return crop_expense

    def update_crop_expense(self, crop_expense_id):
        pass

    def remove_crop_expense(self):
        pass
