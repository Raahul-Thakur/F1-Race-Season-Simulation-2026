import argparse
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def plot_championship_probs(csv_path: str, outdir: str) -> str:
    df = pd.read_csv(csv_path)
    df = df.sort_values("championship_prob", ascending=True)

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(10, 6))
    plt.barh(df["driver_id"], df["championship_prob"], color="#10b981")
    plt.xlabel("Championship Probability")
    plt.ylabel("Driver")
    plt.title("Championship Probabilities")

    os.makedirs(outdir, exist_ok=True)
    out_path = os.path.join(outdir, "championship_probs.png")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Plot championship probabilities")
    parser.add_argument("--csv", default="outputs/championship_probs.csv")
    parser.add_argument("--outdir", default="outputs/figures")
    args = parser.parse_args()

    out_path = plot_championship_probs(args.csv, args.outdir)
    print(f"Plot written to: {out_path}")


if __name__ == "__main__":
    main()
