"""Department Service"""
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from models.department import Department
import department.repo as department_repo
from exceptions import BadRequestException, ConflictException, NotFoundException


async def create_department (db: AsyncSession, name:str)-> Department:
    if not isinstance(name, str) or not name.strip():
        raise BadRequestException("name must be a non-empty string")
    department = await department_repo.create_department(db,name.strip())
    return department


async def get_all_departments (db:AsyncSession):
    department = await department_repo.get_all_departments(db)
    return department


async def search_department(name:str,db:AsyncSession):
    department = await department_repo.search_department(name,db)
    return department


async def get_department_by_id(id:int,db:AsyncSession):
    department = await department_repo.get_department_by_id(id,db)
    return department


async def update_department(id:int,name:str,db:AsyncSession):
    department = await get_department_by_id(id,db)
    if department is None:
        raise NotFoundException("Department id invalid ")
    update = await department_repo.update_department(id,name,db)
    return update


async def delete_department(id:int,db:AsyncSession):
    department= await department_repo.delete_department(id,db)
    return department



async def get_employees_in_department(dept_name:str,db:AsyncSession):
    department = await department_repo.get_employees_in_department(dept_name,db)
    return department