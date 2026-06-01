"""Department Repo"""
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import selectinload
from models.department import Department
from sqlalchemy import select
from datetime import datetime 
from exceptions import ConflictException,NotFoundException

async def create_department (db: AsyncSession, name:str)-> Department:
    db_department = Department(name=name)
    db.add(db_department)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise ConflictException ( f"Department '{name}' already exists")
    await db.refresh(db_department)
    return db_department


async def get_all_departments(db:AsyncSession):
    stmt = select(Department).where(Department.deleted_at.is_(None))
    result = await db.scalars(stmt)
    return result


async def search_department(name:str, db:AsyncSession):
    stmt= select (Department).where(Department.deleted_at.is_(None), Department.name.ilike(f"%{name}%"))
    result = await db.scalars(stmt)
    return result


async def get_department_by_id(id:int, db:AsyncSession):
    stmt= select (Department).where(Department.deleted_at.is_(None), Department.id==id)
    result = await db.scalars(stmt)
    return result



async def update_department(id:int,new_name:str,db:AsyncSession):
    stmt = select(Department).where(Department.id==id,Department.deleted_at.is_(None))
    result = await db.scalars(stmt)
    department = result.first()
    department.name = new_name
    db.add(department)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise ConflictException("department already exixts")
    await db.refresh(department)
    return department


async def delete_department(id:int, db: AsyncSession):
    stmt= select(Department).where(Department.id==id, Department.deleted_at.is_(None))
    result = await db.scalars(stmt)
    department = result.first()
    department.deleted_at = datetime.now()
    db.add(department)
    await db.commit()
    await db.refresh(department)
    return department


async def get_employees_in_department(dept_name:str,db:AsyncSession):
    stmt = select(Department).options(selectinload(Department.employees)).where(Department.name.ilike(f"%{dept_name}%"))
    result= await db.execute(stmt)
    department=result.scalar_one_or_none()
    if department is None:
        raise NotFoundException(f"Department {dept_name} not in database")
    return department

