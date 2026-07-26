"""MQTT client for Home Assistant discovery and sensor publishing."""

import json
import paho.mqtt.client as mqtt

from green_ai_gardener.app.config import Settings, get_settings
from green_ai_gardener.plants.plant_models import SensorReading


class HomeAssistantMqttClient:
    """Publish Green AI Gardener telemetry to MQTT topics."""

    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

    def connect(self) -> None:
        self.client.connect(self.settings.mqtt_host, self.settings.mqtt_port, keepalive=60)

    def publish_sensor_reading(self, reading: SensorReading) -> None:
        topic = f"{self.settings.mqtt_topic_prefix}/plants/{reading.plant_id}/state"
        self.client.publish(topic, reading.model_dump_json(), qos=1, retain=True)

    def publish_discovery(self, plant_id: int, name: str) -> None:
        payload = {
            "name": f"{name} Soil Moisture",
            "state_topic": f"{self.settings.mqtt_topic_prefix}/plants/{plant_id}/state",
            "value_template": "{{ value_json.moisture_percent }}",
            "unit_of_measurement": "%",
            "unique_id": f"green_ai_gardener_{plant_id}_moisture",
        }
        topic = f"homeassistant/sensor/green_ai_gardener_{plant_id}_moisture/config"
        self.client.publish(topic, json.dumps(payload), qos=1, retain=True)
