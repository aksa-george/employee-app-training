"""Department Router"""

from fastapi import status, APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
import department.service as department_service
from models.schemas import Create_Department_Response
from department.schemas import Create_Department_Input, Create_Department_Employee_Response
from auth.schemas import TokenPayload
from auth.dependancies import get_current_user

router = APIRouter(prefix="/department", tags=["Department"])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=Create_Department_Response)
async def create_department(
    body: Create_Department_Input,
    db: AsyncSession = Depends(get_db),
    _current_user: TokenPayload = Depends(get_current_user),
):
    name = body.name
    department = await department_service.create_department(db, name)
    return department


@router.get("", response_model=list[Create_Department_Response])
async def get_all_departments(
    db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    department = await department_service.get_all_departments(db)
    return [r for r in department.all()]


@router.get("/search", response_model=list[Create_Department_Response])
async def search_department(
    name: str, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    department = await department_service.search_department(name, db)
    return department


@router.get("/:id", response_model=list[Create_Department_Response])
async def get_department_by_id(
    id: int, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    department = await department_service.get_department_by_id(id, db)
    return department


@router.patch("/name", response_model=Create_Department_Response)
async def update_department(
    id: int, name: str, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    new_name = name
    department = await department_service.update_department(id, new_name, db)
    return department


@router.delete("/:id", response_model=Create_Department_Response)
async def delete_department(
    id: int, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    department = await department_service.delete_department(id, db)
    return department


@router.get("/Employees", response_model=Create_Department_Employee_Response)
async def get_employees_in_department(
    dept_name: str, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    department = await department_service.get_employees_in_department(dept_name, db)
    return department
