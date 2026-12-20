import pandas as pd
from pathlib import Path


def load_ipl_data(data_dir=None):

    if data_dir is None:
        data_dir = Path(__file__).resolve().parent.parent
    else:
        data_dir = Path(data_dir)

    matches_path = data_dir / "ipl_data" / "matches.csv"
    deliveries_path = data_dir / "ipl_data" / "deliveries.csv"

    if not matches_path.exists():
        raise FileNotFoundError(f"Cannot find: {matches_path}")

    if not deliveries_path.exists():
        raise FileNotFoundError(f"Cannot find: {deliveries_path}")

    # Read tab-separated datasets
    matches = pd.read_csv(matches_path, sep="\t")
    deliveries = pd.read_csv(deliveries_path, sep="\t")

    matches = matches.drop_duplicates().copy()

    if "date" in matches.columns:
        matches["date"] = pd.to_datetime(
            matches["date"],
            errors="coerce",
            dayfirst=True
        )

    return matches, deliveries