from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from models.address import Address
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from datetime import datetime 
from exceptions import ConflictException, NotFoundException



async def create (db: AsyncSession, line_1:str, city:str, postal_code:int, country:str, employee_id:int)-> Address:
    db_address = Address(line_1=line_1, city=city, postal_code=postal_code, country=country, employee_id=employee_id)
    db.add(db_address)
    await db.commit()
    await db.refresh(db_address)

    return db_address




async def get_all_addresses(db: AsyncSession):
        stmt = select(Address).options(selectinload(Address.employee)).where(Address.deleted_at.is_(None))
        result = await db.scalars(stmt)
        return result




async def get_address_by_id(id:int, db: AsyncSession):
    stmt = select(Address).options(selectinload(Address.employee)).where(Address.deleted_at.is_(None),Address.id==id)
    result = await db.scalars(stmt)
    return result



async def update_address(id, db:AsyncSession, new_line_1:str, new_city:str , new_postal_code: str, new_country:str):
    stmt = select(Address).options(selectinload(Address.employee)).where(Address.id==id,Address.deleted_at.is_(None))
    result = await db.scalars(stmt)
    address = result.first()
    address.line_1 = new_line_1
    address.city = new_city
    address.postal_code= new_postal_code
    address.country = new_country
    db.add(address)
    await db.commit()
    await db.refresh(address)
    return address


async def delete_address(id:int, db:AsyncSession):
    stmt = select(Address).options(selectinload(Address.employee)).where(Address.id==id,Address.deleted_at.is_(None))
    result = await db.scalars(stmt)
    address = result.first()
    address.deleted_at = datetime.now()
    db.add(address)
    await db.commit()
    await db.refresh(address)
    return address



    
    