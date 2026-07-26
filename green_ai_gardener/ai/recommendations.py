"""Rule-based plant care recommendations for version 1."""

from green_ai_gardener.plants.plant_models import PlantAdviceRequest


def recommend_care(request: PlantAdviceRequest) -> str:
    """Return practical plant-care advice based on symptoms and telemetry."""

    symptoms = " ".join(symptom.lower() for symptom in request.symptoms)
    advice: list[str] = []

    if "gul" in symptoms or "yellow" in symptoms:
        advice.append("Mulig næringsmangel. Kontroller gødning og øg lys, hvis planten står mørkt.")
    if request.moisture_percent < 35:
        advice.append("Jorden er tør. Vand planten og kontroller at dræn og pumpe fungerer.")
    if request.light_lux is not None and request.light_lux < 1000:
        advice.append("Lysniveauet er lavt. Flyt planten tættere på et vindue eller brug vækstlys.")
    if request.temperature_c is not None and request.temperature_c < 12:
        advice.append("Temperaturen er lav. Beskyt planten mod kulde og træk.")

    return " ".join(advice) if advice else "Planten virker stabil. Fortsæt nuværende pasningsrutine og overvåg sensorerne."
