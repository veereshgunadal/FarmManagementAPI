from repositories.land_development_repo import LandDevelopmentRepository

class LandDevelopmentService():
    def __init__(self, db):
        self.db = db
        self.land_development_repository = LandDevelopmentRepository(self.db)

    def retrieve_land_development(self, development_id):
        return self.land_development_repository.retrieve_land_development(development_id)

    #category_name - Fertilizer, Pesticide, Labour wages
    #expense_type - crop, or land_development depends on category name

    def create_land_development(self, development_id, category_id, description, amount, created_by, is_deleted):
        return self.land_development_repository.create_land_development(development_id, category_id, description, amount, created_by, is_deleted)

    def update_land_development(self, development_id):
        return self.land_development_repository.update_land_development(development_id)

    def remove_land_development(self, development_id):
        return self.land_development_repository.remove_land_development(development_id)