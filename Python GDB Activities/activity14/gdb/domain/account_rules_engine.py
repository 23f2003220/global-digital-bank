# gdb/domain/account_rules_engine.py
from gdb.domain.account_rules_properties_loader import AccountRulesPropertiesLoader

class AccountRulesEngine:
    """Properties-Driven Rules Engine."""
    # TODO: Replace the hard-coded rules from Activity 13. Each getter loads the account type's
    #   properties with AccountRulesPropertiesLoader.load_rules(account_type) and returns the value
    #   for its key converted to float (0.0 when the key is missing).
    _RULES: dict = {
            "SAVINGS": {"min_balance": 1000.0, "interest_rate": 4.0, "overdraft_limit": 0.0},
            "CURRENT": {"min_balance": 5000.0, "interest_rate": 2.5, "overdraft_limit": 10000.0},
            "SALARY": {"min_balance": 2000.0, "interest_rate": 3.5, "overdraft_limit": 5000.0},
            "FIXEDDEPOSIT": {"min_balance": 10000.0, "interest_rate": 6.5, "overdraft_limit": 0.0}
        }
    
    @staticmethod
    def get_minimum_balance(account_type: str) -> float:
        # TODO: Return the "minBalance" property as a float.
        if not account_type:
            return 0.0
        t = account_type.strip().upper()
        return float(
            AccountRulesPropertiesLoader.load_rules(t).get("minBalance", 0.0)
        )
    @staticmethod
    def get_interest_rate(account_type: str) -> float:
        # TODO: Return the "interestRate" property as a float.
        if not account_type:
            return 0.0
        t = account_type.strip().upper()
        return float(
            AccountRulesPropertiesLoader.load_rules(t).get("interestRate", 0.0)
        )

    @staticmethod
    def get_overdraft_limit(account_type: str) -> float:
        # TODO: Return the "overdraftLimit" property as a float.
        if not account_type:
            return 0.0
        t = account_type.strip().upper()
        return float(
            AccountRulesPropertiesLoader.load_rules(t).get("overdraftLimit", 0.0)
        )
