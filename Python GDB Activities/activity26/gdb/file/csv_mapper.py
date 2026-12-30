from datetime import datetime
from typing import Optional
from gdb.domain.iaccount import IAccount
from gdb.domain.transaction import Transaction
from gdb.domain.transaction_type import TransactionType
from gdb.domain.account_factory import AccountFactory

class CsvMapper:
    ACCOUNT_HEADER = "account_number,account_holder_name,age,balance,account_type,status,pin,opening_date,overdraft_used,interest_earned"
    TRANSACTION_HEADER = "transaction_id,timestamp,account_number,type,amount,balance_after,status,from_account,to_account,description"

    @staticmethod
    def to_csv_account(account: IAccount) -> str:
        # 📝 STEP 2: Serialize account to CSV
        if account is None:
            return ""
        acc_no = account.get_account_number()
        name = account.get_account_holder_name()
        age = 30
        pin = 1234 if account.has_pin() else 0
        status = "Active" if account.is_active() else "Inactive"
        balance = account.get_balance()
        opening =account.get_opening_date()
        type = account.get_account_type()

        return f"{acc_no},{name}, {age}, {pin}, {balance},{status},{opening},{type},0.0,0.0"

    @staticmethod
    def from_csv_account(line: str) -> Optional[IAccount]:
        # 📝 STEP 2: Deserialize CSV to account
        if not line:
            return None

        parts = [p.strip() for p in line.split(",")]

        acc_no = int(parts[0])
        name = parts[1]
        age = int(parts[2])
        balance = float(parts[3])
        acc_type = parts[4]
        status = parts[5]
        pin = int(parts[6])

        acc= AccountFactory.create_account(acc_type,acc_no,name,max(18,age),balance,status,pin)
        try:
            acc.set_pin(pin)
        except Exception as e:
            print(f"Error {e}")

        if status.lower() in ("inactive", "closed"):
            try:
                acc.close_account()
            except Exception as e:
                print(f"Error e")
        return acc

    @staticmethod
    def to_csv_transaction(txn: Transaction) -> str:
        # 📝 STEP 2: Serialize transaction to CSV
        if txn is None:
            return ""

        t_id = txn.get_id()
        time = txn.get_timestamp().isoformat()
        ac_no = txn.get_account_number()
        type = txn.get_type().value
        amount = txn.get_amount()
        balance_after = txn.get_balance_after()
        status = txn.get_status()
        from_acc = txn.get_from_account()
        to_acc = txn.get_to_account()
        description = txn.get_description()
        from_acc = "" if from_acc is None else from_acc
        to_acc = "" if to_acc is None else to_acc
        return f"{t_id},{time},{ac_no},{type},{amount},{balance_after},{status},{from_acc},{to_acc},{description}"
    
    @staticmethod
    def from_csv_transaction(line: str) -> Optional[Transaction]:
        # 📝 STEP 2: Deserialize CSV to transaction
        if not line:
            return None

        parts = [p.strip() for p in line.split(",", 9)]

        t_id = int(parts[0])
        time = datetime.fromisoformat(parts[1])
        ac_no = int(parts[2])
        type = TransactionType(parts[3])
        amount = float(parts[4])
        balance = float(parts[5])
        status = parts[6]
        from_acc = int(parts[7]) if parts[7] else None
        to_acc = int(parts[8]) if parts[8] else None
        description = parts[9]

        try:
            txn = Transaction(
                t_id,
                time,
                ac_no,
                type,
                amount,
                balance,
                status,
                description,
                from_acc,
                to_acc,
            )
        except Exception as e:
            print(f"Error {e}")
            return None
        return txn
        