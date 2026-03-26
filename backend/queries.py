from backend.db import get_connection


def insert_weather(city, temp, weather, description, clouds, wind):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO weather (city, temp, weather, description, clouds, wind) VALUES (%s, %s, %s, %s, %s, %s)",
        (city, temp, weather, description, clouds, wind)
    )

    conn.commit()
    cur.close()
    conn.close()


def get_weather_data():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM weather ORDER BY timestamp DESC")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    return rows

def insert_music_profile(city, playlist_name, genres, search_terms, mood, energy):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO music_profiles (city, playlist_name, genres, search_terms, mood, energy) VALUES (%s, %s, %s, %s, %s, %s)",
        (city, playlist_name, genres, search_terms, mood, energy)
    )

    conn.commit()
    cur.close()
    conn.close()


def get_music_profile_data():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM music_profiles ORDER BY timestamp DESC")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    return rows

def insert_youtube_result(city, query, title, channel, video_id, url):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO youtube_results (city, query, title, channel, video_id, url) VALUES (%s, %s, %s, %s, %s, %s)",
        (city, query, title, channel, video_id, url)
    )

    conn.commit()
    cur.close()
    conn.close()


def get_youtube_data():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM youtube_results ORDER BY timestamp DESC")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    return rows