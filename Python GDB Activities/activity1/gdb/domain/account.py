# gdb/domain/account.py

class Account:
    """Pure Domain Entity representing a basic Bank Account in Global Digital Bank (GDB)."""

    def __init__(self, account_number: str, name: str, age: int, balance: float, account_type: str, status: str = "Active") -> None:
        # TODO (Step 1): Store every constructor argument in a protected instance attribute:
        #   self._account_number, self._name, self._age, self._balance, self._account_type, self._status
        self._account_number: str=account_number
        self._name:str=name
        self._age:int=age
        self._balance:float= balance
        self._account_type: str= account_type
        self._status:str =status

    def deposit(self, amount: float) -> bool:
        # TODO (Step 2): If amount > 0, add it to self._balance and return True.
        #   Otherwise (amount <= 0) return False and leave the balance unchanged.
        if amount>0:
            self._balance+=amount
            return True
        else:
            return False
        #raise NotImplementedError("TODO: implement Account.deposit()")

    def withdraw(self, amount: float) -> bool:
        # TODO (Step 3): If amount > 0 and amount <= self._balance, subtract it from self._balance and return True.
        #   Otherwise (zero, negative, or more than the balance) return False and leave the balance unchanged.
        if 0<amount<=self._balance:
            self._balance-=amount
            return True
        return False

        #raise NotImplementedError("TODO: implement Account.withdraw()")

    def display_account_info(self) -> None:
        # TODO (Step 4): Print every account detail on its own line, in this format:
        #   Account Number: ACC1001
        #   Name: Alice
        #   Age: 25
        #   Balance: Rs 5000.0
        #   Account Type: Savings
        #   Status: Active
        print(f"Account Number: {self._account_number}")
        print(f"Name: {self._name}")
        print(f"Age: {self._age}")
        print(f"Balance: Rs {self._balance}")
        print(f"Account Type: {self._account_type}")
        print(f"Status: {self._status}")


        #raise NotImplementedError("TODO: implement Account.display_account_info()")

    # Example read-only property -- follow this pattern for the remaining attributes.
    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self,name: str) -> None:
        self._name=name

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, age: int) -> None:
        self._age=age
    
    @property
    def balance(self) -> float:
        return self._balance
    
    @property
    def account_type(self) -> str:
        return self._account_type
    @property
    def status(self) -> str:
        return self._status
    @status.setter
    def status(self,status: str) -> None:
        self._status=status
    # TODO (Step 4): Add @property getters for name, age, balance, account_type and status,
    #   and @<attribute>.setter setters for name, age and status.
    #   balance and account_type stay read-only: balance must only change through deposit()/withdraw().
