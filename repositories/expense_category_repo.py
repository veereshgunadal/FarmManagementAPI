from models import ExpenseCategoryModel

class ExpenseCategoryRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_expense_category(self, category_id):
        expense_category = self.db.query(ExpenseCategoryModel).filter(ExpenseCategoryModel.category_id == category_id).first()
        return expense_category

    def retrieve_all_expense_category(self):
        expense_category = self.db.query(ExpenseCategoryModel).filter().all()
        return expense_category
    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_expense_category(self, category_name, expense_type, owner_percentage, partner_percentage):
        expense_category = ExpenseCategoryModel(category_name = category_name, expense_type = expense_type, owner_percentage = owner_percentage, partner_percentage = partner_percentage)
        self.db.add(expense_category)
        self.db.commit()
        self.db.refresh(expense_category)
        return expense_category

    def search_by_category_name(self, category_name):
        expense_category = self.db.query(ExpenseCategoryModel).filter(ExpenseCategoryModel.category_name == category_name).first()
        # need to write if not found error handling
        return expense_category

    def update_expense_category(self, category_id):
        expense_category = expense_category = self.db.query(ExpenseCategoryModel).filter(ExpenseCategoryModel.category_id == category_id).first()
        if expense_category is None:
            return None
        return expense_category

    def remove_expense_category(self, category_id):
        pass