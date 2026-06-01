"""Employee Service"""
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from models.employee import Employee
import employees.repository as employee_repo
from exceptions import NotFoundException,BadRequestException, ConflictException
from auth.utilis import hash_password


async def create (db: AsyncSession, name:str, email:str,age:int, password:str,addresses:list,department:list)-> Employee:
    hashed = hash_password(password)
    if not isinstance(name, str) or not name.strip():
        raise BadRequestException(f"name must be a non-empty string")
    if not isinstance(email, str) or not email.strip():
        raise BadRequestException(f"email must be a non-empty string")
    employee = await employee_repo.create(db,name.strip(),email.strip(),age, hashed,addresses,department)
    return employee



async def get_all_employees(db: AsyncSession):
    employee = await employee_repo.get_all_employees(db)
    return employee



async def search_employee(name:str,  db: AsyncSession):
    employee = await employee_repo.search_employee(name,db)
    if employee is None:
        raise NotFoundException("Employee not found")
    return employee



async def get_employee_by_id(id:int, db: AsyncSession):
    employee = await employee_repo.get_employee_by_id(id,db)
    if employee is None:
        raise NotFoundException ("Employee not found")
    return employee



async def update_employee(id:int,db:AsyncSession,new_name:str,new_email:str, new_age:int):
    # employee = await employee_repo.get_employee(id,db)
    edited_employee = await employee_repo.update_employee(id,db,new_name.strip(),new_email.strip(),new_age)
    return edited_employee



async def delete_employee(id:int, db:AsyncSession):
        employee = await employee_repo.delete_employee(id,db)
        return employee



async def update_password(name:str,db:AsyncSession, new_password):
    hashed= hash_password(new_password)
    employee = await employee_repo.update_password(name,db,hashed)
    return employee



async def get_all_address(employee_id:int,db:AsyncSession):
    address = await employee_repo.get_all_address(employee_id,db)
    return address



async def assign_department(employee_id:int,department_id:int,db:AsyncSession):
    department = await employee_repo.assign_department(employee_id,department_id,db)
    return department



async def remove_department(employee_id:int,department_id:int,db:AsyncSession):
    department = await employee_repo.remove_departmment(employee_id,department_id,db)
    return department



async def get_all_departments(employee_id:int,db:AsyncSession):
    dept = await employee_repo.get_all_departments(employee_id,db)
    return dept