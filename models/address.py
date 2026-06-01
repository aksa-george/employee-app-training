"""
Address entity — ORM mapped class for table `address`.
"""

from datetime import datetime
from typing import Any, Optional
from models.entity import Entity, datetime_to_iso
from models.employee import Employee
from sqlalchemy import DateTime, Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base



def _datetime_to_iso(value: datetime | None) -> str | None:
    if value is None:
        return None
    return value.isoformat()


class Address(Entity):
    __tablename__ = "address"
    __abstract__ = False

    employee_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("employees.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    line_1: Mapped[str] = mapped_column(String(100), nullable=False) # nullable= if a key is to be strictly required it can be set false.
    city: Mapped[str] = mapped_column(String(200), nullable=False)
    postal_code: Mapped[str] = mapped_column(String(10), nullable=True)
    country:Mapped[str] = mapped_column(String(200), nullable=False)

    employee: Mapped["Employee"] = relationship("Employee", back_populates = "addresses") 

    def to_api_dict(self) -> dict[str, Any]:
        """JSON-friendly representation (ISO 8601 for timestamps)."""
        return {
            "employee_id": self.employee_id,
            "id": self.id,
            "line_1": self.line_1,
            "city": self.city,
            "postal_code":self.postal_code,
            "country": self.country,
            "created_at": _datetime_to_iso(self.created_at),
            "updated_at": _datetime_to_iso(self.updated_at),
            "deleted_at": _datetime_to_iso(self.deleted_at),
        }
    