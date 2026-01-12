from sqlalchemy import String, DateTime, ForeignKey, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..database import Base

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    description: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str | None] = mapped_column(String(50))
    priority: Mapped[str | None] = mapped_column(String(50))
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
    due_date: Mapped[str | None] = mapped_column(DateTime)

    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"), nullable=False)
    created_by: Mapped[int] = mapped_column(ForeignKey("team_members.id"), nullable=False)
    assigned_to: Mapped[int | None] = mapped_column(ForeignKey("team_members.id"))

    team = relationship("Team")
    creator = relationship("TeamMember", foreign_keys=[created_by])
    assignee = relationship("TeamMember", foreign_keys=[assigned_to])
