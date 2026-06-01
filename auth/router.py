from fastapi import APIRouter, Depends
from sqlalchemy.orm import session
from sqlalchemy.ext.asyncio import AsyncSession
from auth.schemas import  LoginRequest, TokenResponse,Refresh_Token_Request
from database import get_db
from auth import service as auth_service
from fastapi.security import OAuth2PasswordRequestForm
import logging
router= APIRouter(prefix="/auth", tags=["Auth"])

logger= logging.getLogger(__name__)

@router.post("/login", response_model= TokenResponse)
async def login(form: OAuth2PasswordRequestForm =Depends(),db:AsyncSession=Depends(get_db)):
    token= await auth_service.login(db,form.username,form.password)
    logger.info(f"User{(form.username)} logged in successfully")
    return TokenResponse(**token)


@router.post("/refresh")
async def refresh_token(body:Refresh_Token_Request):
    refresh_token= body.refresh_token
    payload = await auth_service.refresh_token(refresh_token)
    return payload

