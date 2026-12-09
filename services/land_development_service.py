from repositories.land_development_repo import LandDevelopmentRepository
from repositories.expense_category_repo import ExpenseCategoryRepository
from repositories.financial_year_repo import FinancialYearRepository

class LandDevelopmentService():
    def __init__(self, db):
        self.db = db
        self.land_development_repository = LandDevelopmentRepository(self.db)
        self.expense_category_repository = ExpenseCategoryRepository(self.db)
        self.financial_year_repository = FinancialYearRepository(self.db)

    def retrieve_land_development(self, development_id):
        return self.land_development_repository.retrieve_land_development(development_id)

    def retrieve_all_land_development(self, financial_year_id):
        financial_year = self.financial_year_repository.retrieve_financial_year(financial_year_id)
        start_date = financial_year.start_date
        end_date = financial_year.end_date
        return self.land_development_repository.retrieve_all_land_development(start_date, end_date)

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_land_development(self, category_name, expense_date, description, amount, user_name):
        #financial_year_id = self.financial_year_repo.search_financial_year_by_date(expense_date)
        expense_category = self.expense_category_repository.search_by_category_name(category_name)
        category_id =expense_category.category_id
        land_development = self.land_development_repository.create_land_development(category_id, expense_date, description, amount, user_name)
        return land_development

    def update_land_development(self, development_id):
        return self.land_development_repository.update_land_development(development_id)

    def remove_land_development(self, development_id):
        return self.land_development_repository.remove_land_development(development_id)