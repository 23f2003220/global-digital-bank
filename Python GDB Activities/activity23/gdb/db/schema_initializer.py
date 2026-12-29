import sqlite3
from gdb.db.connection_provider import ConnectionProvider

class SchemaInitializer:
    @staticmethod
    def initialize(provider: ConnectionProvider) -> None:
        # 📝 STEP 2: Execute DDL queries to create 'accounts' and 'transactions' tables
        conn = provider.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS accounts(
                            account_number INTEGER PRIMARY_KEY,
                            account_holder_name TEXT NOT NULL,
                            age INTEGER NOT NULL,
                            balance REAL NOT NULL,
                            account_type TEXT NOT NULL,
                            status TEXT NOT NULL,
                            pin INTEGER NOT NULL,
                            opening_date TEXT NOT NULL,
                            overdraft_used REAL DEFAULT 0.0,
                            interest_earned REAL DEFAULT 0.0
                            )
                        """)

        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS transactions(
                            id INTEGER PRIMARY_KEY,
                            timestamp TEXT NOT NULL,
                            account_number INTEGER NOT NULL,
                            type TEXT NOT NULL,
                            amount REAL NOT NULL,
                            balance_after REAL NOT NULL,
                            status TEXT NOT NULL,
                            remarks TEXT,
                            from_accounts INTEGER,
                            to_account INTEGER
                            )
                        """)
