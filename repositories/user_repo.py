from models import UserModel


class UserRepository():
    def __init__(self, db):
        self.db = db

    def retrieve_user(self, user_id):
        user = self.db.query(UserModel).filter(UserModel.user_id == user_id).first()
        return user

    def create_user(self, username, password, name, role):
        user = UserModel(username = username, password = password, name = name, role = role)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def update_user(self, user_id):
        pass

    def remove_user(self):
        pass