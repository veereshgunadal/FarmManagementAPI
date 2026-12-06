from repositories.crop_sale_repo import CropSaleRepository

class CropSaleService():
    def __init__(self, db):
        self.db = db
        self.crop_sale_repository = CropSaleRepository(self.db)

    def retrieve_crop_sale(self, crop_sale_id):
        return self.crop_sale_repository.retrieve_crop_sale(crop_sale_id)

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_crop_sale(self, financial_year_id, category_id, description, total_amount, owner_paid , 
                    partner_paid, owner_percentage, partner_percentage, created_at, created_by,
                    is_deleted):
        return self.crop_sale_repository.create_crop_sale(financial_year_id, category_id, description, total_amount, owner_paid , 
                    partner_paid, owner_percentage, partner_percentage, created_at, created_by,
                    is_deleted)

    def update_crop_sale(self, crop_sale_id):
        return self.crop_sale_repository.update_crop_sale(crop_sale_id)

    def remove_crop_sale(self, crop_sale_id):
        return self.crop_sale_repository.remove_crop_sale(crop_sale_id)