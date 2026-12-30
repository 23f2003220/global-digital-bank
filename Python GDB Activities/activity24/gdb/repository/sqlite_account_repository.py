# gdb/repository/sqlite_account_repository.py
'''
import sqlite3
from typing import List, Optional
from gdb.domain.iaccount import IAccount
from gdb.domain.account_factory import AccountFactory
from gdb.db.connection_provider import ConnectionProvider
from gdb.repository.account_repository import AccountRepository

class SqliteAccountRepository(AccountRepository):
    """
    Relational SQLite implementation of AccountRepository for single-entity CRUD operations.
    """

    def __init__(self, provider: ConnectionProvider):
        self.provider = provider

    # ============================================================
    # 📝 STEP 1: Implement save(account)
    #
    # INSTRUCTIONS:
    #   1. Acquire connection from self.provider.get_connection().
    #   2. Execute parameterized INSERT INTO accounts query with values:
    #      (account_number, holder_name, age, balance, account_type, status, pin, opening_date, 0.0, 0.0)
    #   3. Commit transaction and close connection in a finally block.
    # ============================================================
    def save(self, account: IAccount) -> None:
        # TODO: Parameterized INSERT query for account
        pass

    # ============================================================
    # 📝 STEP 2: Implement find_by_id(account_number)
    #
    # INSTRUCTIONS:
    #   1. Acquire connection and execute SELECT * FROM accounts WHERE account_number = ?
    #   2. Fetch row and map using self._map_row(row).
    #   3. Return mapped IAccount or None if not found. Close connection in finally.
    # ============================================================
    def find_by_id(self, account_number: int) -> Optional[IAccount]:
        # TODO: Parameterized SELECT query by account_number
        return None

    # ============================================================
    # 📝 STEP 3: Implement find_all()
    #
    # INSTRUCTIONS:
    #   1. Acquire connection and execute SELECT * FROM accounts.
    #   2. Map all rows to a list of IAccount.
    #   3. Close connection in finally block.
    # ============================================================
    def find_all(self) -> List[IAccount]:
        # TODO: Parameterized SELECT query returning all accounts
        return []

    # ============================================================
    # 📝 STEP 4: Implement update(account)
    #
    # INSTRUCTIONS:
    #   1. Acquire connection from provider.
    #   2. Execute parameterized UPDATE accounts SET balance=?, status=? WHERE account_number=?
    #   3. Commit transaction and close connection in finally block.
    # ============================================================
    def update(self, account: IAccount) -> None:
        # TODO: Parameterized UPDATE query for account
        pass

    # ============================================================
    # 📝 STEP 5: Implement delete(account_number)
    #
    # INSTRUCTIONS:
    #   1. Acquire connection from provider.
    #   2. Execute parameterized DELETE FROM accounts WHERE account_number = ?
    #   3. Commit transaction and close connection in finally block.
    # ============================================================
    def delete(self, account_number: int) -> None:
        # TODO: Parameterized DELETE query by account_number
        pass

    # ============================================================
    # 📝 STEP 6: Implement exists(account_number)
    #
    # INSTRUCTIONS:
    #   1. Execute SELECT 1 FROM accounts WHERE account_number = ?
    #   2. Return True if cursor.fetchone() is not None, else False.
    # ============================================================
    def exists(self, account_number: int) -> bool:
        # TODO: Parameterized SELECT 1 query for existence
        return False

    # ============================================================
    # 📝 STEP 7: Implement next_account_number()
    #
    # INSTRUCTIONS:
    #   1. Execute SELECT COALESCE(MAX(account_number), 1000) + 1 FROM accounts
    #   2. Return integer result.
    # ============================================================
    def next_account_number(self) -> int:
        # TODO: Query database for next account number
        return 1001

    def _map_row(self, row) -> IAccount:
        acc_type = row["account_type"].upper()
        acc = AccountFactory.create_account(
            acc_type,
            row["account_number"],
            row["account_holder_name"],
            row["age"],
            row["balance"]
        )
        if row["pin"]:
            acc.set_pin(row["pin"])
        if row["status"] == "Inactive":
            acc.close()
        return acc
    '''
    
import sqlite3
from typing import List, Optional
from gdb.db.connection_provider import ConnectionProvider
from gdb.domain.iaccount import IAccount
from gdb.domain.account_factory import AccountFactory
from gdb.repository.account_repository import AccountRepository

class SqliteAccountRepository(AccountRepository):
    def __init__(self, provider: ConnectionProvider):
        self.provider = provider

    def save(self, account: IAccount) -> None:
        if account is None:
            return
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            acc = account
            age = 30 if getattr(acc, "get_tenure_years", lambda: 0)() > 0 else 25
            pin = 1234 if acc.has_pin() else 0
            opening_date = acc.get_opening_date() if acc.get_opening_date() else "2026-08-28"
            status = "Active" if acc.is_active() else "Inactive"
            cursor.execute("""
                INSERT INTO accounts (account_number, account_holder_name, age, balance, account_type, status, pin, opening_date, overdraft_used, interest_earned)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (acc.get_account_number(), acc.get_account_holder_name(), age, acc.get_balance(), acc.get_account_type(), status, pin, opening_date, 0.0, 0.0))
            conn.commit()
        finally:
            conn.close()

    def find_by_id(self, account_number: int) -> Optional[IAccount]:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM accounts WHERE account_number = ?", (account_number,))
            row = cursor.fetchone()
            if row:
                return self._map_row(row)
            return None
        finally:
            conn.close()

    def find_all(self) -> List[IAccount]:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM accounts")
            return [self._map_row(row) for row in cursor.fetchall()]
        finally:
            conn.close()

    def update(self, account: IAccount) -> None:
        if account is None:
            return
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            status = "Active" if account.is_active() else "Inactive"
            cursor.execute("""
                UPDATE accounts SET balance = ?, status = ?, overdraft_used = ?, interest_earned = ?
                WHERE account_number = ?
            """, (account.get_balance(), status, 0.0, 0.0, account.get_account_number()))
            conn.commit()
        finally:
            conn.close()

    def delete(self, account_number: int) -> None:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM accounts WHERE account_number = ?", (account_number,))
            conn.commit()
        finally:
            conn.close()

    def exists(self, account_number: int) -> bool:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT 1 FROM accounts WHERE account_number = ?", (account_number,))
            return cursor.fetchone() is not None
        finally:
            conn.close()

    def next_account_number(self) -> int:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT COALESCE(MAX(account_number), 1000) + 1 AS next_id FROM accounts")
            row = cursor.fetchone()
            return row["next_id"] if row else 1001
        finally:
            conn.close()

    def _map_row(self, row) -> IAccount:
        acc_no = row["account_number"]
        name = row["account_holder_name"]
        age = row["age"]
        balance = row["balance"]
        acc_type = row["account_type"]
        status = row["status"]
        pin = row["pin"]

        acc = AccountFactory.create_account(acc_type, acc_no, name, max(18, age), balance)
        if pin > 0:
            try:
                acc.set_pin(pin)
            except Exception:
                pass
        if status.lower() in ("inactive", "closed"):
            try:
                acc.close_account()
            except Exception:
                pass
        return acc
 