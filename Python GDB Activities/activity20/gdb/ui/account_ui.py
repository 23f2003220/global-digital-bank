# gdb/ui/account_ui.py
import sys
from gdb.service.account_service import AccountService
from gdb.exceptions.account_exception import AccountException

class AccountUI:
    """Interactive console interface for banking operations."""

    # ============================================================
    # 📝 STEP 1: Fields & Constructor
    #
    # INSTRUCTIONS:
    #   Store the AccountService in self._service -- every handler talks to the bank only through it.
    # ============================================================
    # TODO: keep a reference to the AccountService
    def __init__(self, service: AccountService) -> None:
        self._service = service
    # ============================================================
    # 📝 STEP 2: Implement start() (Main Menu Loop)
    #
    # INSTRUCTIONS:
    #   Loop until choice 8 (Exit) is selected:
    #   1. display_main_menu()
    #   2. choice = read_int("Enter your choice: ")
    #   3. Dispatch to handler methods
    # ============================================================
    # TODO: implement start() menu loop
    def start(self) -> None:
        while True:
            self.display_main_menu()
            choice = self.read_int("Enter your Choice:")
            try:
                if choice == 1:
                    self.handle_open_account()
                elif choice == 2:
                    self.handle_deposit()
                elif choice == 3:
                    self.handle_withdraw()
                elif choice == 4:
                    self.handle_transfer()
                elif choice == 5:
                    self.handle_close_account()
                elif choice == 6:
                    self.handle_view_account()
                elif choice == 7:
                    self.handle_view_transactions()
                elif choice == 8:
                    print("Thankyou for choosing GDB")
                    break
                else:
                    print("""****** Invalid Choice. Please Enter 1-8 *******""")
            except Exception as e:
                print(f"Error: {e}")

    # ============================================================
    # 📝 STEP 3: Implement display_main_menu()
    # ============================================================
    # TODO: print menu banner and options 1-8
    def display_main_menu(self) -> None:
        print("=" * 50)
        print("GLOBAL DIGITAL BANK(GDB) - MAIN MENU")
        print("=" * 50)
        print("""
            1. Open Account
            2. Deposit Funds
            3. Withdraw Funds
            4. Transfer Funds
            5. Close Account
            6. View Account Details
            7. View Transaction History
            8. Exit
            """
            )
        print ("=" * 50)

    # ============================================================
    # 📝 STEP 4: Implement handle_open_account()
    # ============================================================
    # TODO: prompt type, name, age, balance, pin; open account
    def handle_open_account(self) -> None:
        acc_type = self.read_string("Account Type (SAVINGS/Current/FixedDeposit/Salary: )")
        name = self.read_string("Account Holder Name: ")
        age = self.read_int("Age: ")
        initial_balance = self.read_double("Initial Balance: ")
        tenure = self.read_int("Customer Tenure in Years: (0 for new)")
        acc = self._service.open_account(acc_type, name, age, initial_balance, tenure)
        pin = self.read_int("Set 4-Digit PIN (1000-9999): ")
        acc.set_pin(pin)

        print(f" SUCCESS: Account #{acc.get_account_number()} created successfully!")
        print(acc.get_account_info())

    # ============================================================
    # 📝 STEP 5: Implement handle_deposit()
    # ============================================================
    def handle_deposit(self) -> None:
        account_number = self.read_int("Account Number: ")
        amount = self.read_double("Deposit Amount: ")
        transaction = self._service.deposit(account_number, amount)
        print(f"SUCCESS: Deposited {amount:.2f} into account #{account_number}.")

    # ============================================================
    # 📝 STEP 6: Implement handle_withdraw()
    # ============================================================
    # TODO: prompt account number, amount, pin; execute withdraw
    def handle_withdraw(self) -> None:
        pass

    # ============================================================
    # 📝 STEP 7: Implement handle_transfer()
    # ============================================================
    def handle_transfer(self) -> None:
        from_account = self.read_int("Source Account Number: ")
        to_account = self.read_int("Destination Account Number: ")
        amount = self.read_double("Transfer Amount: ")
        pin = self.read_int("PIN: ")
        self._service.transfer(from_account, to_account, amount, pin)
        print(f"SUCCESS: Transferred {amount:.2f} from account #{from_account} to account #{to_account}.")

    # ============================================================
    # 📝 STEP 8: Implement handle_close_account()
    # ============================================================
    def handle_close_account(self) -> None:
        account_number = self.read_int("Account Number: ")
        pin = self.read_int("PIN: ")
        self._service.close_account(account_number, pin)
        print(f"SUCCESS: Account #{account_number} closed.")

    # ============================================================
    # 📝 STEP 9: Implement handle_view_account()
    # ============================================================
    def handle_view_account(self) -> None:
        account_number = self.read_int("Account Number: ")
        account = self._service.get_account(account_number)
        if account is None:
            print(f"Account #{account_number} not found.")
            return
        print(account.get_account_info())

    # ============================================================
    # 📝 STEP 10: Implement handle_view_transactions()
    # ============================================================
    def handle_view_transactions(self) -> None:
        transactions = self._service.get_transaction_history()
        if not transactions:
            print("No transactions found.")
            return
        for transaction in transactions:
            print(transaction.get_receipt())

    # ============================================================
    # 📝 STEP 11-13: Robust Input Helpers (read_int, read_double, read_string)
    # ============================================================
    def read_int(self, prompt: str) -> int:
        while True:
            try:
                val= input(prompt).strip()
                return int(val)
            except ValueError:
                print("Invalid Integer. Please Try Again.")

    def read_double(self, prompt: str) -> float:
        while True:
            try:
                val= input(prompt).strip()
                return float(val)
            except ValueError:
                print("Invalid Integer. Please Try Again.")

    def read_string(self, prompt: str) -> str:
        while True:
            try:
                val= input(prompt).strip()
                if val:
                    return val
                print("Input Cannot Be Empty")
            except ValueError:
                print("Invalid Integer. Please Try Again.")
