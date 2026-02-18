# Prediction Engine

A lightweight Monte Carlo simulation engine for racing predictions. It simulates single races and full seasons using configurable driver/team ratings and feature weights, then outputs probability tables and plots.

## Project Structure
- `configs/2026_season.yaml`: Season config (races, drivers, teams, points, simulation settings).
- `features/driver_form.py`: Maintains rolling driver form scores across simulated races.
- `features/team_form.py`: Aggregates driver form into team form scores.
- `features/qualifying_features.py`: Generates qualifying-based performance features.
- `features/race_pace_features.py`: Generates race-pace performance features.
- `models/base_model.py`: Linear scoring model and weight configuration.
- `models/monte_carlo.py`: Core Monte Carlo simulator for races and seasons.
- `simulations/simulate_race.py`: CLI + runner for a single race simulation.
- `simulations/simuate_season.py`: CLI + runner for a full season simulation.
- `visualizations/podium_probs.py`: Plots podium probabilities from race output.
- `visualizations/championship_probs.py`: Plots championship probabilities from season output.
- `main.py`: Unified CLI entrypoint.

## Setup
1. Create a virtual environment (optional):
   `python -m venv .venv`
2. Activate it:
   `.\.venv\Scripts\Activate.ps1`
3. Install dependencies:
   `pip install -r requirements.txt`

## Run a Single Race
`python main.py race --config configs/2026_season.yaml --race-name Bahrain`

Output:
- `outputs/race_probs_bahrain.csv`

## Run a Full Season
`python main.py season --config configs/2026_season.yaml`

Output:
- `outputs/championship_probs.csv`

## Plot Results
- Podium probabilities:
  `python main.py plot-podium --csv outputs/race_probs_bahrain.csv`
- Championship probabilities:
  `python main.py plot-championship --csv outputs/championship_probs.csv`

Plots are saved to:
- `outputs/figures/podium_probs.png`
- `outputs/figures/championship_probs.png`

## Notes
- Adjust driver/team ratings and model weights in `configs/2026_season.yaml`.
- Increase `race_iterations` or `season_iterations` for smoother estimates.
