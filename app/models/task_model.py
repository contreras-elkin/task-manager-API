from sqlalchemy import Enum as SAEnum 
from datetime import datetime
from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import TEXT, Boolean, DateTime, ForeignKey, Integer, String
from sqlalchemy.sql import func
from app.models.enums.task_priority_enum import PriorityTask
from app.models.enums.task_status_enum import StatusTask
from app.db.base_class import Base


class Task(Base):
    __tablename__="tasks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    project_id: Mapped[int] = mapped_column(Integer,ForeignKey("projects.id", ondelete="CASCADE"))
    assignee_id: Mapped[Optional[int]] = mapped_column(Integer,ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    title: Mapped[str] = mapped_column(String(100),nullable=False)
    description: Mapped[Optional[str]] = mapped_column(TEXT,nullable=True)
    status: Mapped[StatusTask] = mapped_column(SAEnum (StatusTask, values_callable=lambda x: [e.value for e in x]), nullable=False, default=StatusTask.PENDING)
    priority: Mapped[PriorityTask] = mapped_column(SAEnum (PriorityTask,values_callable=lambda x: [e.value for e in x]), nullable=False, default=PriorityTask.MEDIUM)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    due_date: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
    project = relationship(
        "Project",
        back_populates="tasks"
    )
    assignee = relationship(
        "User",
        back_populates="tasks"
    )