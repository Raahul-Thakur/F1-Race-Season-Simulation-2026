from typing import Dict


def compute_team_form(driver_form: Dict[str, float], driver_team: Dict[str, str]) -> Dict[str, float]:
    totals: Dict[str, float] = {}
    counts: Dict[str, int] = {}
    for driver_id, form in driver_form.items():
        team_id = driver_team.get(driver_id)
        if team_id is None:
            continue
        totals[team_id] = totals.get(team_id, 0.0) + form
        counts[team_id] = counts.get(team_id, 0) + 1

    return {team_id: totals[team_id] / counts[team_id] for team_id in totals}
