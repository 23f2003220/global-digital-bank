# gdb/repository/sqlite_account_repository.py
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
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            age = getattr(account, "_age", 25)
            pin = getattr(account, "_pin", None) or 0
            opening_date = account.get_opening_date() if account.get_opening_date() else "2026-12-28"
            status = "Active" if account.is_active() else "Inactive"
            cursor.execute("""
                            INSERT INTO accounts(
                            account_number, account_holder_name, age, balance, account_type,
                            status, pin, opening_date, overdraft_used, interest_earned)
                            VALUES (?,?,?,?,?,?,?,?,?,?)""", (
                                account.get_account_number(),
                                account.get_account_holder_name(),
                                age,
                                account.get_balance(),
                                account.get_account_type(),
                                status,
                                pin,
                                account.get_opening_date(),
                                0.0,
                                0.0,
                            ))
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    # ============================================================
    # 📝 STEP 2: Implement find_by_id(account_number)
    #
    # INSTRUCTIONS:
    #   1. Acquire connection and execute SELECT * FROM accounts WHERE account_number = ?
    #   2. Fetch row and map using self._map_row(row).
    #   3. Return mapped IAccount or None if not found. Close connection in finally.
    # ============================================================
    def find_by_id(self, account_number: int) -> Optional[IAccount]:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM accounts WHERE account_number = ?",
                (account_number,),
            )
            row = cursor.fetchone()
            if row:
                return self._map_row(row)
            return None
        finally:
            conn.close()

    # ============================================================
    # 📝 STEP 3: Implement find_all()
    #
    # INSTRUCTIONS:
    #   1. Acquire connection and execute SELECT * FROM accounts.
    #   2. Map all rows to a list of IAccount.
    #   3. Close connection in finally block.
    # ============================================================
    def find_all(self) -> List[IAccount]:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM accounts")
            rows = cursor.fetchall()
            accounts = []

            for row in rows:
                account= self._map_row(row)
                accounts.append(account)
            return accounts
        
        finally:
            conn.close()

    # ============================================================
    # 📝 STEP 4: Implement update(account)
    #
    # INSTRUCTIONS:
    #   1. Acquire connection from provider.
    #   2. Execute parameterized UPDATE accounts SET balance=?, status=? WHERE account_number=?
    #   3. Commit transaction and close connection in finally block.
    # ============================================================
    def update(self, account: IAccount) -> None:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            status = "Active" if account.is_active() else "Inactive"
            cursor.execute(
                "UPDATE accounts SET balance = ?, status = ? WHERE account_number = ?",
                (account.get_balance(), status, account.get_account_number()),
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    # ============================================================
    # 📝 STEP 5: Implement delete(account_number)
    #
    # INSTRUCTIONS:
    #   1. Acquire connection from provider.
    #   2. Execute parameterized DELETE FROM accounts WHERE account_number = ?
    #   3. Commit transaction and close connection in finally block.
    # ============================================================
    def delete(self, account_number: int) -> None:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM accounts WHERE account_number = ?",
                (account_number,),
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    # ============================================================
    # 📝 STEP 6: Implement exists(account_number)
    #
    # INSTRUCTIONS:
    #   1. Execute SELECT 1 FROM accounts WHERE account_number = ?
    #   2. Return True if cursor.fetchone() is not None, else False.
    # ============================================================
    def exists(self, account_number: int) -> bool:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT 1 FROM accounts WHERE account_number = ?",
                (account_number,),
            )
            return cursor.fetchone() is not None
        finally:
            conn.close()

    # ============================================================
    # 📝 STEP 7: Implement next_account_number()
    #
    # INSTRUCTIONS:
    #   1. Execute SELECT COALESCE(MAX(account_number), 1000) + 1 FROM accounts
    #   2. Return integer result.
    # ============================================================
    def next_account_number(self) -> int:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT COALESCE(MAX(account_number), 1000) + 1 FROM accounts"
            )
            result = cursor.fetchone()
            return int(result[0])
        finally:
            conn.close()

    def _map_row(self, row) -> IAccount:
        acc_type = str(row["account_type"]).upper()
        acc_no = row["account_number"]
        name = row["account_holder_name"]
        age = max(18, int(row["age"]))
        balance = row["balance"]
        pin = row["pin"]
        status = row["status"]
        acc = AccountFactory.create_account(
            acc_type, acc_no, name,
            max(18,age), balance
        )

        if pin:
            acc.set_pin(int(pin))
        if str(status).lower() == "inactive":
            acc.close_account()
        acc._opening_date = row["opening_date"]
        return acc
