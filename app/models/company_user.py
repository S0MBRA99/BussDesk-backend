from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from base import Base

class CompanyUser(Base):
    __tablename__ = "company_user"
    __table_args__ = (UniqueConstraint("user_id", "company_id", name="uix_user_company"),)

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    company_id = Column(Integer, ForeignKey("company.id"), nullable=False)
    role = Column(String(50))
    joined_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="company_links")
    company = relationship("Company", back_populates="users")
