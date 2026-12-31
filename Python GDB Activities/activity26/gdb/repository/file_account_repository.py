import threading
import os
from typing import List, Optional
from gdb.domain.iaccount import IAccount
from gdb.repository.account_repository import AccountRepository
from gdb.file.csv_mapper import CsvMapper
from gdb.file.atomic_file_writer import AtomicFileWriter
from gdb.file.backup_manager import BackupManager

class FileAccountRepository(AccountRepository):
    def __init__(self, file_path: str = "data/accounts.csv", backup_enabled: bool = True, max_backups: int = 5):
        self.file_path = file_path
        self.backup_enabled = backup_enabled
        self.max_backups = max_backups
        self._lock = threading.RLock()

    def save(self, account: IAccount) -> None:
        # 📝 STEP 4: Save account to CSV
        with self._lock:
            accounts = self.find_all()
            accounts = [a for a in accounts if a.get_account_number() != account.get_account_number()]
            accounts.append(account)
            self._write_accounts(accounts)

    def find_by_id(self, account_number: int) -> Optional[IAccount]:
        # 📝 STEP 4: Find account by ID from CSV
        with self._lock:
            for account in self.find_all():
                if account.get_account_number() == account_number:
                    return account
            return None

    def find_all(self) -> List[IAccount]:
        # 📝 STEP 4: Retrieve all accounts from CSV
        with self._lock:
            if not os.path.exists(self.file_path):
                return []
            accounts = []
            with open(self.file_path, "r", encoding="utf-8") as f:
                next(f, None)
                for line in f:
                    account = CsvMapper.from_csv_account(line.strip())
                    if account is not None:
                        accounts.append(account)
            return accounts

    def update(self, account: IAccount) -> None:
        # 📝 STEP 4: Update account in CSV
        with self._lock:
            accounts = self.find_all()
            for index, existing in enumerate(accounts):
                if existing.get_account_number() == account.get_account_number():
                    accounts[index] = account
                    self._write_accounts(accounts)
                    return

    def delete(self, account_number: int) -> None:
        # 📝 STEP 4: Delete account from CSV
        with self._lock:
            accounts = [a for a in self.find_all() if a.get_account_number() != account_number]
            self._write_accounts(accounts)

    def exists(self, account_number: int) -> bool:
        # 📝 STEP 4: Check if account exists in CSV
        return self.find_by_id(account_number) is not None

    def next_account_number(self) -> int:
        # 📝 STEP 4: Generate next ID from CSV
        with self._lock:
            accounts = self.find_all()
            if not accounts:
                return 1001
            return max(a.get_account_number() for a in accounts) + 1

    def _write_accounts(self, accounts: List[IAccount]) -> None:
        if self.backup_enabled and os.path.exists(self.file_path):
            BackupManager.backup(self.file_path, self.max_backups)
        lines = [CsvMapper.ACCOUNT_HEADER]
        lines.extend(CsvMapper.to_csv_account(account) for account in accounts)
        AtomicFileWriter.write(self.file_path, lines)
