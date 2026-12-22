# gdb/tests/test_account.py
from gdb.domain.account import Account

def main():
    print("=== Activity 2: Test Account Suite ===")

    # TODO (Step 1): Create an Account with known values, e.g.
    #   acc = Account("ACC1001", "Alice", 25, 5000.0, "Savings", "Active")
    #   and assert every property (account_number, name, age, balance, account_type, status)
    #   matches the constructor argument.
    acc = Account("ACC1001", "Alice", 25, 5000.0, "Savings", "Active")
    assert acc.account_number == "ACC1001"
    assert acc.balance == 5000.0
    print(f"Test 1: Initial account creation -> PASS [balance: {acc.balance}]")
    

    # TODO (Step 2): Deposit a positive amount -> assert it returns True and the balance grew by that amount.
    #   Then deposit a negative amount and zero -> assert each returns False and the balance is unchanged.

    #Test 2: Valide Deposit
    res =acc.deposit(1500.0)
    assert res is True and acc.balance == 6500.0
    print(f"Test 2: Valide Deposit (+1500.0) -> PASS [balance: {acc.balance}]")

    #Test 3: Invalid Deposit
    res = acc.deposit(-500.0)
    assert res is False and acc.balance == 6500.0
    print(f"Test 3: Invalid Deposit (-500.0) -> PASS [balance: {acc.balance}]")

    # TODO (Step 3): Withdraw an amount within the balance -> assert it returns True and the balance shrank.
    #   Then withdraw more than the balance -> assert it returns False and the balance is unchanged.
    
    #Test 4: Valide withdraw
    res = acc.withdraw(500.0)
    assert res is True and acc.balance == 6000.0
    print(f"Test 4: Valid Withdrawal (-500.0) -> PASS [balance: {acc.balance}]")

    #Test 5: Invalid withdraw
    res = acc.withdraw(10000.0)
    assert res is False and acc.balance == 6000.0
    print(f"Test 5: Invalid Withdrawal (-10000.0) -> PASS [balance: {acc.balance}]")


if __name__ == "__main__":
    main()
