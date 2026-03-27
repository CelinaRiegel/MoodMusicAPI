#!/usr/bin/env bash
set -euo pipefail

echo "Initializing the Airflow database..."
airflow db migrate

if [[ "${1:-}" == "webserver" ]]; then
    AIRFLOW_ADMIN_USERNAME="${AIRFLOW_ADMIN_USERNAME:-airflow}"
    AIRFLOW_ADMIN_PASSWORD="${AIRFLOW_ADMIN_PASSWORD:-airflow}"
    AIRFLOW_ADMIN_FIRSTNAME="${AIRFLOW_ADMIN_FIRSTNAME:-Airflow}"
    AIRFLOW_ADMIN_LASTNAME="${AIRFLOW_ADMIN_LASTNAME:-Admin}"
    AIRFLOW_ADMIN_EMAIL="${AIRFLOW_ADMIN_EMAIL:-admin@example.com}"

    echo "Ensuring Airflow admin user '${AIRFLOW_ADMIN_USERNAME}' exists..."
    if airflow users create \
        --role Admin \
        --username "${AIRFLOW_ADMIN_USERNAME}" \
        --firstname "${AIRFLOW_ADMIN_FIRSTNAME}" \
        --lastname "${AIRFLOW_ADMIN_LASTNAME}" \
        --email "${AIRFLOW_ADMIN_EMAIL}" \
        --password "${AIRFLOW_ADMIN_PASSWORD}"; then
        echo "Airflow admin user created."
    else
        echo "Airflow admin user already exists or could not be created; continuing startup."
    fi
fi

echo "Starting airflow $*..."
exec airflow "$@"
