
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DATABASE_PATH = DATA_DIR / "civicsignal.db"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS opinions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            opinion_text TEXT NOT NULL,
            language TEXT,
            category TEXT,
            location TEXT,
            consent INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT (
                datetime('now', '+5 hours', '+30 minutes')
            )
        )
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_table()
    print("CivicSignal database created successfully!")
