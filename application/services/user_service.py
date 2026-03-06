from domain.repository.user.user_repository import UserRepository

class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository
        
    def list_users(self):
        return self.user_repository.get_all()