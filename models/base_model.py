from dataclasses import dataclass
from typing import Dict


@dataclass
class ModelConfig:
    driver_rating: float = 1.0
    team_rating: float = 0.8
    driver_form: float = 0.4
    team_form: float = 0.3
    qualifying: float = 0.5
    race_pace: float = 0.7


class BaseModel:
    def __init__(self, config: ModelConfig) -> None:
        self.config = config

    def score(self, features: Dict[str, float]) -> float:
        return (
            features.get("driver_rating", 0.0) * self.config.driver_rating
            + features.get("team_rating", 0.0) * self.config.team_rating
            + features.get("driver_form", 0.0) * self.config.driver_form
            + features.get("team_form", 0.0) * self.config.team_form
            + features.get("qualifying", 0.0) * self.config.qualifying
            + features.get("race_pace", 0.0) * self.config.race_pace
        )
