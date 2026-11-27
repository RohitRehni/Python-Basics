"""Account classes for the bank_account lesson."""

from errors import InsufficientFunds


class Account:
    """A basic account. The balance can only change through methods."""

    _next_number = 1000  # class attribute shared by all accounts

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner  # goes through the property setter below
        self._balance = 0.0
        self.number = Account._next_number
        Account._next_number += 1
        if balance:
            self.deposit(balance)

    @property
    def owner(self) -> str:
        return self._owner

    @owner.setter
    def owner(self, value: str) -> None:
        if not value.strip():
            raise ValueError("owner name cannot be empty")
        self._owner = value.strip().title()

    @property
    def balance(self) -> float:  # read-only: no setter
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self._balance:
            raise InsufficientFunds(self._balance, amount)
        self._balance -= amount

    def month_end(self) -> None:
        """Hook for subclasses; a plain account does nothing."""

    def __repr__(self) -> str:
        return f"{type(self).__name__}(#{self.number}, {self.owner}, {self.balance:.2f})"


class SavingsAccount(Account):
    """Earns interest and keeps a minimum balance."""

    MIN_BALANCE = 100.0

    def __init__(self, owner: str, balance: float = 0.0, rate: float = 0.01) -> None:
        super().__init__(owner, balance)
        self.rate = rate

    def withdraw(self, amount: float) -> None:  # override with an extra rule
        if self.balance - amount < self.MIN_BALANCE:
            raise InsufficientFunds(self.balance - self.MIN_BALANCE, amount)
        super().withdraw(amount)

    def month_end(self) -> None:
        self._balance += self._balance * self.rate
