from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse
from jose import jwt, JWTError
from config.database import settings

# In FastAPI, we usually use Dependencies for route protection. 
# However, this middleware can be used for global checks or logging.
# For strictly protecting routes, we will use a `get_current_user` dependency in routes.

async def auth_middleware(request: Request, call_next):
    # This is a global middleware example. 
    # For specific route protection, we rely on the dependency injection in route files.
    response = await call_next(request)
    return response

# Dependency for routes
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    return email
