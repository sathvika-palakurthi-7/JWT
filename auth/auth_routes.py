from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from schema import UserLogin, Token
from auth.jwt_handler import create_access_token
from jose import jwt, JWTError

router = APIRouter(prefix="/auth", tags=["Authentication"])

oauth2_scheme = HTTPBearer()

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"

# Dummy user (for learning)
fake_user = {
    "username": "admin",
    "password": "admin123"
}

@router.post("/login", response_model=Token)
def login(user: UserLogin):
    if user.username != fake_user["username"] or user.password != fake_user["password"]:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(oauth2_scheme)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")

        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        return username

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")


@router.get("/protected")
def protected_route(current_user: str = Depends(get_current_user)):
    return {"message": f"Hello {current_user}, this is a protected route"}
