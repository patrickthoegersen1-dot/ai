"""Soil moisture sensor simulator."""

from random import uniform


class MoistureSensorSimulator:
    """Generate realistic soil moisture values in percent."""

    def read(self) -> float:
        return round(uniform(20.0, 85.0), 2)
