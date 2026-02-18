from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple
import numpy as np
import pandas as pd

from .base_model import BaseModel, ModelConfig
from features.driver_form import DriverFormState, initialize_form
from features.team_form import compute_team_form
from features.qualifying_features import simulate_qualifying_scores
from features.race_pace_features import simulate_race_pace_scores


@dataclass
class SimulationConfig:
    randomness_std: float = 1.25


class MonteCarloSimulator:
    def __init__(self, model_config: ModelConfig, sim_config: SimulationConfig, seed: int) -> None:
        self.model = BaseModel(model_config)
        self.sim_config = sim_config
        self.rng = np.random.default_rng(seed)

    def _build_feature_vector(
        self,
        driver_id: str,
        driver_rating: Dict[str, float],
        team_rating: Dict[str, float],
        driver_team: Dict[str, str],
        driver_form: Dict[str, float],
        team_form: Dict[str, float],
        qualifying: Dict[str, float],
        race_pace: Dict[str, float],
    ) -> Dict[str, float]:
        return {
            "driver_rating": driver_rating.get(driver_id, 0.0),
            "team_rating": team_rating.get(driver_team[driver_id], 0.0),
            "driver_form": driver_form.get(driver_id, 0.0),
            "team_form": team_form.get(driver_team[driver_id], 0.0),
            "qualifying": qualifying.get(driver_id, 0.0),
            "race_pace": race_pace.get(driver_id, 0.0),
        }

    def simulate_race_once(
        self,
        drivers: Iterable[str],
        driver_rating: Dict[str, float],
        team_rating: Dict[str, float],
        driver_team: Dict[str, str],
        driver_form: Dict[str, float],
    ) -> List[str]:
        qualifying = simulate_qualifying_scores(driver_rating, team_rating, driver_team, self.rng)
        race_pace = simulate_race_pace_scores(driver_rating, team_rating, driver_team, self.rng)
        team_form = compute_team_form(driver_form, driver_team)

        scored: List[Tuple[str, float]] = []
        for driver_id in drivers:
            features = self._build_feature_vector(
                driver_id,
                driver_rating,
                team_rating,
                driver_team,
                driver_form,
                team_form,
                qualifying,
                race_pace,
            )
            base_score = self.model.score(features)
            noise = self.rng.normal(0.0, self.sim_config.randomness_std)
            scored.append((driver_id, base_score + noise))

        scored.sort(key=lambda x: x[1], reverse=True)
        return [driver_id for driver_id, _ in scored]

    def run_race_simulation(
        self,
        drivers: List[str],
        driver_rating: Dict[str, float],
        team_rating: Dict[str, float],
        driver_team: Dict[str, str],
        iterations: int,
    ) -> pd.DataFrame:
        wins = {d: 0 for d in drivers}
        podiums = {d: 0 for d in drivers}
        avg_finish = {d: 0.0 for d in drivers}
        driver_form = initialize_form(drivers)

        for _ in range(iterations):
            order = self.simulate_race_once(drivers, driver_rating, team_rating, driver_team, driver_form)
            for idx, driver_id in enumerate(order, start=1):
                if idx == 1:
                    wins[driver_id] += 1
                if idx <= 3:
                    podiums[driver_id] += 1
                avg_finish[driver_id] += idx

        data = []
        for driver_id in drivers:
            data.append(
                {
                    "driver_id": driver_id,
                    "win_prob": wins[driver_id] / iterations,
                    "podium_prob": podiums[driver_id] / iterations,
                    "avg_finish": avg_finish[driver_id] / iterations,
                }
            )

        return pd.DataFrame(data).sort_values(by="win_prob", ascending=False)

    def run_season_simulation(
        self,
        races: List[str],
        drivers: List[str],
        driver_rating: Dict[str, float],
        team_rating: Dict[str, float],
        driver_team: Dict[str, str],
        points: List[int],
        iterations: int,
    ) -> pd.DataFrame:
        champion_counts = {d: 0 for d in drivers}

        for _ in range(iterations):
            driver_points = {d: 0 for d in drivers}
            form_state = DriverFormState(window=5)
            driver_form = initialize_form(drivers)

            for _race in races:
                order = self.simulate_race_once(drivers, driver_rating, team_rating, driver_team, driver_form)
                for idx, driver_id in enumerate(order, start=1):
                    if idx <= len(points):
                        driver_points[driver_id] += points[idx - 1]
                driver_form = form_state.update(order)

            champion = max(driver_points.items(), key=lambda x: x[1])[0]
            champion_counts[champion] += 1

        data = []
        for driver_id in drivers:
            data.append(
                {
                    "driver_id": driver_id,
                    "championship_prob": champion_counts[driver_id] / iterations,
                }
            )

        return pd.DataFrame(data).sort_values(by="championship_prob", ascending=False)
