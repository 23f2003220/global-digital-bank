# gdb/tests/test_account_exceptions.py
from gdb.domain.account import Account
from gdb.exceptions import (
    AccountException,
    InvalidAmountException,
    InsufficientBalanceException,
    InactiveAccountException
)

def main():
    print("=== Activity 6: Exception Handling Suite ===")
    acc = Account("ACC001", "John", 28, 5000.0, "Savings", "Active", "1234")

    # TODO (Step 1): Invalid deposit -- call acc.deposit(-500.0) inside a try block, follow it with
    #   assert False, "Expected InvalidAmountException"
    #   and catch InvalidAmountException to print a PASS message.
    try:
        acc.deposit(-500.0)
        assert False, "Expected InvalidAmountException"
    except InvalidAmountException:
        print("PASS: InvalidAmountException raised for negative deposit")
    

    # TODO (Step 2a): Overdraft -- withdraw more than the balance and assert that
    #   InsufficientBalanceException is raised (same try / assert False / except pattern).
    try:
        acc.withdraw(6000.0)
        assert False, "Expected InsufficientBalanceException"
    except InsufficientBalanceException:
        print("PASS: InsufficientBalanceException raised for overdraft")

    # TODO (Step 2b): Inactive account -- create an Account with status "Inactive", withdraw from it
    #   and assert that InactiveAccountException is raised.
    inactive_acc = Account("ACC002", "Jane", 32, 3000.0, "Checking", "Inactive", "5678")
    try:
        inactive_acc.withdraw(1000.0)
        assert False, "Expected InactiveAccountException"
    except InactiveAccountException:
        print("PASS: InactiveAccountException raised for withdrawal from inactive account")

if __name__ == "__main__":
    main()
