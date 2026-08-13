from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.auth import UserRegister
from app.services.auth_service import create_user
from app.auth.dependencies import get_current_user
router = APIRouter()


@router.post("/register")
def register(user: UserRegister, db: Session = Depends(get_db)):
    new_user = create_user(db, user)

    return {
        "message": "User created successfully",
        "id": new_user.id,
        "username": new_user.username,
    }
@router.get("/me")
def get_me(current_user=Depends(get_current_user)):
    return current_user

from app.models.user import User


from app.auth.rbac import require_role


@router.get("/users")
def get_users(
    db: Session = Depends(get_db),
    current_user=Depends(
        require_role(
            "Super Admin",
            "Admin"
        )
    )
):

    users = db.query(User).all()

    return [
        {
            "id": user.id,
            "username": user.username,
            "full_name": user.full_name,
            "email": user.email,
            "role": user.role
        }
        for user in users
    ]
