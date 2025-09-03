from typing import Dict, Optional
from Database.database import get_connection
from Repositories.Interfaces.i_user_repository import IUserRepository
from Models.user import UserCreate, UserLogin, UserUpdate
from Auth.auth import get_password_hash


class UserRepository(IUserRepository):
    def __init__(self, db= None):
        self.db = db or get_connection()

################ Add User #######################
    def create_user(self, user: UserCreate) -> int:
        # conn = get_connection()
        cursor = self.db.cursor()
        hashed_pwd = get_password_hash(user.password)
        cursor.execute(
            """
            INSERT INTO Users (name, email, phoneNumber, password, city, isDeleted)
            OUTPUT INSERTED.id 
            VALUES (?, ?, ?, ?, ?, 0)
            """,
            (user.name, user.email, user.phoneNumber, hashed_pwd, user.city)
        )
        inserted_id = cursor.fetchone()[0]
        self.db.commit()
        cursor.close()
        self.db.close()
        return inserted_id

################ Get User #######################
    def get_user(self, user_id: int):
        conn = get_connection()
        cursor = conn.cursor()
        
        if not user_id or user_id == -1:
            cursor.execute("SELECT id, name, email, phoneNumber, city FROM Users WHERE isDeleted = 0")
            rows = cursor.fetchall()
            cursor.close()
            conn.close()
            return [{"id": r[0], "name": r[1], "email": r[2], "phoneNumber": r[3], "city": r[4]} for r in rows]

        cursor.execute("SELECT id, name, email, phoneNumber, city FROM Users WHERE id = ? AND isDeleted = 0", (user_id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return {"id": row[0], "name": row[1], "email": row[2], "phoneNumber": row[3], "city": row[4]} if row else None

################## Update Uesr #########################
    def update_user(self, user: UserUpdate) -> bool:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM Users WHERE id = ? AND isDeleted = 0", (user.id,))
        db_user = cursor.fetchone()
        if not db_user:
            cursor.close()
            conn.close()
            return False

        cursor.execute(
            """
            UPDATE Users 
            SET name = ?, phoneNumber = ?, city = ?, email = ? 
            WHERE id = ?
            """,
            (user.name, user.phoneNumber, user.city, user.email, user.id)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return True

################### Delete User ###########################
    def delete_user(self, user_id: int) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM Users WHERE id = ? AND isDeleted = 0", (user_id,))
        db_user = cursor.fetchone()
        if not db_user:
            cursor.close()
            conn.close()
            return False

        cursor.execute(
            "UPDATE Users SET isDeleted = 1 WHERE id = ?",
            (user_id,)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return True


################### Login #########################

    def get_user_by_email(self, email: str):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, email, phoneNumber, city, password FROM Users WHERE email = ? AND isDeleted = 0", (email))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return {"id": row[0], "name": row[1], "email": row[2], "phoneNumber": row[3], "city": row[4], "password": row[5]} if row else None