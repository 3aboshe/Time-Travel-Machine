from models.user import User
from crypto.rsa import create_key

class DB:
    def __init__(self):
        self.db = {'users': []}
        admin_username = 'HTBAdministrator1337'
        key = create_key(admin_username)
        admin_user = User(admin_username, key)
        self.insert(admin_user)
    
    def insert(self, entity):
        self.db['users'].append(entity)
        return entity
    
    def fetch_user_by_username(self, username):
        for user in self.db['users']:
            if user.username == username:
                return user

    def fetch_user_key(self, username):
        return self.fetch_user_by_username(username).key
