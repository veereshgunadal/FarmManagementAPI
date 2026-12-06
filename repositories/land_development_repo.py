from models import LandDevelopmentModel

class LandDevelopmentRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_land_development(self, development_id):
        land_development = self.db.query(LandDevelopmentModel).filter(LandDevelopmentModel.crop_expense_id == crop_expense_id).all()
        return land_development

    def create_land_development(self, development_id, category_id, description, amount, created_by, is_deleted):
        land_development = LandDevelopmentModel(development_id = development_id, category_id = category_id, 
                             description = description, amount = amount, created_by = created_by)
        self.db.add(land_development)
        self.db.commit()
        self.db.refresh(land_development)
        return land_development

    def update_land_development(self, development_id):
        pass

    def remove_land_development(self, crop_sale_id):
        pass
