"""Pump abstraction for automatic watering."""

from dataclasses import dataclass
from datetime import UTC, datetime


@dataclass(frozen=True)
class PumpResult:
    """Result from a pump activation."""

    started: bool
    started_at: datetime | None
    message: str


class SimulatedPumpController:
    """Safe pump implementation that only simulates watering."""

    def start(self, duration_seconds: int = 10) -> PumpResult:
        if duration_seconds <= 0:
            return PumpResult(False, None, "Pump duration must be positive.")
        return PumpResult(True, datetime.now(UTC), f"Simulated pump started for {duration_seconds} seconds.")
