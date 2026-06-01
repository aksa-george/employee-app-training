from sqlalchemy.ext.asyncio import AsyncSession
from models.address import Address
import addresses.repo as address_repo
from exceptions import NotFoundException


async def create(db: AsyncSession, line_1: str, city: str, postal_code: int, country: str, employee_id: int) -> Address:
    address = await address_repo.create(db, line_1.strip(), city.strip(), postal_code, country.strip(), employee_id)
    return address


async def get_all_addresses(db: AsyncSession):
    address = await address_repo.get_all_addresses(db)
    return address


async def get_address_by_id(id: int, db: AsyncSession):
    address = await address_repo.get_address_by_id(id, db)
    if address is None:
        raise NotFoundException("Address not found")
    return address


async def update_address(
    id: int, db: AsyncSession, new_line_1: str, new_city: str, new_postal_code: int, new_country: str
):
    edited_address = await address_repo.update_address(id, db, new_line_1, new_city, new_postal_code, new_country)
    return edited_address


async def delete_address(id: int, db: AsyncSession):
    address = await address_repo.delete_address(id, db)
    return address
