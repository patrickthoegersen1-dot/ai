"""Database setup and persistence models."""

from collections.abc import Generator
from datetime import UTC, datetime

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, sessionmaker

from green_ai_gardener.app.config import get_settings


class Base(DeclarativeBase):
    """Base class for SQLAlchemy models."""


class PlantRecord(Base):
    """Persisted plant metadata and current care thresholds."""

    __tablename__ = "plants"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    plant_type: Mapped[str] = mapped_column(String(120), nullable=False)
    location: Mapped[str] = mapped_column(String(120), nullable=False)
    water_need: Mapped[str] = mapped_column(String(80), nullable=False)
    light_need: Mapped[str] = mapped_column(String(80), nullable=False)
    target_temperature_c: Mapped[float] = mapped_column(Float, nullable=False)
    moisture_minimum_percent: Mapped[float] = mapped_column(Float, nullable=False)
    watering_interval_days: Mapped[int] = mapped_column(Integer, nullable=False)
    last_watering: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    last_fertilizing: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    health_status: Mapped[str] = mapped_column(String(80), default="unknown", nullable=False)

    events: Mapped[list["WateringEventRecord"]] = relationship(back_populates="plant", cascade="all, delete-orphan")


class WateringEventRecord(Base):
    """Audit trail for automatic watering decisions."""

    __tablename__ = "watering_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    plant_id: Mapped[int] = mapped_column(ForeignKey("plants.id"), nullable=False, index=True)
    moisture_percent: Mapped[float] = mapped_column(Float, nullable=False)
    threshold_percent: Mapped[float] = mapped_column(Float, nullable=False)
    pump_started: Mapped[bool] = mapped_column(default=False, nullable=False)
    message: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False)

    plant: Mapped[PlantRecord] = relationship(back_populates="events")


database_url = get_settings().database_url
engine_kwargs = {"connect_args": {"check_same_thread": False}} if database_url.startswith("sqlite") else {}
engine = create_engine(database_url, **engine_kwargs)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)


def init_db() -> None:
    """Create database tables when they do not already exist."""

    Base.metadata.create_all(bind=engine)


def get_db() -> Generator[Session, None, None]:
    """FastAPI dependency that yields a database session."""

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
