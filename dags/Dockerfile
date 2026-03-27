FROM apache/airflow:2.8.1-python3.11

COPY requirements.txt /tmp/requirements.txt
COPY entrypoint.sh /entrypoint.sh
USER root
RUN chmod +x /entrypoint.sh

# Install as airflow user directly
USER airflow
ENTRYPOINT [ "/entrypoint.sh" ]
RUN pip install --no-cache-dir -r /tmp/requirements.txt
