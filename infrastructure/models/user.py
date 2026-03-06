from sqlalchemy import String

from infrastructure.database.base import BaseModel
from sqlalchemy.orm import Mapped, mapped_column

class UserModel(BaseModel):
    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(255), unique=True)
    password: Mapped[str] = mapped_column(String(255))