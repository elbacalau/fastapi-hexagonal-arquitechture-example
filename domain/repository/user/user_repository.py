from abc import ABC, abstractmethod
from typing import List
from domain.entities.user.user import User


class UserRepository(ABC):
    
    @abstractmethod
    def get_all(self) -> List[User]:
        pass