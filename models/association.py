from sqlalchemy import Table, Column, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from database.connection import Base

employee_department = Table(
    "employee_department",
    Base.metadata,
    Column("employee_id", Integer, ForeignKey("employees.id"), primary_key=True),
    Column("department_id", Integer, ForeignKey("department.id"), primary_key=True)
)



# class employee_department(Base):
#     __tablename__ = "employee_department"
#     __abstract__ = False

#     employee_id: Mapped[int] = mapped_column(Integer, ForeignKey("employees.id"), primary_key=True)
#     department_id: Mapped[int] = mapped_column(Integer, ForeignKey("department.id"), primary_key=True)