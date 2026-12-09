from repositories.crop_sale_repo import CropSaleRepository
from repositories.financial_year_repo import FinancialYearRepository


class CropSaleService():
    def __init__(self, db):
        self.db = db
        self.crop_sale_repository = CropSaleRepository(self.db)
        self.financial_year_repository = FinancialYearRepository(self.db)

    def retrieve_crop_sale(self, crop_sale_id):
        return self.crop_sale_repository.retrieve_crop_sale(crop_sale_id)

    def retrieve_all_crop_sale(self, financial_year_id):
        return self.crop_sale_repository.retrieve_all_crop_sale(financial_year_id)

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_crop_sale(self, crop_name, sale_date, quantity, total_amount, description, user_name):
        financial_year_id = self.financial_year_repository.search_financial_year_by_date(sale_date)
        crop_sale = self.crop_sale_repository.create_crop_sale(financial_year_id, crop_name, sale_date, quantity, total_amount, description, user_name)
        return crop_sale

    def update_crop_sale(self, crop_sale_id):
        return self.crop_sale_repository.update_crop_sale(crop_sale_id)

    def remove_crop_sale(self, crop_sale_id):
        return self.crop_sale_repository.remove_crop_sale(crop_sale_id)