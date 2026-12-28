# gdb/service/account_service.py
from typing import Dict, List, Optional
from gdb.domain.iaccount import IAccount
from gdb.domain.account_factory import AccountFactory
from gdb.domain.transaction import Transaction
from gdb.service.transfer_service import TransferService
from gdb.logging.transaction_logger import TransactionLogger
from gdb.command.deposit_command import DepositCommand
from gdb.command.withdraw_command import WithdrawCommand
from gdb.command.transfer_command import TransferCommand
from gdb.exceptions.account_exception import AccountException
from gdb.exceptions.inactive_account_exception import InactiveAccountException
from gdb.exceptions.insufficient_balance_exception import InsufficientBalanceException
from gdb.exceptions.invalid_pin_exception import InvalidPinException

class AccountService:
    """Service facade providing high-level bank operations, account lifecycle, and transactions."""

    # ============================================================
    # 📝 STEP 1: Constructor & Fields
    #
    # INSTRUCTIONS:
    #   1. self._accounts: Dict[int, IAccount] -- an empty registry of accounts keyed by account number.
    #   2. self._logger -- the TransactionLogger passed in.
    #   3. self._transfer_service -- a new TransferService().
    #   4. self._next_account_number -- the next number to hand out, starting at 1001.
    # ============================================================
    # TODO: create the account registry, keep the logger, create the transfer service and set the first account number
    def __init__(self, logger: TransactionLogger) -> None:
        self._accounts : Dict[int, IAccount] = {}
        self._logger = logger
        self._transfer_service = TransferService()
        self._next_account_number = 1001
        
    # ============================================================
    # 📝 STEP 2: Implement open_account()
    # ============================================================
    # TODO: create account via AccountFactory, store in dict, increment next_account_number, return account
    def open_account(self, account_type: str, name: str, age: int, initial_balance: float, tenure_years: int = 0) -> IAccount:
        acc_no = self._next_account_number
        acc= AccountFactory.create_account(account_type, acc_no, name, age, initial_balance, tenure_years)
        self._accounts[acc_no] = acc
        self._next_account_number += 1
        return acc
        
    # ============================================================
    # 📝 STEP 3: Implement get_account()
    #
    # INSTRUCTIONS:
    #   Return the account stored under account_number (convert it to int first), or None if there is none.
    #
    # HINT: dict.get() returns None for a missing key.
    # ============================================================
    # TODO: return account from dict or None
    def get_account(self, account_number: int) -> Optional[IAccount]:
        return self._accounts.get(int(account_number), None)

        
    # ============================================================
    # 📝 STEP 4: Implement deposit()
    # ============================================================
    # TODO: execute DepositCommand, log transaction, return transaction
    def deposit(self, account_number: int, amount: float) -> Transaction:
        acc = self.get_account(account_number)
        if acc is None:
            raise AccountException(f"Account #{account_number} not found")
        cmd = DepositCommand(acc, amount)
        cmd.execute()

        txn = cmd.get_transaction()
        if txn is not None:
            self._logger.log(txn)

        return txn
    
    # ============================================================
    # 📝 STEP 5: Implement withdraw()
    # ============================================================
    # TODO: execute WithdrawCommand, log transaction, return transaction
    def withdraw(self, account_number: int, amount: float, pin: int) -> Transaction:
        acc = self.get_account(account_number)
        if acc is None:
            raise AccountException(f"Account #{account_number} not found")

        cmd = WithdrawCommand(acc, amount, pin)
        cmd.execute()

        txn = cmd.get_transaction()
        if txn is not None:
            self._logger.log(txn)

        return txn


        
    # ============================================================
    # 📝 STEP 6: Implement transfer()
    # ============================================================
    # TODO: execute TransferCommand, log transaction, return transaction
    def transfer(self, from_acc_no: int, to_acc_no: int, amount: float, pin: int) -> Transaction:
        from_acc = self.get_account(from_acc_no)
        to_acc =self.get_account(to_acc_no)
        
        if from_acc is None or to_acc is None:
            raise AccountException("Source and Destination accounts are required")
        if not from_acc.is_active() or not to_acc.is_active():
            raise InactiveAccountException("Both Accounts Must be active or ")
        if not from_acc.verify_pin(pin):
            raise InvalidPinException("Incorrect Pin")
        if not from_acc.can_withdraw(amount):
            raise InsufficientBalanceException(f"Insufficient balance for transfer of Rs. {amount}")

        cmd = TransferCommand(self._transfer_service, from_acc, to_acc, amount, pin)
        cmd.execute()

        txn = cmd.get_transaction()
        if txn is not None:
            self._logger.log(txn)

        return txn
        
    # ============================================================
    # 📝 STEP 7: Implement close_account()
    # ============================================================
    # TODO: verify pin, close account
    def close_account(self, account_number: int, pin: int) -> None:
        acc= self.get_account(account_number)
        if acc is None:
            raise AccountException(f"Account #{account_number} not found")
        if not acc.verify_pin(pin):
            raise InvalidPinException("Incorrect Pin")
        acc.close_account()
        
    # ============================================================
    # 📝 STEP 8: Implement get_transaction_history()
    #
    # INSTRUCTIONS:
    #   Return every logged transaction by asking the logger (self._logger.get_transactions()).
    # ============================================================
    # TODO: return list of transactions from logger
    def get_transaction_history(self) -> List[Transaction]:
        return self._logger.get_transactions()