
from pathlib import Path
import pandas as pd


def load_dataset(file_path: Path) -> pd.DataFrame:
    """
    Load customer reviews from a CSV file.
    """

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("The dataset is empty.")

    print("\nDataset loaded successfully!")
    print(f"Total records: {df.shape[0]}")
    print(f"Total columns: {df.shape[1]}")

    return df


def display_dataset_overview(df: pd.DataFrame) -> None:
    """
    Display an overview of the customer review dataset.
    """

    print("\n========== DATASET OVERVIEW ==========")

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst five records:")
    print(df.head())

    print("\nDataset information:")
    df.info()

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nRating distribution:")
    print(df["stars"].value_counts().sort_index())

    print("\nDuplicate records:")
    print(df.duplicated().sum())
