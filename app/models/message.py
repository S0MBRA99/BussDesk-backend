from sqlalchemy import String, DateTime, ForeignKey, func, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..database import Base

class Message(Base):
    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())

    chat_id: Mapped[int] = mapped_column(ForeignKey("chats.id"), nullable=False)
    created_by: Mapped[int] = mapped_column(ForeignKey("team_members.id"), nullable=False)

    chat = relationship("Chat", back_populates="messages")
    author = relationship("TeamMember")
