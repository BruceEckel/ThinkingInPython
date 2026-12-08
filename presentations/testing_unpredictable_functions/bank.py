# bank.py
from pathlib import Path
from typing import Final

BALANCE: Final[Path] = Path("balance.txt")

class InsufficientFunds(Exception):
    pass

def withdraw(amount: int) -> int:
    balance = int(BALANCE.read_text()) - amount
    if balance < 0:
        raise InsufficientFunds(amount)
    BALANCE.write_text(str(balance))
    return balance
