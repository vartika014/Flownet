import sqlite3
import os
from datetime import datetime

class DataLogger:
    def __init__(self, db_path="data/traffic_data.db"):
        # Ensure data directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self._initialize_db()

    def _initialize_db(self):
        """Creates the table if it doesn't exist."""
        query = """
        CREATE TABLE IF NOT EXISTS traffic_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME,
            vehicle_type TEXT,
            total_count INTEGER,
            traffic_density TEXT
        )
        """
        self.cursor.execute(query)
        self.conn.commit()

    def log_traffic(self, vehicle_type, total_count, density_status):
        """Inserts a record into the database."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        query = """
        INSERT INTO traffic_logs (timestamp, vehicle_type, total_count, traffic_density)
        VALUES (?, ?, ?, ?)
        """
        self.cursor.execute(query, (timestamp, vehicle_type, total_count, density_status))
        self.conn.commit()
        # print(f"[DB] Logged: {vehicle_type} | Total: {total_count}")

    def close(self):
        self.conn.close()