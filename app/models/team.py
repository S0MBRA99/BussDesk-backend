from sqlalchemy import Column, Integer, String, Text, ForeignKey, UniqueConstraint, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from base import Base

class Team(Base):
    __tablename__ = "team"
    __table_args__ = (UniqueConstraint("name", "category_id", name="uix_team_category"),)

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    category_id = Column(Integer, ForeignKey("category.id"), nullable=False)
    created_by = Column(Integer, ForeignKey("user.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    category = relationship("Category", back_populates="teams")
    creator = relationship("User", back_populates="created_teams")
    members = relationship("TeamMember", back_populates="team")
