
from datetime import datetime
from pathlib import Path
import subprocess
import sys

from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

PROJECT_DIR = Path("/opt/airflow/project")

RAW_FILE = PROJECT_DIR / "data" / "PL_24-25.csv"


def extract_data():
    print("Starting extraction...")

    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Raw CSV file not found: {RAW_FILE}"
        )

    print("Raw EPL dataset found!")
    print("Extraction check completed.")


def transform_data():
    print("Starting transformation...")

    script = PROJECT_DIR / "transform_epl.py"

    subprocess.run(
        [sys.executable, str(script)],
        check=True
    )

    print("Transformation completed successfully!")


def load_data():
    print("Starting MySQL loading...")

    script = PROJECT_DIR / "load_mysql.py"

    subprocess.run(
        [sys.executable, str(script)],
        check=True
    )

    print("MySQL loading completed successfully!")


with DAG(
    dag_id="epl_etl_pipeline",
    start_date=datetime(2024, 8, 1),
    schedule=None,
    catchup=False,
    tags=["EPL", "ETL"]
) as dag:

    extract = PythonOperator(
        task_id="extract",
        python_callable=extract_data
    )

    transform = PythonOperator(
        task_id="transform",
        python_callable=transform_data
    )

    load = PythonOperator(
        task_id="load",
        python_callable=load_data
    )

    extract >> transform >> load
