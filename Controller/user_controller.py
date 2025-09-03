from datetime import timedelta
from http.client import HTTPException
from fastapi import APIRouter, Depends
from fastapi.security import APIKeyHeader, OAuth2PasswordBearer
from Auth.auth import verify_password, create_access_token
from Services.Service.user_service import UserService
from Models.user import UserCreate, UserLogin, UserUpdate

router = APIRouter()
token_header = APIKeyHeader(name="Authorization", auto_error=False)
user_service = UserService()

@router.post("/add_users")
def create_user(user: UserCreate):
    return user_service.create_user(user)

@router.get("/get_users/{user_id}")
def get_user(user_id: int, token: str = Depends(token_header)):
    return user_service.get_user(user_id)

@router.put("/update_users")
def update_user(user: UserUpdate, token: str = Depends(token_header)):
    return user_service.update_user(user)

@router.delete("/delete_users")
def delete_user(user_id: int, token: str = Depends(token_header)):
    return user_service.delete_user(user_id)

############### Login ######################
@router.post("/login")
def login(user: UserLogin):
    user_info = user_service.get_user_by_email(user.email)
    if not user_info:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    if not verify_password(user.password, user_info['password']):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(data={"sub": user_info['email']}, expires_delta=access_token_expires)
    return {"access_token": access_token, "token_type": "bearer"}
