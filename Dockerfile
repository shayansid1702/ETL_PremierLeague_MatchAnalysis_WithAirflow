
FROM apache/airflow:3.3.1



RUN pip install --no-cache-dir \
    pandas \
    mysql-connector-python \
    apache-airflow-providers-mysql