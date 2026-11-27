"""
Topic: bank_account | Concept: classes | Stage: 02-intermediate
Run:   python3 02-intermediate/classes/bank_account/main.py

Multi-file lesson: Python puts this file's folder on sys.path when you run it,
so account.py and errors.py next to it import directly.

Files:
* errors.py:  BankError base class and InsufficientFunds (carries context)
* account.py: Account (properties, validation) and SavingsAccount (subclass)
* main.py:    uses them; only this file is run

Explore:
* Splitting classes into modules and importing them
* @property for a read-only balance and a validating setter
* Overriding withdraw() in the subclass and calling super()
* Polymorphism: one loop calls month_end() on both account types
* Catching your own exception type and reading its attributes
"""

from account import Account, SavingsAccount
from errors import BankError, InsufficientFunds


def main() -> None:
    print("Topic: bank account (multi-file OOP)")

    current = Account("  ann sharma ", 50)
    savings = SavingsAccount("bob", 500, rate=0.02)
    print(f"opened: {current}, {savings}")

    current.deposit(25)
    print(f"after deposit: {current.balance:.2f}")

    try:
        current.balance = 1_000_000  # type: ignore[misc]
    except AttributeError as err:
        print(f"balance is read-only -> {err}")

    for account, amount in [(current, 100), (savings, 450), (savings, 300)]:
        try:
            account.withdraw(amount)
            print(f"withdrew {amount} from #{account.number}: {account}")
        except InsufficientFunds as err:
            print(f"#{account.number} refused: {err} (short by {err.amount - err.balance:.2f})")

    for account in [current, savings]:  # same call, different behaviour
        account.month_end()
    print(f"after month end: {current}, {savings}")

    try:
        Account("   ")
    except ValueError as err:
        print(f"validation -> {err}")

    print(f"InsufficientFunds is a BankError: {issubclass(InsufficientFunds, BankError)}")


if __name__ == "__main__":
    main()
