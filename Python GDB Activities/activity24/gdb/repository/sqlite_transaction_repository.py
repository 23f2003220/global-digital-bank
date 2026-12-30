# gdb/repository/sqlite_transaction_repository.py
import sqlite3
from datetime import datetime
from typing import List
from gdb.domain.transaction import Transaction
from gdb.domain.transaction_type import TransactionType
from gdb.db.connection_provider import ConnectionProvider
from gdb.exceptions.insufficient_balance_exception import InsufficientBalanceException
from gdb.repository.transaction_repository import TransactionRepository

class SqliteTransactionRepository(TransactionRepository):
    """
    Relational SQLite implementation of TransactionRepository for ledger persistence and atomic transfers.
    """

    def __init__(self, provider: ConnectionProvider):
        self.provider = provider

    # ============================================================
    # 📝 STEP 1: Implement save(transaction)
    #
    # INSTRUCTIONS:
    #   1. Acquire connection from provider.
    #   2. Execute parameterized INSERT INTO transactions query with values.
    #   3. Commit and close connection in finally block.
    # ============================================================
    def save(self, transaction: Transaction) -> None:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO transactions (
                    transaction_id, timestamp, account_number, type, amount,
                    balance_after, status, from_account, to_account, description
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                transaction.transaction_id,
                transaction.timestamp.isoformat(),
                transaction.account_number,
                transaction.transaction_type.value,
                transaction.amount,
                transaction.balance_after,
                transaction.status,
                transaction.from_account,
                transaction.to_account,
                transaction.description,
            ))
            conn.commit()
        finally:
            conn.close()

    # ============================================================
    # 📝 STEP 2: Implement find_by_account(account_number)
    #
    # INSTRUCTIONS:
    #   1. Execute: SELECT * FROM transactions WHERE account_number = ? OR from_account = ? OR to_account = ? ORDER BY transaction_id ASC
    #   2. Map rows to Transaction domain objects and return list.
    # ============================================================
    def find_by_account(self, account_number: int) -> List[Transaction]:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM transactions
                WHERE account_number = ? OR from_account = ? OR to_account = ?
                ORDER BY transaction_id ASC
            """, (account_number, account_number, account_number))
            return [self._map_row(row) for row in cursor.fetchall()]
        finally:
            conn.close()


    # ============================================================
    # 📝 STEP 3: Implement find_all()
    #
    # INSTRUCTIONS:
    #   1. Execute: SELECT * FROM transactions ORDER BY transaction_id ASC
    #   2. Map all rows to a list of Transaction domain objects.
    # ============================================================
    def find_all(self) -> List[Transaction]:
        # TODO: Query all transactions from database
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM transactions ORDER BY transaction_id ASC")
            rows = cursor.fetchall()
            transactions = []
            for row in rows:
                transaction = self._map_row(row)
                transactions.append(transaction)
            return transactions
        finally:
            conn.close()

    def clear(self) -> None:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM transactions")
            conn.commit()
        finally:
            conn.close()

    # ============================================================
    # 📝 STEP 4: Implement transfer(from_account, to_account, amount)
    #
    # INSTRUCTIONS:
    #   1. Acquire connection and execute debit and credit updates atomically.
    #   2. Debit: UPDATE accounts SET balance = balance - ? WHERE account_number = ?
    #   3. Credit: UPDATE accounts SET balance = balance + ? WHERE account_number = ?
    #   4. Insert audit record into transactions table.
    #   5. Call conn.commit(). In case of error, call conn.rollback() and re-raise.
    # ============================================================
    def transfer(self, from_account_number: int, to_account_number: int, amount: float) -> None:
        conn = self.provider.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT balance FROM accounts WHERE account_number = ?",
                (from_account_number,),
            )
            source_row = cursor.fetchone()
            if source_row is None:
                raise sqlite3.IntegrityError(
                    f"Source account not found: {from_account_number}"
                )
            source_balance = source_row["balance"]
            if source_balance < amount:
                raise InsufficientBalanceException(
                    f"Insufficient balance for transfer of Rs. {amount}"
                )

            cursor.execute(
                "UPDATE accounts SET balance = balance - ? WHERE account_number = ?",
                (amount, from_account_number),
            )
            if cursor.rowcount != 1:
                raise sqlite3.IntegrityError(
                    f"Source account not found: {from_account_number}"
                )

            cursor.execute(
                "UPDATE accounts SET balance = balance + ? WHERE account_number = ?",
                (amount, to_account_number),
            )
            if cursor.rowcount != 1:
                raise sqlite3.IntegrityError(
                    f"Destination account not found: {to_account_number}"
                )

            cursor.execute("""
                INSERT INTO transactions (
                    transaction_id, timestamp, account_number, type, amount,
                    balance_after, status, from_account, to_account, description
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                Transaction.generate_id(),
                datetime.now().isoformat(),
                from_account_number,
                TransactionType.TRANSFER.value,
                amount,
                source_balance - amount,
                "SUCCESS",
                from_account_number,
                to_account_number,
                f"Transfer to Account #{to_account_number}",
            ))
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _map_row(self, row) -> Transaction:
        timestamp = row["timestamp"]
        if isinstance(timestamp, str):
            timestamp = datetime.fromisoformat(timestamp)

        transaction_type = row["type"]
        if isinstance(transaction_type, str):
            try:
                transaction_type = TransactionType(transaction_type)
            except ValueError:
                transaction_type = TransactionType[transaction_type]

        return Transaction(
            transaction_id=row["transaction_id"],
            timestamp=timestamp,
            account_number=row["account_number"],
            transaction_type=transaction_type,
            amount=row["amount"],
            balance_after=row["balance_after"],
            status=row["status"],
            description=row["description"],
            from_account=row["from_account"],
            to_account=row["to_account"],
        )