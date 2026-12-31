import sqlite3
import queue
from gdb.db.connection_provider import ConnectionProvider

class PooledConnectionProvider(ConnectionProvider):
    def __init__(self, db_path: str = "gdb_bank.db", pool_size: int = 10):
        # 📝 STEP 1: Pre-allocate connections in queue.Queue(maxsize=pool_size)
        self.db_path = db_path
        self.pool_size = pool_size
        self._pool = queue.Queue(maxsize=pool_size)
        self._closed = False
        for _ in range(pool_size):
            conn = sqlite3.connect(db_path, check_same_thread=False, timeout=30.0)
            conn.row_factory = sqlite3.Row
            self._pool.put(conn)

    def get_connection(self, timeout: float = 5.0) -> sqlite3.Connection:
        # 📝 STEP 2: Borrow connection from pool
        if self._closed:
            raise RuntimeError("Connection pool is closed")
        try:
            return self._pool.get(timeout=timeout)
        except queue.Empty as exc:
            raise TimeoutError("Timed out waiting for a pooled database connection") from exc

    def release_connection(self, conn: sqlite3.Connection) -> None:
        # 📝 STEP 3: Return connection back to pool
        if self._closed:
            conn.close()
            return
        try:
            self._pool.put_nowait(conn)
        except queue.Full as exc:
            raise RuntimeError("Connection pool is full") from exc

    def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        while True:
            try:
                conn = self._pool.get_nowait()
            except queue.Empty:
                break
            conn.close()
