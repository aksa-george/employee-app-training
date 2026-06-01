"""Employee Router"""

from fastapi import status, APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
import employees.service as employee_service
from models.schemas import (
    Create_Employee_Input,
    Create_Employee_Response,
    Get_Employee_id,
    Update_password,
    Get_Employee_Name,
    Get_Employee_Address_Response,
    Update_Employee_input,
    Assign_Employee_Response,
    Create_Departments_of_Employee_Response,
)
from auth.schemas import TokenPayload
from auth.dependancies import get_current_user, require_role
from models.employee import EmployeeRole


router = APIRouter(prefix="/employee", tags=["Employee"])


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=Create_Employee_Response,
    dependencies=[Depends(require_role(EmployeeRole.HR))],
)
async def create_employee(
    body: Create_Employee_Input,
    db: AsyncSession = Depends(get_db),
    _current_user: TokenPayload = Depends(get_current_user),
):
    name = body.name
    email = body.email
    age = body.age
    password = body.password
    addresses = body.address
    department = body.department_id
    employee = await employee_service.create(db, name, email, age, password, addresses, department)
    return employee


@router.get("", response_model=list[Create_Employee_Response])
async def get_all_employees(
    db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    employee = await employee_service.get_all_employees(db)
    return [r for r in employee.all()]


@router.get("/search", status_code=status.HTTP_302_FOUND, response_model=list[Get_Employee_Name])
async def search_employee(
    name: str, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    employee = await employee_service.search_employee(name, db)
    return [r for r in employee.all()]


@router.get("/:id", response_model=list[Get_Employee_id])
async def get_employee_by_id(
    id: int, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    employee = await employee_service.get_employee_by_id(id, db)
    return [r for r in employee.all()]


@router.patch(
    "/:id",
    status_code=status.HTTP_202_ACCEPTED,
    response_model=Get_Employee_id,
    dependencies=[Depends(require_role(EmployeeRole.HR))],
)
async def update_employee(
    id: int,
    body: Update_Employee_input,
    db: AsyncSession = Depends(get_db),
    _current_user: TokenPayload = Depends(get_current_user),
):
    new_name = body.name
    new_email = body.email
    new_age = body.age
    edited_employee = await employee_service.update_employee(id, db, new_name, new_email, new_age)
    return edited_employee


@router.delete(
    "/:id",
    status_code=status.HTTP_200_OK,
    response_model=Get_Employee_id,
    dependencies=[Depends(require_role(EmployeeRole.HR))],
)
async def delete_employee(
    id: int, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    employee = await employee_service.delete_employee(id, db)
    return employee


@router.patch("/password")
async def update_password(
    name: str,
    body: Update_password,
    db: AsyncSession = Depends(get_db),
    _current_user: TokenPayload = Depends(get_current_user),
):
    new_password = body.new_password
    employee = await employee_service.update_password(name, db, new_password)
    return employee


@router.get("/address", response_model=Get_Employee_Address_Response)
async def get_all_address(
    employee_id: int, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    address = await employee_service.get_all_address(employee_id, db)
    return address


@router.post(
    "/department", response_model=Assign_Employee_Response, dependencies=[Depends(require_role(EmployeeRole.HR))]
)
async def assign_department(
    employee_id: int,
    department_id: int,
    db: AsyncSession = Depends(get_db),
    _current_user: TokenPayload = Depends(get_current_user),
):
    department = await employee_service.assign_department(employee_id, department_id, db)
    return department


@router.delete(
    "/department", response_model=Assign_Employee_Response, dependencies=[Depends(require_role(EmployeeRole.HR))]
)
async def remove_department(
    employee_id: int,
    department_id: int,
    db: AsyncSession = Depends(get_db),
    _current_user: TokenPayload = Depends(get_current_user),
):
    department = await employee_service.remove_department(employee_id, department_id, db)
    return department


@router.get("/department", response_model=Create_Departments_of_Employee_Response)
async def get_all_departments(
    employee_id: int, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    dept = await employee_service.get_all_departments(employee_id, db)
    return dept
