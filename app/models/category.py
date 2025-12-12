from sqlalchemy import Column, Integer, String, Text, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from base import Base

class Category(Base):
    __tablename__ = "category"
    __table_args__ = (UniqueConstraint("name", "department_id", name="uix_category_department"),)

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    department_id = Column(Integer, ForeignKey("department.id"), nullable=False)
    supervisor_id = Column(Integer, ForeignKey("user.id"), nullable=False)

    department = relationship("Department", back_populates="categories")
    supervisor = relationship("User", back_populates="supervised_categories")
    teams = relationship("Team", back_populates="category")
