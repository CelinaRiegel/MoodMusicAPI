# Global Data Dashboard

Dieses Projekt sammelt Daten aus oeffentlichen APIs mit Apache Airflow und visualisiert sie in einem Dashboard.

## Group members

Jan Merz <br>
Celina Riegel <br>
Jasmin Steidl <br>

## Status

Work in Progress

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

Default login:

- Username: `admin`
- Password: `admin`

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
