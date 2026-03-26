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

from backend.queries import insert_weather, insert_music_profile, insert_youtube_result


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

    context["ti"].xcom_push(key="music_profile", value=profile)


def search_youtube(query: str, api_key: str, max_results: int = 5) -> dict:
    url = "https://www.googleapis.com/youtube/v3/search"
    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": max_results,
        "key": api_key
    }

    r = requests.get(url, params=params, timeout=20)
    #print("YOUTUBE STATUS:", r.status_code)
    #print("YOUTUBE BODY:", r.text)
    r.raise_for_status()
    return r.json()


def fetch_youtube_and_store(**context):
    youtube_api_key = "AIzaSyApxO3tIGxVlfirNkrdEJ_P_VCwoBMYXXE" #os.getenv("YOUTUBE_API_KEY")
    if not youtube_api_key:
        raise ValueError("YOUTUBE_API_KEY is not set")

    profile = context["ti"].xcom_pull(task_ids="music_profile", key="music_profile")
    if not profile:
        raise ValueError("Missing music_profile from XCom")

    weather_data = context["ti"].xcom_pull(task_ids="weather", key="weather_data")
    city = weather_data.get("city") if weather_data else "unknown"

    search_terms = profile.get("search_terms") or []
    query = " ".join(search_terms[:3]) if search_terms else profile.get("playlist_name", "music mix")

    youtube_response = search_youtube(query=query, api_key=youtube_api_key, max_results=5)
    videos = []

    for item in youtube_response.get("items", []):
        video_id = item.get("id", {}).get("videoId")
        snippet = item.get("snippet", {})
        if not video_id:
            continue

        videos.append({
            "title": snippet.get("title", ""),
            "channel": snippet.get("channelTitle", ""),
            "video_id": video_id,
            "url": f"https://www.youtube.com/watch?v={video_id}",
        })

    for video in videos:
        insert_youtube_result(
            city=city,
            query=query,
            title=video["title"],
            channel=video["channel"],
            video_id=video["video_id"],
            url=video["url"],
        )

    context["ti"].xcom_push(key="youtube_data", value=videos)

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

    youtube = PythonOperator(
        task_id="youtube",
        python_callable=fetch_youtube_and_store
    )

    weather >> music_profile >> youtube