"""Temperature sensor simulator."""

from random import uniform


class TemperatureSensorSimulator:
    """Generate indoor/greenhouse temperature values in Celsius."""

    def read(self) -> float:
        return round(uniform(15.0, 32.0), 2)
