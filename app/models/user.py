from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from base import Base


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    password = Column(String(90), nullable=False)
    user_image = Column(String(225))
    phone_number = Column(Integer)
    role = Column(String(50))
    country = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String(20), default="ACTIVE")

    company_links = relationship("CompanyUser", back_populates="user")
    owned_projects = relationship("Project", back_populates="owner_user", foreign_keys="Project.owner_user_id")
    supervised_categories = relationship("Category", back_populates="supervisor")
    created_departments = relationship("Department", back_populates="creator")
    created_teams = relationship("Team", back_populates="creator")
    project_memberships = relationship("ProjectMember", back_populates="user")
    team_memberships = relationship("TeamMember", back_populates="user")
