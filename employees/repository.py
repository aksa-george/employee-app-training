"""Employee Repo"""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import selectinload
from models.employee import Employee
from models.address import Address
from models.department import Department
from sqlalchemy import select
from datetime import datetime
from exceptions import ConflictException, NotFoundException
import logging

logger = logging.getLogger(__name__)


async def create(
    db: AsyncSession, name: str, email: str, age: int, password: str, addresses: list, department: list
) -> Employee:
    db_employee = Employee(name=name, email=email, age=age, password_hash=password)
    db_employee.addresses.append(
        Address(
            line_1=addresses.line_1,
            city=addresses.city,
            postal_code=addresses.postal_code,
            country=addresses.country,
        )
    )
    department_ids = [d for d in department]
    stmt = select(Department).where(Department.id.in_(department_ids))
    result = await db.execute(stmt)
    dept = result.scalars().all()
    db_employee.departments.extend(dept)
    db.add(db_employee)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        logger.info("")
        raise ConflictException(f"email {email} already in use")
    await db.refresh(db_employee, ["addresses", "departments"])
    return db_employee


"""Login"""


async def get_by_email(db: AsyncSession, email: str) -> Employee | None:
    stmt = select(Employee).where(Employee.email == email, Employee.deleted_at.is_(None))
    result = await db.scalars(stmt)
    login = result.first()
    return login


async def get_all_employees(db: AsyncSession):
    stmt = (
        select(Employee)
        .options(selectinload(Employee.addresses), selectinload(Employee.departments))
        .where(Employee.deleted_at.is_(None))
    )
    result = await db.scalars(stmt)
    return result


async def search_employee(name: str, db: AsyncSession):
    stmt = (
        select(Employee)
        .options(selectinload(Employee.addresses), selectinload(Employee.departments))
        .where(Employee.deleted_at.is_(None), Employee.name.ilike(f"%{name}%"))
    )
    result = await db.scalars(stmt)
    return result


async def get_employee_by_id(id: int, db: AsyncSession):
    stmt = (
        select(Employee)
        .options(selectinload(Employee.addresses), selectinload(Employee.departments))
        .where(Employee.deleted_at.is_(None), Employee.id == id)
    )
    result = await db.scalars(stmt)
    return result


async def update_employee(id, db: AsyncSession, new_name: str, new_email: str, new_age: int):
    stmt = (
        select(Employee)
        .options(selectinload(Employee.addresses), selectinload(Employee.departments))
        .where(Employee.id == id, Employee.deleted_at.is_(None))
    )
    result = await db.scalars(stmt)
    employee = result.first()
    employee.name = new_name
    employee.email = new_email
    employee.age = new_age

    db.add(employee)
    await db.commit()
    await db.rollback()
    await db.refresh(employee)
    return employee


async def delete_employee(id: int, db: AsyncSession):
    stmt = (
        select(Employee)
        .options(selectinload(Employee.addresses), selectinload(Employee.departments))
        .where(Employee.id == id, Employee.deleted_at.is_(None))
    )
    result = await db.scalars(stmt)
    employee = result.first()
    employee.deleted_at = datetime.now()
    db.add(employee)
    await db.commit()
    await db.refresh(employee)
    return employee


async def update_password(name: str, db: AsyncSession, new_password: str):
    stmt = select(Employee).where(Employee.name.ilike(f"%{name}%"), Employee.deleted_at.is_(None))
    result = await db.scalars(stmt)
    employee = result.first()
    if employee is None:
        raise NotFoundException("employee not found")
    employee.password_hash = new_password
    db.add(employee)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise ConflictException("password already in use")
    await db.refresh(employee)
    return employee


async def get_all_address(employee_id: int, db: AsyncSession):
    stmt = select(Employee).options(selectinload(Employee.addresses)).where(Employee.id == employee_id)
    address = await db.execute(stmt)
    return address.scalar_one_or_none()


async def assign_department(employee_id: int, department_id: int, db: AsyncSession):
    stmt = select(Employee).options(selectinload(Employee.departments)).where(Employee.id == employee_id)
    result = await db.scalars(stmt)
    employee = result.first()

    department = await db.get(Department, department_id)

    employee.departments.append(department)
    try:
        await db.commit()
    except IntegrityError:
        db.rollback()
        raise ConflictException("Cannot duplicate department-employee pair")

    return {"employee_id": employee.id, "department_id": department.id}


async def remove_departmment(employee_id: int, department_id: int, db: AsyncSession):
    stmt = select(Employee).options(selectinload(Employee.departments)).where(Employee.id == employee_id)
    result = await db.scalars(stmt)
    employee = result.first()

    department = await db.get(Department, department_id)

    try:
        employee.departments.remove(department)
        await db.commit()
    except ValueError:
        raise NotFoundException("Department-employee pair not found")
    except IntegrityError:
        db.rollback()
        raise ConflictException("Department doesnt exist")

    return {"employee_id": employee.id, "department_id": department.id}


async def get_all_departments(employee_id: int, db: AsyncSession):
    stmt = select(Employee).options(selectinload(Employee.departments)).where(Employee.id == employee_id)
    dept = await db.execute(stmt)
    result = dept.scalar_one_or_none()
    return result
