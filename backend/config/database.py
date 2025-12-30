from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from pydantic_settings import BaseSettings
from typing import List
from dotenv import load_dotenv
import os
load_dotenv()
# Import models to register
from models.user import User
from models.transaction import Transaction

class Settings(BaseSettings):
    MONGO_URL: str = os.getenv("MONGO_URL", "mongodb://localhost:27017")
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "fxnova")
    SECRET_KEY: str = "secret"
    ALGORITHM: str = "HS256"
    JWT_SECRET: str = os.getenv("JWT_SECRET")

    class Config:
        env_file = ".env"

settings = Settings()

async def init_db():
    client = AsyncIOMotorClient(settings.MONGO_URL)
    # Initialize beanie with the Product document class and a database
    await init_beanie(database=client[settings.DATABASE_NAME], document_models=[
        User,
        Transaction
    ])
