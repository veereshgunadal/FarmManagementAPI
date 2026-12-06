from models import CropSaleModel

class CropSaleRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_crop_sale(self, crop_sale_id):
        crop_sale = self.db.query(CropSaleModel).filter(CropSaleModel.crop_expense_id == crop_expense_id).all()
        return crop_sale

    def create_crop_sale(self, financial_year_id, crop_name, quantity, total_amount, description,
                             created_by, is_deleted):
        crop_sale = CropSaleModel(financial_year_id = financial_year_id, crop_name = crop_name, 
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