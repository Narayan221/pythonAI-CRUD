from typing import Dict, Optional
from Models.user import UserCreate, UserLogin, UserUpdate


class IUserRepository:
    def create_user(self, user: UserCreate) -> int:
        raise NotImplementedError

    def get_user(self, user_id: int) -> Optional[Dict]:
        raise NotImplementedError

    def update_user(self, user: UserUpdate) -> bool:
        raise NotImplementedError

    def delete_user(self, user_id: int) -> bool:
        raise NotImplementedError
    
    ############### Login ###################

    def get_user_by_email(self, email: str) -> int:
        raise NotImplementedError
