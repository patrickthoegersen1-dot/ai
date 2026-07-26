"""FastAPI application for Green AI Gardener."""

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from green_ai_gardener.ai.plant_analyzer import PlantAnalyzer
from green_ai_gardener.app.config import get_settings
from green_ai_gardener.app.database import get_db, init_db
from green_ai_gardener.plants.plant_manager import PlantManager
from green_ai_gardener.plants.plant_models import PlantAdviceRequest, PlantCreate, PlantRead, SensorReading
from green_ai_gardener.sensors.light import LightSensorSimulator
from green_ai_gardener.sensors.moisture import MoistureSensorSimulator
from green_ai_gardener.sensors.temperature import TemperatureSensorSimulator
from green_ai_gardener.watering.watering_logic import WateringDecision, WateringService

settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0")


@app.on_event("startup")
def on_startup() -> None:
    """Initialize persistent storage on application startup."""

    init_db()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": settings.app_name}


@app.post("/plants", response_model=PlantRead, status_code=status.HTTP_201_CREATED)
def create_plant(plant: PlantCreate, db: Session = Depends(get_db)) -> PlantRead:
    return PlantManager(db).create_plant(plant)


@app.get("/plants", response_model=list[PlantRead])
def list_plants(db: Session = Depends(get_db)) -> list[PlantRead]:
    return PlantManager(db).list_plants()


@app.get("/plants/{plant_id}/sensors", response_model=SensorReading)
def read_sensors(plant_id: int, db: Session = Depends(get_db)) -> SensorReading:
    plant = PlantManager(db).get_plant(plant_id)
    if plant is None:
        raise HTTPException(status_code=404, detail="Plant not found")
    return SensorReading(
        plant_id=plant.id,
        moisture_percent=MoistureSensorSimulator().read(),
        temperature_c=TemperatureSensorSimulator().read(),
        light_lux=LightSensorSimulator().read(),
    )


@app.post("/plants/{plant_id}/watering", response_model=WateringDecision)
def evaluate_watering(plant_id: int, moisture_percent: float, db: Session = Depends(get_db)) -> WateringDecision:
    plant = PlantManager(db).get_plant(plant_id)
    if plant is None:
        raise HTTPException(status_code=404, detail="Plant not found")
    try:
        return WateringService(db).evaluate(plant, moisture_percent)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/ai/advice")
def get_ai_advice(request: PlantAdviceRequest) -> dict[str, str]:
    return {"advice": PlantAnalyzer().analyze(request)}
