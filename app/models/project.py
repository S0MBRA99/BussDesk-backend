from sqlalchemy import Column, Integer, String, Text, Date, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from base import Base

class Project(Base):
    __tablename__ = "project"
    __table_args__ = (
        CheckConstraint(
            "(owner_company_id IS NOT NULL AND owner_user_id IS NULL) OR "
            "(owner_user_id IS NOT NULL AND owner_company_id IS NULL)",
            name="chk_project_owner"
        ),
    )

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date)
    status = Column(String(50), default="ACTIVE")
    owner_company_id = Column(Integer, ForeignKey("company.id"))
    owner_user_id = Column(Integer, ForeignKey("user.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    owner_company = relationship("Company", back_populates="owned_projects")
    owner_user = relationship("User", back_populates="owned_projects")
    departments = relationship("Department", back_populates="project")
    members = relationship("ProjectMember", back_populates="project")
