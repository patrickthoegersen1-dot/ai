"""Pydantic models for plants and telemetry."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PlantBase(BaseModel):
    """Shared plant fields."""

    name: str = Field(min_length=1, max_length=120)
    plant_type: str = Field(min_length=1, max_length=120)
    location: str = Field(min_length=1, max_length=120)
    water_need: str
    light_need: str
    target_temperature_c: float
    moisture_minimum_percent: float = Field(ge=0, le=100)
    watering_interval_days: int = Field(ge=1)
    last_watering: datetime | None = None
    last_fertilizing: datetime | None = None
    health_status: str = "unknown"


class PlantCreate(PlantBase):
    """Payload for creating a plant."""


class PlantRead(PlantBase):
    """Plant response model."""

    id: int
    model_config = ConfigDict(from_attributes=True)


class SensorReading(BaseModel):
    """Current simulated or physical sensor reading."""

    plant_id: int
    moisture_percent: float = Field(ge=0, le=100)
    temperature_c: float
    light_lux: float = Field(ge=0)


class PlantAdviceRequest(BaseModel):
    """Input for AI-assisted plant problem analysis."""

    plant_name: str
    symptoms: list[str]
    moisture_percent: float = Field(ge=0, le=100)
    light_lux: float | None = None
    temperature_c: float | None = None
