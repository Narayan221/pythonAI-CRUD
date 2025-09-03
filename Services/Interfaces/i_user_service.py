from typing import Dict, Optional, Any
from Models.user import UserCreate, UserLogin, UserUpdate

class IUserService:
    def create_user(self, user: UserCreate) -> Dict[str, Any]:
        raise NotImplementedError

    def get_user(self, user_id: int) -> Optional[Dict[str, Any]]:
        raise NotImplementedError

    def update_user(self, user: UserUpdate) -> Dict[str, Any]:
        raise NotImplementedError

    def delete_user(self, user_id: int) -> Dict[str, Any]:
        raise NotImplementedError
    
    ################ Login ######################
    def get_user_by_email(self, email: str) -> Dict[str, Any]:
        raise NotImplementedError
