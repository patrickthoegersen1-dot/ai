"""Decision logic for watering plants."""

from dataclasses import dataclass

from sqlalchemy.orm import Session

from green_ai_gardener.app.database import PlantRecord, WateringEventRecord
from green_ai_gardener.watering.pump_controller import SimulatedPumpController


@dataclass(frozen=True)
class WateringDecision:
    """Outcome of a watering evaluation."""

    should_water: bool
    alert: str
    event_id: int | None = None


class WateringService:
    """Evaluate sensor data and trigger simulated watering when needed."""

    def __init__(self, db: Session, pump: SimulatedPumpController | None = None) -> None:
        self.db = db
        self.pump = pump or SimulatedPumpController()

    def evaluate(self, plant: PlantRecord, moisture_percent: float) -> WateringDecision:
        if not 0 <= moisture_percent <= 100:
            raise ValueError("moisture_percent must be between 0 and 100")

        if moisture_percent >= plant.moisture_minimum_percent:
            return WateringDecision(False, "Soil moisture is within the safe range.")

        pump_result = self.pump.start()
        event = WateringEventRecord(
            plant_id=plant.id,
            moisture_percent=moisture_percent,
            threshold_percent=plant.moisture_minimum_percent,
            pump_started=pump_result.started,
            message=f"Low moisture alert: {pump_result.message}",
        )
        if pump_result.started:
            plant.last_watering = pump_result.started_at
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)
        return WateringDecision(True, event.message, event.id)
