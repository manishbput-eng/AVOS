from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.login import UserLogin
from app.services.login_service import login_user

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    result = login_user(db, user)

    if not result:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    return result
