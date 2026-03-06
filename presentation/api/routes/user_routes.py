from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..schemas.user.user_response_schema import UserResponse
from infrastructure.database.database import get_db
from infrastructure.repositories.sql_alchemy_repositories import SqlAlchemyUserRepository
from application.services.user_service import UserService

router = APIRouter()

@router.get("/", response_model=List[UserResponse])
def list_users(db: Session = Depends(get_db)):
    repo = SqlAlchemyUserRepository(db)
    service = UserService(repo)
    
    users = service.list_users()
    return users