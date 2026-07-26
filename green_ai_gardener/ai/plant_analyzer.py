"""Plant analysis facade."""

from green_ai_gardener.ai.recommendations import recommend_care
from green_ai_gardener.plants.plant_models import PlantAdviceRequest


class PlantAnalyzer:
    """Analyze plant problems and produce recommendations."""

    def analyze(self, request: PlantAdviceRequest) -> str:
        return recommend_care(request)
