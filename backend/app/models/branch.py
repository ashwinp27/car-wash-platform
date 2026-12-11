from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    String, Boolean, DateTime, ForeignKey,
    CheckConstraint, UniqueConstraint, func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Branch(Base):
    __tablename__ = "branches"

    __table_args__ = (
        CheckConstraint(
            "booking_mode IN ('fcfs', 'appointment', 'hybrid')",
            name="ck_branch_booking_mode"
        ),
        UniqueConstraint(
            "business_id", "name",
            name="uq_branch_business_name"
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    business_id: Mapped[UUID] = mapped_column(
        ForeignKey("businesses.id"),
        nullable=False,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    address: Mapped[str | None] = mapped_column(
        String(500)
    )

    timezone: Mapped[str] = mapped_column(
        String(50),
        default="Asia/Kolkata",
        nullable=False
    )

    booking_mode: Mapped[str] = mapped_column(
        String(20),
        default="fcfs",
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
