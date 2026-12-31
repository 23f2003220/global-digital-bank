import threading

from gdb.service.account_service import AccountService
from gdb.domain.iaccount import IAccount
from gdb.domain.transaction import Transaction

class ThreadSafeAccountService(AccountService):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 📝 STEP 2: Initialize RLock for synchronization
        self._sync_lock = threading.RLock()


    def open_account(self, *args, **kwargs) -> IAccount:
        with self._sync_lock:
            return super().open_account(*args, **kwargs)

    def deposit(self, *args, **kwargs) -> Transaction:
        # 📝 STEP 2: Synchronize deposit under lock
        with self._sync_lock:
            return super().deposit(*args, **kwargs)

    def withdraw(self, *args, **kwargs) -> Transaction:
        # 📝 STEP 2: Synchronize withdraw under lock
        with self._sync_lock: 
            return super().withdraw(*args, **kwargs)

    def transfer(self, from_account_number: int, to_account_number: int, amount: float, pin: int):
        # 📝 STEP 2: Synchronize transfer under lock
        with self._sync_lock:
            return super().transfer(from_account_number, to_account_number, amount, pin)

    def close_account(self, account_number: int, pin: int) -> None:
        with self._sync_lock:
            return super().close_account(account_number, pin)
