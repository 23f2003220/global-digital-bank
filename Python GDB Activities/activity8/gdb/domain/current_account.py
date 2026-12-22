# gdb/domain/current_account.py
# ACTIVITY 8: Fill the Activity 7 TODOs with your completed Activity 7 code, then complete the Activity 8 TODOs.
from gdb.domain.account import Account
from gdb.exceptions import (
    AccountException,
    InactiveAccountException,
    InvalidAmountException,
    InsufficientBalanceException
)

# TODO (Activity 7): Make CurrentAccount inherit from Account.
class CurrentAccount(Account):
    """Current Account allowing overdraft up to overdraft_limit."""
    def __init__(self, account_number: str, name: str, age: int, balance: float, status: str = "Active", pin: str = "0000", overdraft_limit: float = 10000.0) -> None:
        # TODO (Activity 7): Call super().__init__(...) with account_type="Current" and store self._overdraft_limit.
        super().__init__(
            account_number,
            name,
            age,
            balance,
            account_type="Current",
            status=status,
            pin=pin
        )
        self._overdraft_limit = overdraft_limit

    def withdraw(self, amount: float) -> None:
        # TODO (Activity 8, Step 2): Override Account.withdraw() to allow an overdraft:
        #   - account not active                         -> raise InactiveAccountException
        #   - amount <= 0                                -> raise InvalidAmountException
        #   - amount > balance + self._overdraft_limit   -> raise InsufficientBalanceException
        #   - otherwise subtract amount from self._balance (the balance may go negative)
        if self._status.lower() != "active":
            raise InactiveAccountException(f"Cannot withdraw from inactive account: {self._account_number}")
        if amount<=0:
            raise InvalidAmountException(f"Withdrawal amount must be strictly positive: {amount}")
        if amount > (self._balance + self._overdraft_limit):
            raise InsufficientBalanceException(f"Withdrawal exceeds balance + overdraft limit")
        self._balance -= amount
    @property
    def overdraft_limit(self) -> float: return self._overdraft_limit
