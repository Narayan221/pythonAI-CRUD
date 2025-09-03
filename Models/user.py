from pydantic import BaseModel, EmailStr

#Users
class UserBase(BaseModel):
    name: str
    phoneNumber: int
    email: EmailStr
    password: str
    city: str

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    id: int
    name: str
    phoneNumber: int
    email: EmailStr
    city: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str







