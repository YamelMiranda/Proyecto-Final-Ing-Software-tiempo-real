import sqlite3
from exceptions import DatabaseError


class DatabaseManager:
    def __init__(self, db_name="traffic.db"):
        self.db_name = db_name
        self.create_tables()

    def create_connection(self):
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        conn = self.create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS lecturas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sensor_id TEXT,
                vehiculos INTEGER,
                velocidad REAL,
                evento TEXT
            )
        """)

        conn.commit()
        conn.close()

    def save_reading(self, sensor_id, vehiculos, velocidad, evento):
        try:
            conn = self.create_connection()
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO lecturas(sensor_id, vehiculos, velocidad, evento) VALUES (?, ?, ?, ?)",
                (sensor_id, vehiculos, velocidad, evento)
            )

            conn.commit()
            conn.close()

        except Exception as e:
            raise DatabaseError(f"Error guardando en BD: {e}")