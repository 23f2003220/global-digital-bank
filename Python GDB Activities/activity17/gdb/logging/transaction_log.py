# gdb/logging/transaction_log.py
import pickle
import os
from typing import List
from gdb.domain.transaction import Transaction

class TransactionLog:
    """File persistence logger for Transaction records using pickle serialization."""

    # ============================================================
    # 📝 STEP 11: Constructor & Fields
    #
    # INSTRUCTIONS:
    #   1. Store log_file (the path of the pickle file) in self._log_file.
    #   2. Start with an empty list in self._transactions.
    # ============================================================
    # TODO: store the log file path and create the in-memory transaction list
    def __init__(self, log_file: str = "transactions.log") -> None:
        self._log_file=log_file
        self._transactions:List[Transaction]=[]

    # ============================================================
    # 📝 STEP 12: Implement log_transaction(transaction)
    # ============================================================
    # TODO: append transaction and save to file
    def log_transaction(self, transaction: Transaction) -> None:
        self._transactions.append(transaction)
        self.save_to_file()

    # ============================================================
    # 📝 STEP 13: Implement save_to_file() & load_from_file()
    # ============================================================
    # TODO: serialize and deserialize transactions
    def save_to_file(self) -> None:
        with open(self._log_file,"wb") as f:
            pickle.dump(self._transactions,f)

    def load_from_file(self) -> List[Transaction]:
        if os.path.exists(self._log_file):
            try:
                with open(self._log_file,"rb") as f:
                    self._transactions=pickle.load(f)
            except (OSError, EOFError, pickle.UnpicklingError):
                self._transactions=[]
        else:
            self._transactions=[]

        return list(self._transactions)

    def get_transactions(self) -> List[Transaction]:
        return self._transactions

    # ============================================================
    # 📝 STEP 14: Implement clear()
    #
    # INSTRUCTIONS:
    #   1. Empty self._transactions.
    #   2. If the log file exists, delete it with os.remove() (ignore an OSError if the delete fails).
    # ============================================================
    # TODO: forget every transaction and delete the log file
    def clear(self) -> None:
        self._transactions.clear()
        if os.path.exists(self._log_file):
            try:
                os.remove(self._log_file)
            except OSError:
                pass
