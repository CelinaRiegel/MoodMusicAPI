# Global Data Dashboard

Dieses Projekt sammelt Daten aus öffentlichen APIs mit Apache Airflow und visualisiert sie in einem Dashboard.


## Group members

Jan Merz <br>
Celina Riegel <br>
Jasmin Steidl <br>

## Status

Work in Progress

## C4 Diagramme
### Context Diagramm
![Context Diagramm](diagramms/context_diagram.png)
### Container Diagramm
![Container Diagramm](diagramms/container_diagram.png)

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

## API Keys

OPENWEATHER_API_KEY = fd930b7acf1d0794f92ac54c5f6a1605 <br>
GEMINI_API_KEY = AIzaSyCi7fGIwdKxRSTHT3WPX0kyk7T0laY7g1c <br>
WEATHER_CITY=Berlin <br>
YOUTUBE_API_KEY=AIzaSyApxO3tIGxVlfirNkrdEJ_P_VCwoBMYXXE <br>


## Start

```bash
docker compose up -d
airflow users  create --role Admin --username admin --email admin --firstname admin --lastname admin --password admin

