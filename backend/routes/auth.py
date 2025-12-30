from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr
from services.auth_service import AuthService

router = APIRouter(tags=["Auth"])

class SignupRequest(BaseModel):
    name: str
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class UserResponseConfig(BaseModel):
    user_id: str
    email: str
    kyc_status: str

class AuthResponse(BaseModel):
    token: str
    user: UserResponseConfig

@router.post("/signup", response_model=AuthResponse)
async def signup(request: SignupRequest):
    # Map 'name' to 'full_name' for internal model
    user_data = {
        "email": request.email,
        "full_name": request.name,
        "password": request.password
    }
    created_user = await AuthService.register_user(user_data)
    
    # Generate token immediately after signup
    token = AuthService.create_access_token(data={"sub": created_user.email})
    
    return {
        "token": token,
        "user": {
            "user_id": str(created_user.id),
            "email": created_user.email,
            "kyc_status": created_user.kyc_status
        }
    }

@router.post("/login", response_model=AuthResponse)
async def login(request: LoginRequest):
    user = await AuthService.authenticate_user(request.email, request.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
        )
    
    token = AuthService.create_access_token(data={"sub": user.email})
    
    return {
        "token": token,
        "user": {
            "user_id": str(user.id),
            "email": user.email,
            "kyc_status": user.kyc_status
        }
    }
