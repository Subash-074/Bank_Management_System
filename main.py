"""A simple bank management system for a small Python project."""

from abc import ABC, abstractmethod
from typing import Dict, List


class Account(ABC):
    """Base class for all bank accounts."""

    def __init__(self, owner: str, account_number: int, initial_deposit: float = 0.0) -> None:
        """Create a valid account and apply the opening bonus."""
        if not owner.strip():
            raise ValueError("Owner name cannot be empty.")
        if account_number <= 0:
            raise ValueError("Account number must be positive.")
        if initial_deposit < 0:
            raise ValueError("Initial deposit cannot be negative.")

        self._owner = owner.strip()
        self._account_number = account_number
        self._balance = initial_deposit + self._opening_bonus()

    def __eq__(self, other: object) -> bool:
        """Compare accounts by owner, account number, and balance."""
        if not isinstance(other, Account):
            return NotImplemented
        return (
            self._owner == other._owner
            and self._account_number == other._account_number
            and self._balance == other._balance
        )

    @abstractmethod
    def _opening_bonus(self) -> float:
        """Return the bonus given when the account is opened."""
        ...

    def deposit(self, amount: float) -> None:
        """Add money to the account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        """Remove money from the account if funds are available."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount

    def get_balance(self) -> float:
        """Return the current balance."""
        return self._balance

    def __str__(self) -> str:
        return f"Account({self._account_number}) {self._owner}: €{self._balance:.2f}"

    def __repr__(self) -> str:
        return f"Account(owner={self._owner!r}, balance={self._balance!r}, number={self._account_number})"


class SavingsAccount(Account):
    """Savings account with a fixed opening bonus."""

    OPENING_BONUS = 50.0

    def _opening_bonus(self) -> float:
        return self.OPENING_BONUS


class Bank:
    """Store and manage customer accounts."""

    def __init__(self) -> None:
        self._accounts: Dict[int, Account] = {}
        self._order: List[int] = []

    def open_account(self, owner: str, account_number: int, initial_deposit: float = 0.0) -> Account:
        """Create a new savings account for a user."""
        if account_number in self._accounts:
            raise ValueError(f"Account number {account_number} already exists.")

        account = SavingsAccount(owner, account_number, initial_deposit)
        self._accounts[account_number] = account
        self._order.append(account_number)
        return account

    def get_account(self, number: int) -> Account:
        """Return the account linked to a number."""
        try:
            return self._accounts[number]
        except KeyError:
            raise KeyError(f"No account with number {number}.") from None

    def deposit(self, number: int, amount: float) -> None:
        """Add money to the selected account."""
        self.get_account(number).deposit(amount)

    def withdraw(self, number: int, amount: float) -> None:
        """Remove money from the selected account."""
        self.get_account(number).withdraw(amount)

    def get_balance(self, number: int) -> float:
        """Return the selected account balance."""
        return self.get_account(number).get_balance()

    def show_accounts(self) -> None:
        """Print all accounts in creation order."""
        if not self._order:
            print("No accounts yet.")
            return

        print("\nAccounts:")
        for number in self._order:
            print(self._accounts[number])

    def __str__(self) -> str:
        return f"Bank ({len(self._accounts)} accounts)"

    def __repr__(self) -> str:
        return f"Bank(accounts={len(self._accounts)})"


def main() -> None:
    """Run the interactive bank account menu."""
    bank = Bank()

    while True:
        print("\n1. Open account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check balance")
        print("5. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                owner = input("Owner name: ")
                number = int(input("Desired account number: "))
                deposit = float(input("Initial deposit: "))
                account = bank.open_account(owner, number, deposit)
                print("Account opened successfully!")
                print(f"Your account number is: {account._account_number}")
                print(f"Balance (including €50 bonus): €{account.get_balance():.2f}")

            elif choice == "2":
                number = int(input("Account number: "))
                amount = float(input("Amount: "))
                bank.deposit(number, amount)
                print("Deposit successful.")

            elif choice == "3":
                number = int(input("Account number: "))
                amount = float(input("Amount: "))
                bank.withdraw(number, amount)
                print("Withdrawal successful.")

            elif choice == "4":
                number = int(input("Account number: "))
                print(f"Balance: €{bank.get_balance(number):.2f}")

            elif choice == "5":
                print("Goodbye.")
                break

            else:
                print("Invalid choice.")

        except (ValueError, KeyError) as error:
            print(error)


if __name__ == "__main__":
    main()