"""Plant CRUD operations."""

from sqlalchemy.orm import Session

from green_ai_gardener.app.database import PlantRecord
from green_ai_gardener.plants.plant_models import PlantCreate


class PlantManager:
    """Manage plants in the database."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def create_plant(self, plant: PlantCreate) -> PlantRecord:
        record = PlantRecord(**plant.model_dump())
        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)
        return record

    def list_plants(self) -> list[PlantRecord]:
        return list(self.db.query(PlantRecord).order_by(PlantRecord.name).all())

    def get_plant(self, plant_id: int) -> PlantRecord | None:
        return self.db.get(PlantRecord, plant_id)
