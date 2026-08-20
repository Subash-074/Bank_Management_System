from main import SavingsAccount, Bank
import pytest


def test_open_account_with_bonus():
    acc = SavingsAccount("Alice", 1001, 0.0)
    assert acc.get_balance() == 50.0


def test_deposit():
    acc = SavingsAccount("Bob", 1002, 0.0)
    acc.deposit(30.0)
    assert acc.get_balance() == 80.0


def test_withdraw():
    acc = SavingsAccount("Carol", 1003, 50.0)
    acc.withdraw(20.0)
    assert acc.get_balance() == 80.0


def test_insufficient_funds():
    acc = SavingsAccount("Dave", 1004, 0.0)
    with pytest.raises(ValueError):
        acc.withdraw(100.0)


def test_bank_operations():
    bank = Bank()
    bank.open_account("Eve", 2001, 10.0)
    bank.deposit(2001, 40.0)
    assert bank.get_balance(2001) == 100.0
    bank.withdraw(2001, 25.0)
    assert bank.get_balance(2001) == 75.0


def test_same_account_flow():
    bank = Bank()
    bank.open_account("Frank", 2002, 0.0)
    bank.deposit(2002, 100.0)
    bank.withdraw(2002, 30.0)
    assert bank.get_balance(2002) == 120.0