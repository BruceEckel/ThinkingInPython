# test_bank_effects.py
from dataclasses import dataclass
from typing import override
import pytest
from bank import InsufficientFunds
from bank_effects import Account, withdraw
from stateless import as_type, run, supply

@dataclass
class FakeAccount(Account):
    balance: int = 100
    @override
    def read(self) -> int:
        return self.balance
    @override
    def write(self, balance: int) -> None:
        self.balance = balance

def take(account: FakeAccount, amount: int) -> int:
    supplied = supply(as_type(Account)(account))
    return run(supplied(withdraw)(amount))

def test_withdraw_returns_new_balance() -> None:
    account = FakeAccount()
    assert take(account, 60) == 40
    assert account.balance == 40

def test_overdraw_fails_and_keeps_balance() -> None:
    account = FakeAccount()
    with pytest.raises(InsufficientFunds):
        take(account, 101)
    assert account.balance == 100
