"""Exceptions for the bank_account lesson."""


class BankError(Exception):
    """Base class for every banking error."""


class InsufficientFunds(BankError):
    def __init__(self, balance: float, amount: float) -> None:
        super().__init__(f"cannot withdraw {amount:.2f}, balance is {balance:.2f}")
        self.balance = balance
        self.amount = amount
