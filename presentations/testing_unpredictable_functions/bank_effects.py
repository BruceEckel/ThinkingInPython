# bank_effects.py
from bank import BALANCE, InsufficientFunds
from stateless import Depend, Need, need, throws

class Account:
    def read(self) -> int:
        return int(BALANCE.read_text())
    def write(self, balance: int) -> None:
        BALANCE.write_text(str(balance))

@throws(InsufficientFunds)
def withdraw(amount: int) -> Depend[Need[Account], int]:
    account = yield from need(Account)
    balance = account.read() - amount
    if balance < 0:
        raise InsufficientFunds(amount)
    account.write(balance)
    return balance
