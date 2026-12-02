
import pandas as pd
from pathlib import Path

# File paths
BASE_DIR = Path(__file__).parent

INPUT_FILE = BASE_DIR / "data" / "PL_24-25.csv"

OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "epl_matches_clean.csv"


def transform_data():

    # Read raw dataset
    df = pd.read_csv(INPUT_FILE)

    print("Original dataset:", df.shape)

    # 1. Select required columns
    columns = [
        "Date", "Time",
        "HomeTeam", "AwayTeam",
        "FTHG", "FTAG", "FTR",
        "HTHG", "HTAG", "HTR",
        "Referee",
        "HS", "AS", "HST", "AST",
        "HC", "AC"
    ]

    df = df[columns].copy()

    # 2. Clean team names
    df["HomeTeam"] = df["HomeTeam"].str.strip()
    df["AwayTeam"] = df["AwayTeam"].str.strip()

    # 3. Convert date
    df["Date"] = pd.to_datetime(
        df["Date"],
        format="%d/%m/%Y",
        errors="coerce"
    )

    # 4. Convert numeric columns
    numeric_columns = [
        "FTHG", "FTAG", "HTHG", "HTAG",
        "HS", "AS", "HST", "AST", "HC", "AC"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    # 5. Remove invalid records
    required_columns = [
        "Date", "HomeTeam", "AwayTeam",
        "FTHG", "FTAG"
    ]

    df = df.dropna(subset=required_columns)

    # 6. Remove duplicate matches
    df = df.drop_duplicates(
        subset=["Date", "HomeTeam", "AwayTeam"]
    )

    # 7. Convert goal columns to integers
    for col in ["FTHG", "FTAG", "HTHG", "HTAG"]:
        df[col] = df[col].astype("Int64")

    # 8. Calculate total goals
    df["total_goals"] = df["FTHG"] + df["FTAG"]

    # 9. Calculate goal difference
    df["goal_difference"] = df["FTHG"] - df["FTAG"]

    # 10. Calculate match result
    df["match_result"] = df.apply(
        lambda row:
            "Home Win" if row["FTHG"] > row["FTAG"]
            else "Away Win" if row["FTHG"] < row["FTAG"]
            else "Draw",
        axis=1
    )

    # 11. Add season
    df["season"] = "2024-25"

    # 12. Generate match ID
    df = df.sort_values(
        ["Date", "HomeTeam", "AwayTeam"]
    ).reset_index(drop=True)

    df.insert(0, "match_id", range(1, len(df) + 1))

    # 13. Save transformed dataset
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print("Transformation completed!")
    print("Final dataset:", df.shape)
    print("Saved to:", OUTPUT_FILE)

    print(df.head())


if __name__ == "__main__":
    transform_data()
