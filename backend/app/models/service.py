from sqlalchemy import Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Mechnic_bookng.backend.app.database import Base


class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    category: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        index=True,
    )

    base_price: Mapped[float] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    bookings = relationship(
        "Booking",
        back_populates="service",
    )