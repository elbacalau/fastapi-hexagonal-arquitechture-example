from uuid import UUID
from datetime import datetime
from pydantic import BaseModel


class UserResponse(BaseModel):
    id: UUID
    email: str
    created_at: datetime