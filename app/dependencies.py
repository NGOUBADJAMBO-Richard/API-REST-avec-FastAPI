from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.security import get_current_user


DbSession = Session


def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    return current_user
