from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import requests
import json
import os
import sys
from pathlib import Path
from google import genai
#from dotenv import load_dotenv
#load_dotenv()#run this globally somewhere?

# Ensure Airflow can import sibling package `backend` when DAG is parsed.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from backend.queries import insert_weather, insert_music_profile


def _extract_json_response(raw_text: str) -> dict:
    text = raw_text.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.startswith("json"):
            text = text[4:]
        text = text.strip()
    return json.loads(text)


def fetch_weather_and_store(**context):
    city = "Berlin"
    weather_api_key = os.getenv("OPENWEATHER_API_KEY")
    if not weather_api_key:
        raise ValueError("OPENWEATHER_API_KEY is not set")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_api_key}&units=metric"
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    data = r.json()

    weather_data = {
        "city": city,
        "temp": data["main"]["temp"],
        "weather": data["weather"][0]["main"],
        "description": data["weather"][0]["description"],
        "clouds": data["clouds"]["all"],
        "wind": data["wind"]["speed"],
    }

    insert_weather(
        weather_data["city"],
        weather_data["temp"],
        weather_data["weather"],
        weather_data["description"],
        weather_data["clouds"],
        weather_data["wind"],
    )

    context["ti"].xcom_push(key="weather_data", value=weather_data)


def fetch_music_profile_and_store(**context):
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    if not gemini_api_key:
        raise ValueError("GEMINI_API_KEY is not set")

    weather_data = context["ti"].xcom_pull(task_ids="weather", key="weather_data")
    if not weather_data:
        raise ValueError("Missing weather_data from XCom")

    client = genai.Client(api_key=gemini_api_key)
    prompt = f"""
Erstelle auf Basis dieser Wetterdaten ein Musikprofil.

Wetterdaten:
{json.dumps(weather_data, ensure_ascii=False)}

Gib NUR gültiges JSON zurück.
Keine Markdown-Codeblöcke.
Kein zusätzlicher Text.

Format:
{{
  "playlist_name": "string",
  "genres": ["string"],
  "search_terms": ["string"],
  "mood": "string",
  "energy": "string"
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    raw_text = response.text.strip()

    print("RAW GEMINI RESPONSE:")
    print(raw_text)

    if "```" in raw_text:
        raw_text = raw_text.replace("```json", "").replace("```", "").strip()

    start = raw_text.find("{")
    end = raw_text.rfind("}")

    if start == -1 or end == -1:
        raise ValueError(f"Kein JSON-Objekt gefunden. Antwort war:\n{raw_text}")

    json_text = raw_text[start:end + 1]
    profile = _extract_json_response(json_text)
    insert_music_profile(
        weather_data["city"],
        profile["playlist_name"],
        profile["genres"],
        profile["search_terms"],
        profile["mood"],
        profile["energy"],
    )


def fetch_country():
    r = requests.get("https://restcountries.com/v3.1/all")
    print(r.json())

with DAG(
    dag_id="api_pipeline",
    start_date=datetime(2024,1,1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    weather = PythonOperator(
        task_id="weather",
        python_callable=fetch_weather_and_store
    )

    music_profile = PythonOperator(
        task_id="music_profile",
        python_callable=fetch_music_profile_and_store
    )

    country = PythonOperator(
        task_id="countries",
        python_callable=fetch_country
    )

    weather >> music_profile >> country