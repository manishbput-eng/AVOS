from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.auth import UserRegister
from app.auth.security import hash_password


def create_user(db: Session, user: UserRegister):

    db_user = User(
    full_name=user.full_name,
    email=user.email,
    username=user.username,
    hashed_password=hash_password(user.password),
    role=user.role

    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user
