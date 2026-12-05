# Global Data Dashboard

This project collects data from public APIs using Apache Airflow and visualises them on a dashboard.

## C4 Diagramms
### Context Diagramm
![Context Diagramm](diagramms/System_Diagram.png)
### Container Diagramm
![Container Diagramm](diagramms/Container_Diagram.png)

## APIs

- Gemini
- OpenWeatherAPI
- YouTube

## Components

- Airflow Data Pipeline
- PostgreSQL Data Base
- Streamlit Dashboard
- Docker Compose Setup
- Kubernetes Deployment

## Start
The Project has *only* been tested on Unix Systems

```bash
docker compose up -d
```

On first startup, an Airflow admin user is created automatically.
Since AirFlow is set to only trigger updates hourly you may want to trigger the api pipeline manually in AirFlow.
The AirFlow dag can be reached on port 8080 and the Dashboard on port 8051

Default login:

- Username: `airflow`
- Password: `airflow`

To use custom credentials, set environment variables before starting:

```bash
export AIRFLOW_ADMIN_USERNAME=myadmin
export AIRFLOW_ADMIN_PASSWORD=change-me
export AIRFLOW_ADMIN_FIRSTNAME=My
export AIRFLOW_ADMIN_LASTNAME=Admin
export AIRFLOW_ADMIN_EMAIL=myadmin@example.com

docker compose up -d
```

Required API keys for the DAG:

```bash
export OPENWEATHER_API_KEY=your_openweather_key
export GEMINI_API_KEY=your_gemini_key
export YOUTUBE_API_KEY=your_youtube_key

docker compose up -d
```

## Devcontainer Configuration

The configuration is handled through the `Dockerfile` files in the repository and the `docker-compose.yaml` for local development.

## Kubernetes Deployment Manifest

The project can be deployed on Kubernetes clusters. The deployment manifests are located in the [k8s/](k8s/) directory:

- [Deployment manifest](k8s/deployment.yaml) - Defines the Airflow WebServer, Scheduler, and Dashboard deployments
- [Service manifest](k8s/service.yaml) - Defines the services for external access

## Image List

- **Airflow Image**: `ghcr.io/dhbw-lecture-containerization/moodmusic:airflow`
  - Contains Apache Airflow with all DAGs and the data pipeline
  - [Dockerfile](dags/Dockerfile)
  - **Example Image**: 
![Airflow Dash](Airflow.png)

- **Dashboard Image**: `ghcr.io/dhbw-lecture-containerization/moodmusic:dashboard`
  - Contains the Streamlit dashboard application for data visualization
  - [Dockerfile](dashboard/Dockerfile)
  - **Example Image**: 
![moodApp Dash](moodApp.png)


## Tests

- **Gemini API Test**: [test_gemini_api.py](tests/test_gemini_api.py)
  - Tests the integration with the Gemini API

- **Weather API Test**: [test_weather_api.py](tests/test_weather_api.py)
  - Tests the integration with the OpenWeather API

## Tests

- **Gemini API Test**: [test_gemini_api.py](tests/test_gemini_api.py)
  - Testet die Integration mit der Gemini API

- **Weather API Test**: [test_weather_api.py](tests/test_weather_api.py)
  - Testet die Integration mit der OpenWeather API
 

