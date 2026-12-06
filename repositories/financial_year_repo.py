from model import FinancialYearModel

class FinancialYearRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_financial_year(self, financial_year_id):
        user = self.db.query(FinancialYearModel).filter(FinancialYearModel.financial_year_id == financial_year_id).all()
        return user

    def create_financial_year(self, year_name, start_date, end_date):
        financial_year = FinancialYearModel(year_name = year_name, start_date = start_date, end_date = end_date)
        self.db.add(financial_year)
        self.db.commit()
        self.db.refresh(financial_year)
        return financial_year

    def update_financial_year(self, financial_year_id):
        pass

    def delete_financial_year(self):
        pass