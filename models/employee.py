"""
Employee entity — ORM mapped class for table `employees`.
"""

from datetime import datetime
import enum
from sqlalchemy import Enum
from typing import Any
from models.entity import Entity
from sqlalchemy import Integer, String
from models.association import employee_department
from sqlalchemy.orm import Mapped, mapped_column, relationship

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.address import Address
    from models.department import Department


def _datetime_to_iso(value: datetime | None) -> str | None:
    if value is None:
        return None
    return value.isoformat()


class EmployeeRole(str, enum.Enum):
    UI = "UI"
    UX = "UX"
    DEVELOPER = "Developer"
    HR = "HR"


class Employee(Entity):
    __tablename__ = "employees"
    __abstract__ = False

    name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )  # nullable= if a key is to be strictly required it can be set false.
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    age: Mapped[int] = mapped_column(Integer, nullable=True)
    password_hash: Mapped[str | None] = mapped_column(String(255), nullable=True)
    addresses: Mapped[list["Address"]] = relationship(
        "Address",
        primaryjoin="and_(Employee.id == Address.employee_id, Address.deleted_at.is_(None))",
        back_populates="employee",
    )
    departments: Mapped[list["Department"]] = relationship(
        "Department", secondary=employee_department, back_populates="employees"
    )

    role: Mapped[EmployeeRole] = mapped_column(
        Enum(EmployeeRole, name="employeerole", values_callable=lambda enum_cls: [e.value for e in enum_cls]),
        nullable=False,
        server_default=EmployeeRole.DEVELOPER.value,
    )

    def to_api_dict(self) -> dict[str, Any]:
        """JSON-friendly representation (ISO 8601 for timestamps)."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "age": self.age,
            "addresses": self.addresses,
            "department": self.department,
            "role": self.role,
            "created_at": _datetime_to_iso(self.created_at),
            "updated_at": _datetime_to_iso(self.updated_at),
            "deleted_at": _datetime_to_iso(self.deleted_at),
        }
