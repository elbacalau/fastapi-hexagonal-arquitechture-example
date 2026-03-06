import datetime
from domain.value_objects import Email, ID, HashedPassword

class User:
    def __init__(self, 
        id: ID, 
        email: Email, 
        password: HashedPassword, 
        created_at: datetime,
        updated_at: datetime
        ):
        
        self.id = id,
        self.email = email,
        self.password = password
        self.created_at = created_at
        self.updated_at = updated_at