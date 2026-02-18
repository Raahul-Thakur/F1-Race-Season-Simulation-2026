import argparse
import os
from typing import Dict, List
import yaml

from models.base_model import ModelConfig
from models.monte_carlo import MonteCarloSimulator, SimulationConfig


def load_config(path: str) -> Dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def build_mappings(config: Dict):
    drivers = config["drivers"]
    teams = config["teams"]

    driver_ids: List[str] = [d["id"] for d in drivers]
    driver_rating = {d["id"]: d["driver_rating"] for d in drivers}
    driver_team = {d["id"]: d["team"] for d in drivers}
    team_rating = {t["id"]: t["team_rating"] for t in teams}

    return driver_ids, driver_rating, driver_team, team_rating


def run(config_path: str, race_name: str, iterations: int, seed: int, outdir: str) -> str:
    config = load_config(config_path)
    driver_ids, driver_rating, driver_team, team_rating = build_mappings(config)

    sim_cfg = SimulationConfig(randomness_std=config["simulation"]["randomness_std"])
    model_cfg = ModelConfig(**config.get("model_weights", {}))
    simulator = MonteCarloSimulator(model_cfg, sim_cfg, seed)

    race_list = config["season"]["races"]
    selected_race = race_name or race_list[0]
    if selected_race not in race_list:
        selected_race = race_list[0]

    df = simulator.run_race_simulation(
        driver_ids,
        driver_rating,
        team_rating,
        driver_team,
        iterations,
    )

    os.makedirs(outdir, exist_ok=True)
    safe_race = selected_race.replace(" ", "_").lower()
    out_path = os.path.join(outdir, f"race_probs_{safe_race}.csv")
    df.to_csv(out_path, index=False)
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulate a single race via Monte Carlo")
    parser.add_argument("--config", default="configs/2026_season.yaml")
    parser.add_argument("--race-name", default="")
    parser.add_argument("--iterations", type=int, default=None)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--outdir", default="outputs")
    args = parser.parse_args()

    cfg = load_config(args.config)
    iterations = args.iterations or cfg["simulation"]["race_iterations"]
    seed = args.seed or cfg["simulation"]["seed"]

    out_path = run(args.config, args.race_name, iterations, seed, args.outdir)
    print(f"Race probabilities written to: {out_path}")


if __name__ == "__main__":
    main()
