from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from models.employee import Employee
import employees.repository as employee_repo
from exceptions import NotFoundException,BadRequestException, UnauthorisedException
from auth.utilis import hash_password, verify_password
from sqlalchemy import select
from auth.utilis import create_access_token, create_refresh_token, decode_access_token
import logging
logger = logging.getLogger(__name__)

async def login(db: AsyncSession, email:str, password:str)-> str:
    employee = await employee_repo.get_by_email(db,email)
    print(employee)
    if employee is None:
        logger.info(f"Invalid email or password")
        raise UnauthorisedException("Invalid email or password")
    
    if not verify_password(password,employee.password_hash):
        logger.info(f"Invalid email or password")
        raise UnauthorisedException("Inavlid email or password")
    
    payload={"id":employee.id,"email":employee.email,"role": employee.role.value}
    
    return {"access_token":create_access_token(payload),"refresh_token":create_refresh_token(payload)}


async def refresh_token(refresh_token:str)-> dict:
    payload = decode_access_token(refresh_token)
    if payload is None:
        raise UnauthorisedException("Invalid email or password")
    
    if payload.get("type") != "refresh":
        raise UnauthorisedException("Token is not refresh token")
    
    return {"access_token":create_access_token({"id":payload["id"],"email":payload["email"]})}
    
