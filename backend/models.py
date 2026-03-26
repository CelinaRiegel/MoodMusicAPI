from backend.db import get_connection


def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS weather (
        id SERIAL PRIMARY KEY,
        city TEXT,
        temp FLOAT,
        weather TEXT,
        description TEXT,
        clouds INT,
        wind FLOAT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS music_profiles (
        id SERIAL PRIMARY KEY,
        city TEXT,
        playlist_name TEXT,
        genres TEXT[],
        search_terms TEXT[],
        mood TEXT,
        energy TEXT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
  
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS youtube_results (
        id SERIAL PRIMARY KEY,
        city TEXT,
        query TEXT,
        title TEXT,
        channel TEXT,
        video_id TEXT,
        url TEXT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    cur.close()
    conn.close()