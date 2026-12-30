from typing import Dict
from gdb.repository.account_repository import AccountRepository
from gdb.repository.transaction_repository import TransactionRepository

class DataMigrator:
    @staticmethod
    def migrate(src_acc: AccountRepository, dest_acc: AccountRepository,
                src_txn: TransactionRepository, dest_txn: TransactionRepository) -> Dict[str, int]:
        accounts_migrated = 0
        for account in src_acc.find_all():
            dest_acc.save(account)
            accounts_migrated += 1

        transactions_migrated = 0
        for transaction in src_txn.find_all():
            dest_txn.save(transaction)
            transactions_migrated += 1

        return {
            "accounts_migrated": accounts_migrated,
            "transactions_migrated": transactions_migrated,
        }
