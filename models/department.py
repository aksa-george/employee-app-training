"""
Department entity — ORM mapped class for table `department`.
"""

from datetime import datetime
from typing import Any, Optional
from models.entity import Entity, datetime_to_iso
from models.employee import Employee
from sqlalchemy import DateTime, Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from models.association import employee_department
from database import Base

def _datetime_to_iso(value: datetime | None) -> str | None:
    if value is None:
        return None
    return value.isoformat()


class Department(Entity):
    __tablename__ = "department"
    __abstract__ = False

    name: Mapped[str] = mapped_column(String(100), nullable=False,unique=True) # nullable= if a key is to be strictly required it can be set false.

    employees: Mapped[list["Employee"]] = relationship("Employee", secondary = employee_department,back_populates = "departments") 

    def to_api_dict(self) -> dict[str, Any]:
        """JSON-friendly representation (ISO 8601 for timestamps)."""
        return {
            "id": self.id,
            "name": self.name,
            "created_at": _datetime_to_iso(self.created_at),
            "updated_at": _datetime_to_iso(self.updated_at),
            "deleted_at": _datetime_to_iso(self.deleted_at),
        }
    