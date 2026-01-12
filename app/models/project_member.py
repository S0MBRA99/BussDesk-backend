from sqlalchemy import String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..database import Base

class ProjectMember(Base):
    __tablename__ = "project_members"

    id: Mapped[int] = mapped_column(primary_key=True)

    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    role: Mapped[str | None] = mapped_column(String(50))
    invited_at: Mapped[str | None] = mapped_column(DateTime(timezone=True))
    accepted_at: Mapped[str | None] = mapped_column(DateTime(timezone=True))
    status: Mapped[str | None] = mapped_column(String(20))
    access_token: Mapped[str | None] = mapped_column(String(350))

    project = relationship("Project", back_populates="members")
    user = relationship("User")
