from fastapi import APIRouter
from schemas import AuthResponse

router = APIRouter(prefix="/api/v1/auth")

@router.post("/login", response_model=AuthResponse)
def login():
    return AuthResponse(
        access_token="fake-token",
        token_type="Bearer",
        expires_in=3600
    )
