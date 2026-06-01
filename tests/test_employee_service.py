


import pytest
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from database import Base
from employees import service as employee_service
from models.schemas import Create_Employee_Input


@pytest.mark.asyncio
async def test_create_employee_persists_the_record():
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
        echo=True,
    )

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    session_factory = async_sessionmaker(bind=engine, class_=AsyncSession)

    async with session_factory() as db:
        body = Create_Employee_Input(
            name="Ada",
            email="ada@example.com",
            age=22,
            password="secret123",
            address = None,
            department_id = None
        )
        employee = await employee_service.create(db, body.name, body.email,body.age, body.password,body.address,body.department_id)
        

        assert employee.id is not None
        assert employee.name == "Ada"
        assert employee.email == "ada@example.com"
        assert employee.age==22
        assert employee.password=="secret123"
        assert employee.address == None
        assert employee.department_id == None



    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

    await engine.dispose()