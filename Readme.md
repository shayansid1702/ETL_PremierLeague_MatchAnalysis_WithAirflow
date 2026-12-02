# EPL Football Data ETL Pipeline using Apache Airflow

## Project Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline using Python, Pandas, Apache Airflow, Docker, and MySQL. It processes English Premier League (EPL) 2024–25 football match data, cleans and transforms the raw dataset, and loads the processed data into a MySQL database.

Apache Airflow is used to orchestrate the ETL workflow by managing task dependencies, execution order, monitoring, and scheduling.

## Objectives

- Extract football match data from a raw CSV dataset.
- Clean and preprocess data using Pandas.
- Handle missing values, duplicates, and incorrect data types.
- Generate additional columns such as total goals, goal difference, match result, and season.
- Load the transformed data into a MySQL database.
- Automate and manage the ETL workflow using Apache Airflow.

## Technologies Used

- **Python** – ETL scripting and data processing.
- **Pandas** – Data cleaning and transformation.
- **Apache Airflow 3.3.1** – Workflow orchestration and task scheduling.
- **MySQL** – Storage of processed football match data.
- **Docker & Docker Compose** – Containerization and Airflow environment setup.
- **CSV** – Raw and processed data storage.

## ETL Workflow

The pipeline consists of three main tasks:

1. **Extract:** Reads and validates the raw EPL 2024–25 CSV dataset.
2. **Transform:** Cleans the data, handles missing values and duplicates, converts data types, and creates new analytical columns using Pandas.
3. **Load:** Inserts the transformed data into the MySQL database.

Airflow manages the execution order through task dependencies:

`Extract → Transform → Load`

## Key Features

- Automated ETL workflow orchestration using Apache Airflow.
- Task dependency management.
- Data cleaning and preprocessing with Pandas.
- Duplicate handling using MySQL's `ON DUPLICATE KEY UPDATE`.
- MySQL database integration.
- Docker-based Airflow environment.
- Task execution monitoring and logs through the Airflow web interface.

## Project Structure

```text
etl_project/
│
├── dags/
│   └── etl_football.py
│
├── data/
│   ├── PL_24-25.csv
│   └── processed/
│       └── epl_matches_clean.csv
│
├── logs/
├── plugins/
├── config/
│
├── transform_epl.py
├── load_mysql.py
├── Dockerfile
├── docker-compose.yaml
├── .env
└── README.md
```

## Database

- Database: `epl_database`
- Table: `matches`

The database stores match information, including teams, match scores, referee details, shots, corners, total goals, goal difference, and match results.

## How Airflow Is Used

Apache Airflow orchestrates the ETL pipeline through a Directed Acyclic Graph (DAG). It:

- Executes tasks in the correct order.
- Tracks task success and failure.
- Provides execution logs for debugging.
- Supports automatic scheduling and retries when configured.

## Learning Outcomes

Through this project, I gained practical experience in:

- Building an end-to-end ETL pipeline.
- Working with real-world structured datasets.
- Data cleaning and transformation using Pandas.
- Integrating Python with MySQL.
- Creating and managing Airflow DAGs.
- Running data engineering workflows using Docker.

## Future Improvements

- Add automatic daily scheduling.
- Implement data quality validation checks.
- Configure retries and failure notifications.
- Build a dashboard to analyze EPL match statistics.

---

**Project Type:** Data Engineering | ETL Pipeline | Workflow Orchestration