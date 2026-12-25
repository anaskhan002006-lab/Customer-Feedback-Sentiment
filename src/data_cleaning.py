
import html
import re
import pandas as pd


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Validate and clean customer review data.
    """

    print("\n========== DATA CLEANING ==========")

    cleaned_df = df.copy()

    # Standardize column names
    cleaned_df.columns = (
        cleaned_df.columns.str.strip()
    )

    # Validate required columns
    required_columns = ["stars", "text"]

    missing_columns = [
        column for column in required_columns
        if column not in cleaned_df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    original_rows = len(cleaned_df)

    # Convert ratings to numeric
    cleaned_df["stars"] = pd.to_numeric(
        cleaned_df["stars"],
        errors="coerce"
    )

    # Remove rows with missing review text
    cleaned_df = cleaned_df.dropna(
        subset=["text"]
    ).copy()

    # Remove empty review text
    cleaned_df["text"] = cleaned_df["text"].astype(str)

    cleaned_df = cleaned_df[
        cleaned_df["text"].str.strip() != ""
    ].copy()

    # Remove invalid ratings
    cleaned_df = cleaned_df[
        cleaned_df["stars"].between(0, 5)
    ].copy()

    # Decode HTML entities and normalize text
    def preprocess_text(text):
        text = html.unescape(str(text))
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    cleaned_df["cleaned_text"] = (
        cleaned_df["text"].apply(preprocess_text)
    )

    # Remove duplicate records
    duplicates = cleaned_df.duplicated().sum()
    cleaned_df = cleaned_df.drop_duplicates().copy()

    removed_rows = original_rows - len(cleaned_df)

    print(f"Original records: {original_rows}")
    print(f"Duplicate records removed: {duplicates}")
    print(f"Records removed during cleaning: {removed_rows}")
    print(f"Records after cleaning: {len(cleaned_df)}")

    print(
        "\nMissing review texts remaining:",
        cleaned_df["cleaned_text"].isnull().sum()
    )

    return cleaned_df
