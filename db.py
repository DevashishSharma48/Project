import sqlite3

DB_NAME = "videos.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS videos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            url TEXT,
            resolution TEXT,
            file_path TEXT,
            downloaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def insert_video(title, url, resolution, file_path):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO videos (title, url, resolution, file_path) VALUES (?, ?, ?, ?)",
                   (title, url, resolution, file_path))
    conn.commit()
    conn.close()

def fetch_videos():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT title, resolution, downloaded_at FROM videos")
    rows = cursor.fetchall()
    conn.close()
    return rows