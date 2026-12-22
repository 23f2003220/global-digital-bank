# gdb/tests/test_interface_factory.py
from gdb.domain.account_factory import AccountFactory

def main():
    print("=== Activity 12: Factory-Driven System Suite ===")

    # TODO (Step 1): Create one account of each type ONLY through AccountFactory.create_account():
    #   "SAVINGS", "CURRENT", "SALARY" and "FIXEDDEPOSIT"
    #   (arguments: account_type, account_number, name, age, balance, status, pin).
    sa=AccountFactory.create_account("SAVINGS", "S001", "Alice", 30, 5000.0, "Active", "1234")
    ca=AccountFactory.create_account("CURRENT", "C001", "Bob", 40, 10000.0, "Active", "5678")
    sal=AccountFactory.create_account("SALARY", "SA001", "Charlie", 25, 0.0, "Active", "9012")
    fd=AccountFactory.create_account("FIXEDDEPOSIT", "FD001", "Diana", 35, 20000.0, "Active", "3456")


    # TODO (Step 2): Using only IAccount members (no concrete class names), assert that each account
    #   balance and get_account_type() match what you created, then exercise deposit()/withdraw().
    assert sa.balance== 5000.0
    assert ca.balance== 10000.0
    assert sal.balance== 0.0
    assert fd.balance== 20000.0
    for account in [sa, ca, sal, fd]:
        print(f"Account Type: {account.get_account_type()}, Balance: {account.balance}")
        account.deposit(1000.0)
        print(f"After deposit, Balance: {account.balance}")
        account.withdraw(500.0)
        print(f"After withdrawal, Balance: {account.balance}")
    print("Factory-driven architecture successfully verified.")

if __name__ == "__main__":
    main()
