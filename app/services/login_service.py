from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.login import UserLogin
from app.auth.security import verify_password, create_access_token


def login_user(db: Session, user: UserLogin):
    db_user = db.query(User).filter(User.username == user.username).first()

    if not db_user:
        return None

    if not verify_password(user.password, db_user.hashed_password):
        return None

    token = create_access_token(
        {
            "sub": db_user.username,
            "role": db_user.role
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer",
        "username": db_user.username,
        "role": db_user.role
    }

