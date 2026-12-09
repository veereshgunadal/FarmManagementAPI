from models import CropSaleModel
from sqlalchemy import func

class CropSaleRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_crop_sale(self, crop_sale_id):
        crop_sale = self.db.query(CropSaleModel).filter(CropSaleModel.crop_sale_id == crop_sale_id).first()
        return crop_sale

    def retrieve_all_crop_sale(self, financial_year_id):
        all_crop_sale = self.db.query(CropSaleModel).filter(CropSaleModel.financial_year_id == financial_year_id).all()
        return all_crop_sale

    def retrieve_total_sale(self, financial_year_id):
        # total amount of sale for financial year
        total_sale = self.db.query(func.sum(CropSaleModel.total_amount).filter(CropSaleModel.financial_year_id == financial_year_id)).scalar()
        return total_sale

    def create_crop_sale(self, financial_year_id, crop_name, sale_date, quantity, total_amount, description, created_by):
        crop_sale = CropSaleModel(financial_year_id = financial_year_id, crop_name = crop_name, sale_date = sale_date,
                             quantity = quantity, total_amount = total_amount, description = description,
                             created_by = created_by)
        self.db.add(crop_sale)
        self.db.commit()
        self.db.refresh(crop_sale)
        return crop_sale

    def update_crop_sale(self, crop_sale_id):
        pass

    def remove_crop_sale(self, crop_sale_id):
        pass