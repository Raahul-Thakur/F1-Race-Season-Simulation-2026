from typing import Dict
import numpy as np


def simulate_qualifying_scores(
    driver_rating: Dict[str, float],
    team_rating: Dict[str, float],
    driver_team: Dict[str, str],
    rng: np.random.Generator,
) -> Dict[str, float]:
    scores: Dict[str, float] = {}
    for driver_id, d_rating in driver_rating.items():
        t_rating = team_rating.get(driver_team[driver_id], 0.0)
        base = 0.4 * d_rating + 0.2 * t_rating
        scores[driver_id] = base + rng.normal(0.0, 0.3)
    return scores
