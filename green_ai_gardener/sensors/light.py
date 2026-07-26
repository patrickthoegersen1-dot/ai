"""Light sensor simulator."""

from random import uniform


class LightSensorSimulator:
    """Generate light levels in lux."""

    def read(self) -> float:
        return round(uniform(500.0, 55000.0), 2)
