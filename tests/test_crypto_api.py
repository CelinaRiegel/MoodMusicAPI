import requests
import os
import pytest


def test_openweather_api():
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        pytest.skip("OPENWEATHER_API_KEY is not set")

    r = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        params={"q": "Berlin", "appid": api_key, "units": "metric"},
        timeout=20,
    )
    assert r.status_code == 200