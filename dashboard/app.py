import streamlit as st
import pandas as pd

from backend.models import create_tables

create_tables()


st.title("MoodMusic Dashboard")

st.write("API Data Visualization")

from backend.queries import get_weather_data


weather_data = get_weather_data()

weather_df = pd.DataFrame(
    weather_data,
    columns=["id", "city", "temp", "weather", "description", "clouds", "wind", "timestamp"],
)

st.subheader("Temperature")

if not weather_df.empty:
    st.line_chart(weather_df.set_index("timestamp")["temp"])
    latest_weather = weather_df.iloc[0]
    st.caption(
        f"Latest: {latest_weather['city']} | {latest_weather['weather']} ({latest_weather['description']}) | "
        f"Clouds: {latest_weather['clouds']}% | Wind: {latest_weather['wind']} m/s"
    )
else:
    st.info("No weather data available yet.")

from backend.queries import get_music_profile_data

music_data = get_music_profile_data()

music_df = pd.DataFrame(
    music_data,
    columns=["id", "city", "playlist_name", "genres", "search_terms", "mood", "energy", "timestamp"],
)

st.subheader("Generated Music Profile")

if not music_df.empty:
    latest_profile = music_df.iloc[0]
    st.write(f"Playlist: {latest_profile['playlist_name']}")
    st.write(f"Mood: {latest_profile['mood']} | Energy: {latest_profile['energy']}")
    st.write(f"Genres: {', '.join(latest_profile['genres'])}")
    st.write(f"Search Terms: {', '.join(latest_profile['search_terms'])}")
else:
    st.info("No music profile data available yet.")

from backend.queries import get_country_data

country_data = get_country_data()

country_df = pd.DataFrame(country_data, columns=["id", "name", "population"])

st.subheader("Country Population")

st.bar_chart(country_df.set_index("name")["population"])

