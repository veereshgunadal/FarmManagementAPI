from models import FinancialYearModel

class FinancialYearRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_financial_year(self, financial_year_id):
        financial_year = self.db.query(FinancialYearModel).filter(FinancialYearModel.financial_year_id == financial_year_id).first()
        return financial_year

    def retrieve_all_financial_year(self):
        financial_year = self.db.query(FinancialYearModel).filter().all()
        return financial_year

    def create_financial_year(self, year_name, start_date, end_date):
        financial_year = FinancialYearModel(year_name = year_name, start_date = start_date, end_date = end_date)
        self.db.add(financial_year)
        self.db.commit()
        self.db.refresh(financial_year)
        return financial_year

    def search_financial_year_by_date(self, date):
        financial_year = self.db.query(FinancialYearModel).filter(FinancialYearModel.start_date <= date, FinancialYearModel.end_date >= date).first()
        return financial_year.financial_year_id

    def update_financial_year(self, financial_year_id):
        pass

    def remove_financial_year(self):
        pass