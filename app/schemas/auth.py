from pydantic import BaseModel, EmailStr


class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    username: str
    password: str
    role: str = "Engineer"



class UserLogin(BaseModel):
    username: str
    password: str
