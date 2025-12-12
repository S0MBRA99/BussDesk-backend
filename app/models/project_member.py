from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from base import Base


class ProjectMember(Base):
    __tablename__ = "project_member"
    __table_args__ = (UniqueConstraint("project_id", "user_id", name="uix_project_user"),)

    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("project.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)

    role = Column(String(50))
    department_id = Column(Integer, ForeignKey("department.id"), nullable=True)
    category_id = Column(Integer, ForeignKey("category.id"), nullable=True)
    team_id = Column(Integer, ForeignKey("team.id"), nullable=True)

    invitation_token = Column(String(36), default=lambda: str(uuid.uuid4()), nullable=False)
    status = Column(String(20), default="PENDING")  # PENDING / ACCEPTED
    invited_at = Column(DateTime, default=datetime.utcnow)
    accepted_at = Column(DateTime)

    project = relationship("Project", back_populates="members")
    user = relationship("User", back_populates="project_memberships")
    department = relationship("Department")
    category = relationship("Category")
    team = relationship("Team")
