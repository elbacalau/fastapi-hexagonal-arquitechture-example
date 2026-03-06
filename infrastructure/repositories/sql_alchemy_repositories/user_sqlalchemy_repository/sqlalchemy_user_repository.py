from typing import List

from domain.entities.user.user import User
from domain.repository.user.user_repository import UserRepository
from sqlalchemy.orm import Session

from infrastructure.models.user import UserModel

class SqlAlchemyUserRepository(UserRepository):
    
    def __init__(self, db: Session):
        self.db = db
        
    def get_all(self) -> List[User]:
        users = self.db.query(UserModel).all()
        
        return [
            User(
                id=user.id,
                email=user.email,
                created_at=user.created_at,
                updated_at=user.updated_at,
            )
            for user in users
        ]