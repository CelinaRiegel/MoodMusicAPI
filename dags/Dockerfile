FROM apache/airflow:2.8.1-python3.11

COPY requirements.txt /tmp/requirements.txt

# Install as airflow user directly
USER airflow
RUN pip install --no-cache-dir -r /tmp/requirements.txt
