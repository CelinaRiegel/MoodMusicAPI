import streamlit as st
import pandas as pd

from backend.models import create_tables
from backend.queries import (
    get_weather_data,
    get_music_profile_data,
    get_youtube_data,
)

create_tables()

st.set_page_config(
    page_title="MoodMusic Dashboard",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 MoodMusic Dashboard")
st.caption("Wetterbasierte Musikempfehlungen mit Airflow, Gemini und YouTube")

# Daten laden
weather_data = get_weather_data()
music_data = get_music_profile_data()
youtube_data = get_youtube_data()

weather_df = pd.DataFrame(
    weather_data,
    columns=["id", "city", "temp", "weather", "description", "clouds", "wind", "timestamp"],
)

music_df = pd.DataFrame(
    music_data,
    columns=["id", "city", "playlist_name", "genres", "search_terms", "mood", "energy", "timestamp"],
)

youtube_df = pd.DataFrame(
    youtube_data,
    columns=["id", "city", "query", "title", "channel", "video_id", "url", "timestamp"],
)

# timestamps sauber parsen
for df in [weather_df, music_df, youtube_df]:
    if not df.empty and "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"])

# neueste Einträge
latest_weather = weather_df.sort_values("timestamp", ascending=False).iloc[0] if not weather_df.empty else None
latest_profile = music_df.sort_values("timestamp", ascending=False).iloc[0] if not music_df.empty else None

latest_videos = pd.DataFrame()
if not youtube_df.empty:
    youtube_df = youtube_df.sort_values("timestamp", ascending=False)
    if latest_weather is not None:
        latest_videos = youtube_df[youtube_df["city"] == latest_weather["city"]].head(5)
    else:
        latest_videos = youtube_df.head(5)

# KPIs
col1, col2, col3 = st.columns(3)

with col1:
    if latest_weather is not None:
        st.metric("Aktuelle Temperatur", f"{latest_weather['temp']:.1f} °C")
    else:
        st.metric("Aktuelle Temperatur", "—")

with col2:
    if latest_profile is not None:
        st.metric("Aktuelle Stimmung", latest_profile["mood"])
    else:
        st.metric("Aktuelle Stimmung", "—")

with col3:
    st.metric("Empfohlene Videos", len(latest_videos))

st.divider()

# Wetter + Musikprofil nebeneinander
left, right = st.columns([1.3, 1])

with left:
    st.subheader("Wetterverlauf")
    if not weather_df.empty:
        chart_df = weather_df.sort_values("timestamp").set_index("timestamp")
        st.line_chart(chart_df["temp"])
        st.caption(
            f"{latest_weather['city']} | {latest_weather['weather']} "
            f"({latest_weather['description']}) | "
            f"Clouds: {latest_weather['clouds']}% | Wind: {latest_weather['wind']} m/s"
        )
    else:
        st.info("Noch keine Wetterdaten vorhanden.")

with right:
    st.subheader("Aktuelles Musikprofil")
    if latest_profile is not None:
        st.markdown(f"### {latest_profile['playlist_name']}")
        st.write(f"*Mood:* {latest_profile['mood']}")
        st.write(f"*Energy:* {latest_profile['energy']}")
        st.write(f"*Genres:* {', '.join(latest_profile['genres'])}")
        st.write(f"*Search Terms:* {', '.join(latest_profile['search_terms'])}")
    else:
        st.info("Noch kein Musikprofil vorhanden.")

st.divider()

# YouTube Empfehlungen
st.subheader("YouTube Empfehlungen")

if not latest_videos.empty:
    first_video = latest_videos.iloc[0]
    st.video(f"https://www.youtube.com/watch?v={first_video['video_id']}")

    st.markdown("#### Weitere Empfehlungen")
    for _, row in latest_videos.iloc[1:].iterrows():
        st.markdown(f"- [{row['title']}]({row['url']}) – {row['channel']}")


else:
    st.info("Noch keine YouTube-Empfehlungen vorhanden.")