"""Application user used for authentication and role-based access.
Each user belongs to a company (multi-tenant isolation), can be
activated/deactivated by an admin (Improvement 6), and may be granted
attendance-module access by an admin (Improvement 7).
"""
from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database.connection import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="user")  # admin | user
    company_id = Column(Integer, ForeignKey("companies.id"))
    is_active = Column(Boolean, default=True)
    deactivated_by = Column(String, nullable=True)
    attendance_access = Column(Boolean, default=False)  # granted by an admin

    company = relationship("Company", back_populates="users")
