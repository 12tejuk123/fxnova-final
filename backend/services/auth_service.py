from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt, JWTError
from models.user import User
from config.database import settings
from fastapi import HTTPException, status

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class AuthService:
    @staticmethod
    def verify_password(plain_password, hashed_password):
        return pwd_context.verify(plain_password, hashed_password)

    @staticmethod
    def get_password_hash(password):
        return pwd_context.hash(password)

    @staticmethod
    def create_access_token(data: dict):
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(minutes=60) # 1 hour token
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
        return encoded_jwt

    @staticmethod
    async def register_user(user_data: dict):
        # Check if user exists
        existing_user = await User.find_one(User.email == user_data['email'])
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")
        
        # Hash password and save
        hashed_pw = AuthService.get_password_hash(user_data['password'])
        new_user = User(
            email=user_data['email'],
            full_name=user_data['full_name'],
            hashed_password=hashed_pw
        )
        await new_user.create()
        return new_user

    @staticmethod
    async def authenticate_user(email, password):
        user = await User.find_one(User.email == email)
        if not user:
            return None
        if not AuthService.verify_password(password, user.hashed_password):
            return None
        return user
