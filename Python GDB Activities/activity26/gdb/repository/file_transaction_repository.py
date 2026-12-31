import threading
import os
from datetime import datetime
from typing import List
from gdb.domain.transaction import Transaction
from gdb.repository.transaction_repository import TransactionRepository
from gdb.domain.transaction_type import TransactionType
from gdb.file.csv_mapper import CsvMapper
from gdb.file.atomic_file_writer import AtomicFileWriter
from gdb.file.backup_manager import BackupManager
from gdb.exceptions.insufficient_balance_exception import InsufficientBalanceException
from gdb.repository.file_account_repository import FileAccountRepository

class FileTransactionRepository(TransactionRepository):
    def __init__(self, file_path: str = "data/transactions.csv", backup_enabled: bool = True, max_backups: int = 5):
        self.file_path = file_path
        self.backup_enabled = backup_enabled
        self.max_backups = max_backups
        self._lock = threading.RLock()

    def save(self, transaction: Transaction) -> None:
        # 📝 STEP 5: Save transaction
        with self._lock:
            transactions = self.find_all()
            transactions.append(transaction)
            self._write_transactions(transactions)

    def find_by_account(self, account_number: int) -> List[Transaction]:
        # 📝 STEP 5: Find transactions by account
        with self._lock:
            return [t for t in self.find_all() if
                    t.get_account_number() == account_number or
                    t.get_from_account() == account_number or
                    t.get_to_account() == account_number]

    def find_all(self) -> List[Transaction]:
        # 📝 STEP 5: Retrieve all transactions
        with self._lock:
            if not os.path.exists(self.file_path):
                return []
            transactions = []
            with open(self.file_path, "r", encoding="utf-8") as f:
                next(f, None)
                for line in f:
                    transaction = CsvMapper.from_csv_transaction(line.strip())
                    if transaction is not None:
                        transactions.append(transaction)
            return transactions

    def clear(self) -> None:
        # 📝 STEP 5: Clear transactions
        with self._lock:
            self._write_transactions([])

    def transfer(self, from_account_number: int, to_account_number: int, amount: float) -> None:
        # 📝 STEP 5: Perform atomic file transfer
        with self._lock:
            account_file = os.path.join(os.path.dirname(self.file_path) or ".", "accounts.csv")
            account_repo = FileAccountRepository(account_file)
            source = account_repo.find_by_id(from_account_number)
            destination = account_repo.find_by_id(to_account_number)
            if source is None:
                raise ValueError(f"Source account not found: {from_account_number}")
            if destination is None:
                raise ValueError(f"Destination account not found: {to_account_number}")
            source_balance = source.get_balance()
            if source_balance < amount:
                raise InsufficientBalanceException(f"Insufficient balance for transfer of Rs. {amount}")
            setattr(source, "_balance", source_balance - amount)
            setattr(destination, "_balance", destination.get_balance() + amount)
            account_repo.update(source)
            account_repo.update(destination)
            transaction = Transaction(
                Transaction.generate_id(),
                datetime.now(),
                from_account_number,
                TransactionType.TRANSFER,
                amount,
                source.get_balance(),
                "SUCCESS",
                f"Transfer to Account #{to_account_number}",
                from_account_number,
                to_account_number,
            )
            self.save(transaction)

    def _write_transactions(self, transactions: List[Transaction]) -> None:
        if self.backup_enabled and os.path.exists(self.file_path):
            BackupManager.backup(self.file_path, self.max_backups)
        lines = [CsvMapper.TRANSACTION_HEADER]
        lines.extend(CsvMapper.to_csv_transaction(transaction) for transaction in transactions)
        AtomicFileWriter.write(self.file_path, lines)
