from fastapi import status, APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
import addresses.service as address_service
from addresses.schemas import Create_Address_Input_Direct, Create_Address_Response
from auth.schemas import TokenPayload
from auth.dependancies import get_current_user

router = APIRouter(prefix="/address", tags=["Address"])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=Create_Address_Response)
async def create_address(
    body: Create_Address_Input_Direct,
    db: AsyncSession = Depends(get_db),
    _current_user: TokenPayload = Depends(get_current_user),
):
    line_1 = body.line_1
    city = body.city
    postal_code = body.postal_code
    country = body.country
    employee_id = body.employee_id
    address = await address_service.create(db, line_1, city, postal_code, country, employee_id)
    return address


@router.get("", response_model=list[Create_Address_Response])
async def get_all_addresses(
    db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    address = await address_service.get_all_addresses(db)
    return [r for r in address.all()]


@router.get("/:id", response_model=list[Create_Address_Response])
async def get_address_by_id(
    id: int, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    address = await address_service.get_address_by_id(id, db)
    return [r for r in address.all()]


@router.patch("/:id", status_code=status.HTTP_202_ACCEPTED, response_model=Create_Address_Response)
async def update_address(
    id: int,
    body: Create_Address_Input_Direct,
    db: AsyncSession = Depends(get_db),
    _current_user: TokenPayload = Depends(get_current_user),
):
    new_line_1 = body.line_1
    new_city = body.city
    new_postal_code = body.postal_code
    new_country = body.country
    edited_address = await address_service.update_address(id, db, new_line_1, new_city, new_postal_code, new_country)
    return edited_address


@router.delete("/:id", status_code=status.HTTP_200_OK, response_model=Create_Address_Response)
async def delete_address(
    id: int, db: AsyncSession = Depends(get_db), _current_user: TokenPayload = Depends(get_current_user)
):
    address = await address_service.delete_address(id, db)
    return address
