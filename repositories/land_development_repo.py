from models import LandDevelopmentModel

class LandDevelopmentRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_land_development(self, development_id):
        land_development = self.db.query(LandDevelopmentModel).filter(LandDevelopmentModel.development_id == development_id).first()
        return land_development

    def retrieve_all_land_development(self, start_date, end_date):
        land_development = self.db.query(LandDevelopmentModel).filter(start_date <= LandDevelopmentModel.expense_date,
                                                                      end_date >= LandDevelopmentModel.expense_date).all()
        return land_development

    def create_land_development(self, category_id, expense_date, description, amount, created_by):
        land_development = LandDevelopmentModel(category_id = category_id, expense_date = expense_date,
                             description = description, amount = amount, created_by = created_by)
        self.db.add(land_development)
        self.db.commit()
        self.db.refresh(land_development)
        return land_development

    def update_land_development(self, development_id):
        pass

    def remove_land_development(self, crop_sale_id):
        pass
