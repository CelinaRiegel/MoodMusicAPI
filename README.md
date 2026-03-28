# Global Data Dashboard

Dieses Projekt sammelt Daten aus oeffentlichen APIs mit Apache Airflow und visualisiert sie in einem Dashboard.

## Group members

Jan Merz <br>
Celina Riegel <br>
Jasmin Steidl <br>

## Status

Bereit zur Bewertung

## Branch to grade
**main**

## C4 Diagramme
### Context Diagramm
![Context Diagramm](diagramms/System_Diagram.png)
### Container Diagramm
![Container Diagramm](diagramms/Container_Diagram.png)

## APIs

- Gemini
- OpenWeatherAPI
- YouTube

## Komponenten

- Airflow Data Pipeline
- PostgreSQL Datenbank
- Streamlit Dashboard
- Docker Compose Setup
- Kubernetes Deployment

## Start
The Project has *only* been tested on Unix Systems

```bash
docker compose up -d
```

On first startup, an Airflow admin user is created automatically.
Since AirFlow is set to only trigger updates daily at 0:00 you may want to trigger the api pipeline manually in AirFlow.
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

## Devcontainer Konfiguration

Die Konfiguration erfolgt über die `Dockerfile`-Dateien im Repository sowie das `docker-compose.yaml` für die lokale Entwicklung.

## Kubernetes Deployment Manifest

Das Projekt kann auf Kubernetes-Clustern bereitgestellt werden. Die Deployment-Manifeste befinden sich im [k8s/](k8s/) Verzeichnis:

- [Deployment-Manifest](k8s/deployment.yaml) - Definiert die Airflow WebServer, Scheduler und Dashboard Deployments
- [Service-Manifest](k8s/service.yaml) - Definiert die Services für den externen Zugriff

## Image Liste

- **Airflow Image**: `ghcr.io/dhbw-lecture-containerization/moodmusic:airflow`
  - Enthält Apache Airflow mit allen DAGs und der Datenpipeline
  - [Dockerfile](dags/Dockerfile)

- **Dashboard Image**: `ghcr.io/dhbw-lecture-containerization/moodmusic:dashboard`
  - Enthält die Streamlit Dashboard Anwendung zur Datenvisualisierung
  - [Dockerfile](dashboard/Dockerfile)

## Tests

- **Gemini API Test**: [test_gemini_api.py](tests/test_gemini_api.py)
  - Testet die Integration mit der Gemini API

- **Weather API Test**: [test_weather_api.py](tests/test_weather_api.py)
  - Testet die Integration mit der OpenWeather API
