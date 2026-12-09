from repositories.expense_category_repo import ExpenseCategoryRepository

class ExpenseCategoryService():
    def __init__(self, db):
        self.db = db
        self.expense_category_repository = ExpenseCategoryRepository(self.db)

    def retrieve_expense_category(self, category_id):
        return self.expense_category_repository.retrieve_expense_category(category_id)

    def retrieve_all_expense_category(self):
        return self.expense_category_repository.retrieve_all_expense_category()

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_expense_category(self, category_name, expense_type, owner_percentage, partner_percentage):
        return self.expense_category_repository.create_expense_category(category_name, expense_type, owner_percentage, partner_percentage)

    def update_expense_category(self, category_id):
        return self.expense_category_repository.update_expense_category(category_id)

    def remove_expense_category(self, category_id):
        return self.expense_category_repository.remove_expense_category(category_id)