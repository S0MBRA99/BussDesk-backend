from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from base import Base

class Company(Base):
    __tablename__ = "company"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    password = Column(String(90), nullable=False)
    company_image = Column(String(225))
    web_url = Column(String(255))
    logo_image = Column(String(225))
    phone_number = Column(Integer)
    country = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String(20), default="ACTIVE")

    users = relationship("CompanyUser", back_populates="company")
    owned_projects = relationship("Project", back_populates="owner_company", foreign_keys="Project.owner_company_id")
