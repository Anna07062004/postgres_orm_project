from sqlalchemy import(
    Boolean,
    Date,
    Integer,
    Numeric,
    Text,
    ForeignKey,
    CheckConstraint,
    text
)

from datetime import date
from typing import Optional
from decimal import Decimal
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

class Department(Base):
    __tablename__="department"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(Text, nullable=False, unique=True)

    employees: Mapped[Optional["Employee"]] = relationship(
        back_populates="department"
    )

class Employee(Base):
    __tablename__="employee"
    __tablen_arge__=(
        CheckConstraint("salary > 0", name="check_employee_salary_possitive"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    deportment_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("department.id"),
        nullable=True
    )

    salary: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(10, 2),
        nullable=True
    )

    hired_at: Mapped[date] = mapped_column(
        Date,
        server_default=text("CURRENT_DATE")
    )

    project: Mapped[list["Project"]] = relationship(
        back_populates= "employee"
    )

    deportment: Mapped[Optional["Department"]] = relationship(
        back_populates="employees"
    )

class Project(Base):
    __tablename__="projects"
    __table_arge__=(
        CheckConstraint("budget >= 0", name="check_projects_budget_not_negative"),
    )
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)

    employee_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("employee.id"),
        nullable=True
    )

    budget: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(12, 2),
        nullable=True
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        server_default=text("TRUE")
    )

    employee: Mapped[Optional["Employee"]] = relationship(
        back_populates="projects",
        
    )

