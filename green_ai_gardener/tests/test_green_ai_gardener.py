"""Tests for Green AI Gardener version 1."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from green_ai_gardener.ai.plant_analyzer import PlantAnalyzer
from green_ai_gardener.app.database import Base
from green_ai_gardener.plants.plant_manager import PlantManager
from green_ai_gardener.plants.plant_models import PlantAdviceRequest, PlantCreate
from green_ai_gardener.sensors.light import LightSensorSimulator
from green_ai_gardener.sensors.moisture import MoistureSensorSimulator
from green_ai_gardener.sensors.temperature import TemperatureSensorSimulator
from green_ai_gardener.watering.watering_logic import WateringService


def make_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine, expire_on_commit=False)()


def tomato_payload() -> PlantCreate:
    return PlantCreate(
        name="Tomat",
        plant_type="Grøntsag",
        location="Drivhus",
        water_need="Middel",
        light_need="Højt",
        target_temperature_c=22.0,
        moisture_minimum_percent=40.0,
        watering_interval_days=2,
        health_status="sund",
    )


def test_create_and_list_plant() -> None:
    db = make_session()
    plant = PlantManager(db).create_plant(tomato_payload())

    plants = PlantManager(db).list_plants()

    assert plant.name == "Tomat"
    assert plants[0].location == "Drivhus"
    assert plants[0].moisture_minimum_percent == 40.0


def test_sensor_simulators_return_expected_ranges() -> None:
    assert 20.0 <= MoistureSensorSimulator().read() <= 85.0
    assert 15.0 <= TemperatureSensorSimulator().read() <= 32.0
    assert 500.0 <= LightSensorSimulator().read() <= 55000.0


def test_watering_starts_pump_and_records_event_when_moisture_is_low() -> None:
    db = make_session()
    plant = PlantManager(db).create_plant(tomato_payload())

    decision = WateringService(db).evaluate(plant, moisture_percent=30.0)

    assert decision.should_water is True
    assert decision.event_id is not None
    assert "Low moisture" in decision.alert
    assert plant.last_watering is not None


def test_watering_does_not_start_when_moisture_is_safe() -> None:
    db = make_session()
    plant = PlantManager(db).create_plant(tomato_payload())

    decision = WateringService(db).evaluate(plant, moisture_percent=55.0)

    assert decision.should_water is False
    assert decision.event_id is None


def test_ai_advice_for_yellow_leaves_and_dry_soil() -> None:
    request = PlantAdviceRequest(plant_name="Tomat", symptoms=["Blade gule"], moisture_percent=30.0)

    advice = PlantAnalyzer().analyze(request)

    assert "Mulig næringsmangel" in advice
    assert "Jorden er tør" in advice
