
from datetime import datetime
import requests
import json
from google import genai

    

def get_weather_data(city: str, api_key: str) -> dict:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    data = r.json()

    return {
        "city": city,
        "temp": data["main"]["temp"],
        "weather": data["weather"][0]["main"],
        "description": data["weather"][0]["description"],
        "clouds": data["clouds"]["all"],
        "wind": data["wind"]["speed"]
    }
    
def get_music_profile(weather_data: dict, gemini_api_key: str) -> dict:
    client = genai.Client(api_key=gemini_api_key)

    prompt = f"""
Erstelle auf Basis dieser Wetterdaten ein Musikprofil.

Wetterdaten:
{json.dumps(weather_data, ensure_ascii=False)}

Gib NUR gültiges JSON in genau diesem Format zurück:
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
        contents=prompt
    )

    print("RAW GEMINI RESPONSE:")
    print(response.text)

    return json.loads(response.text)

    

if __name__ == "__main__":
    weather_api_key = "fd930b7acf1d0794f92ac54c5f6a1605"
    gemini_api_key = "AIzaSyCi7fGIwdKxRSTHT3WPX0kyk7T0laY7g1c"

    weather_data = get_weather_data("Berlin", weather_api_key)
    print(json.dumps(weather_data, indent=2, ensure_ascii=False))

    music_profile = get_music_profile(weather_data, gemini_api_key)
    print(json.dumps(music_profile, indent=2, ensure_ascii=False))