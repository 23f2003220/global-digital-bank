import sqlite3
from typing import Optional
from gdb.db.connection_provider import ConnectionProvider
import threading

class SqliteConnectionProvider(ConnectionProvider):
    def __init__(self, db_path: str = "gdb_bank.db"):
        self.db_path = db_path
        self._closed = False

    def get_connection(self) -> sqlite3.Connection:
        # 📝 STEP 1: Connect to sqlite database and set row_factory to sqlite3.Row
        conn = sqlite3.connect(self.db_path, timeout=30.0, check_same_thread=False)
        conn.row_factory = sqlite3.Row
            
        return conn

    def close(self) -> None:
        self._closed = True
