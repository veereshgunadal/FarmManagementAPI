from repositories.user_repo import UserRepository


class UserService():
    def __init__(self, db):
        self.db = db
        self.user_repository = UserRepository(self.db)

    def retrieve_user(self, user_id):
        return self.user_repository.retrieve_user(user_id)

    def create_user(self, username, password, name, role):
        return self.user_repository.create_user(username, password, name, role)

    def update_user(self, user_id):
        return self.user_repository.update_user(user_id)

    def remove_user(self, user_id):
        return self.user_repository.remove_user(user_id)