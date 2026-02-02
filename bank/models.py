import logging


# Define custom exceptions for our banking app
class WithdrawalError(Exception):
    pass


class BankAccount:
    """
    Base class for all bank accounts.
    Demonstrates encapsulation and property-based validation.
    """

    def __init__(self, account_type, balance=0.0):
        self.account_type = account_type
        # Internal attribute (Encapsulation)
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self._balance = balance

    @property
    def balance(self):
        """Read-only property for balance."""
        return self._balance

    def deposit(self, amount):
        """Increases balance and logs the transaction."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        logging.info(f"Deposited ${amount:.2f}. New Balance: ${self._balance:.2f}")

    def withdraw(self, amount):
        """Decreases balance with safety checks."""
        if amount > self._balance:
            raise WithdrawalError("Insufficient funds for this withdrawal.")
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        self._balance -= amount
        logging.info(f"Withdrew ${amount:.2f}. New Balance: ${self._balance:.2f}")

    def __str__(self):
        """User-friendly string representation."""
        return f"{self.account_type} Account | Balance: ${self._balance:,.2f}"


class Customer:
    """
    Entity representing a bank customer.
    """

    def __init__(self, first_name, last_name, address):
        self.first_name = first_name
        self.last_name = last_name
        self.address = address
        self.accounts = []  # List to hold BankAccount objects

    def add_account(self, account):
        """Links a BankAccount object to this customer."""
        if isinstance(account, BankAccount):
            self.accounts.append(account)
            logging.info(f"Added {account.account_type} to customer {self.last_name}")
        else:
            raise TypeError("Can only add objects of type BankAccount")

    def get_total_balance(self):
        """Calculates balance across all linked accounts."""
        return sum(acc.balance for acc in self.accounts)

    def __str__(self):
        return f"Customer: {self.first_name} {self.last_name} | Accounts: {len(self.accounts)}"
