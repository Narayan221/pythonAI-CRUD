from typing import Dict, Any
from fastapi import HTTPException
from Services.Interfaces.i_user_service import IUserService
from Repositories.Repostory.user_repository import UserRepository
from Models.user import UserCreate, UserUpdate
from Database.database import get_connection


class UserService(IUserService):
    def __init__(self):
        self.user_repo = UserRepository(get_connection())

    def create_user(self, user: UserCreate) -> Dict[str, Any]:
        inserted_id = self.user_repo.create_user(user)
        return {"keyId": inserted_id, "message": "User inserted successfully"}

    def get_user(self, user_id: int) -> Dict[str, Any]:
        user = self.user_repo.get_user(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    def update_user(self, user: UserUpdate) -> Dict[str, Any]:
        success = self.user_repo.update_user(user)
        if not success:
            raise HTTPException(status_code=404, detail="User does not exist with given Id")
        return {"keyId": user.id, "message": "User updated successfully"}

    def delete_user(self, user_id: int) -> Dict[str, Any]:
        success = self.user_repo.delete_user(user_id)
        if not success:
            raise HTTPException(status_code=404, detail="User does not exist with given Id")
        return {"keyId": user_id, "message": "User deleted successfully"}
    
    ################ Login ######################

    def get_user_by_email(self, email: str) -> Dict[str, Any]:
        userInfo = self.user_repo.get_user_by_email(email)
        return userInfo
