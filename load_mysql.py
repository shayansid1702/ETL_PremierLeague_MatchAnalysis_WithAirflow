
import pandas as pd
import mysql.connector
from pathlib import Path
import os

# Project paths
BASE_DIR = Path(__file__).parent
FILE_PATH = BASE_DIR / "data" / "processed" / "epl_matches_clean.csv"

def load_data():

    # Read transformed CSV
    df = pd.read_csv(FILE_PATH)

    # Replace missing values with None
    df = df.astype(object).where(pd.notna(df), None)

    # Connect to MySQL
    connection = mysql.connector.connect(
        host="host.docker.internal",
        user="root",
        password=os.getenv("MYSQL_PASSWORD"),
        database="epl_database",
        port=3306
    )

    cursor = connection.cursor()

    # Insert or update existing matches
    query = """
    INSERT INTO matches VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
    )
    ON DUPLICATE KEY UPDATE
        match_date = VALUES(match_date),
        match_time = VALUES(match_time),
        home_team = VALUES(home_team),
        away_team = VALUES(away_team),
        full_time_home_goals = VALUES(full_time_home_goals),
        full_time_away_goals = VALUES(full_time_away_goals),
        full_time_result = VALUES(full_time_result),
        half_time_home_goals = VALUES(half_time_home_goals),
        half_time_away_goals = VALUES(half_time_away_goals),
        half_time_result = VALUES(half_time_result),
        referee = VALUES(referee),
        home_shots = VALUES(home_shots),
        away_shots = VALUES(away_shots),
        home_shots_target = VALUES(home_shots_target),
        away_shots_target = VALUES(away_shots_target),
        home_corners = VALUES(home_corners),
        away_corners = VALUES(away_corners),
        total_goals = VALUES(total_goals),
        goal_difference = VALUES(goal_difference),
        match_result = VALUES(match_result),
        season = VALUES(season)
    """

    # Insert records
    for row in df.itertuples(index=False, name=None):
        cursor.execute(query, row)

    connection.commit()

    print("Data successfully loaded into MySQL!")
    print("Total records processed:", len(df))

    cursor.close()
    connection.close()


if __name__ == "__main__":
    load_data()
