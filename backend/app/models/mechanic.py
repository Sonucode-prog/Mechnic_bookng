from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Mechnic_bookng.backend.app.database import Base


class Mechanic(Base):
    __tablename__ = "mechanics"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    phone: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="AVAILABLE",
        index=True,
    )

    jobs_completed: Mapped[int] = mapped_column(
        default=0,
        nullable=False,
    )

    bookings = relationship(
        "Booking",
        back_populates="mechanic",
    )