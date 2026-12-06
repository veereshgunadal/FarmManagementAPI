from repositories.financial_year_repo import FinancialYearRepository

class FinancialYearService():
    def __init__(self, db):
        self.db = db
        self.financial_year_repository = FinancialYearRepository(self.db)

    def retrieve_financial_year(self, financial_year_id):
        return self.financial_year_repository.retrieve_financial_year(financial_year_id)

    def create_financial_year(self, year_name, start_date, end_date):
        return self.financial_year_repository.create_financial_year(year_name, start_date, end_date)

    def update_financial_year(self, financial_year_id):
        return self.financial_year_repository.update_financial_year(financial_year_id)

    def remove_financial_year(self, financial_year_id):
        return self.financial_year_repository.remove_financial_year(financial_year_id)