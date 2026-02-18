import argparse

from simulations.simulate_race import run as run_race
from simulations.simuate_season import run as run_season
from visualizations.podium_probs import plot_podium_probs
from visualizations.championship_probs import plot_championship_probs
import yaml


def load_config(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main() -> None:
    parser = argparse.ArgumentParser(description="Prediction engine CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    race = sub.add_parser("race", help="Simulate a single race")
    race.add_argument("--config", default="configs/2026_season.yaml")
    race.add_argument("--race-name", default="")
    race.add_argument("--iterations", type=int, default=None)
    race.add_argument("--seed", type=int, default=None)
    race.add_argument("--outdir", default="outputs")

    season = sub.add_parser("season", help="Simulate a full season")
    season.add_argument("--config", default="configs/2026_season.yaml")
    season.add_argument("--iterations", type=int, default=None)
    season.add_argument("--seed", type=int, default=None)
    season.add_argument("--outdir", default="outputs")

    podium = sub.add_parser("plot-podium", help="Plot podium probabilities")
    podium.add_argument("--csv", default="outputs/race_probs_bahrain.csv")
    podium.add_argument("--outdir", default="outputs/figures")

    champ = sub.add_parser("plot-championship", help="Plot championship probabilities")
    champ.add_argument("--csv", default="outputs/championship_probs.csv")
    champ.add_argument("--outdir", default="outputs/figures")

    args = parser.parse_args()

    if args.cmd == "race":
        cfg = load_config(args.config)
        iterations = args.iterations or cfg["simulation"]["race_iterations"]
        seed = args.seed or cfg["simulation"]["seed"]
        out_path = run_race(args.config, args.race_name, iterations, seed, args.outdir)
        print(f"Race probabilities written to: {out_path}")
    elif args.cmd == "season":
        cfg = load_config(args.config)
        iterations = args.iterations or cfg["simulation"]["season_iterations"]
        seed = args.seed or cfg["simulation"]["seed"]
        out_path = run_season(args.config, iterations, seed, args.outdir)
        print(f"Championship probabilities written to: {out_path}")
    elif args.cmd == "plot-podium":
        out_path = plot_podium_probs(args.csv, args.outdir)
        print(f"Plot written to: {out_path}")
    elif args.cmd == "plot-championship":
        out_path = plot_championship_probs(args.csv, args.outdir)
        print(f"Plot written to: {out_path}")


if __name__ == "__main__":
    main()
