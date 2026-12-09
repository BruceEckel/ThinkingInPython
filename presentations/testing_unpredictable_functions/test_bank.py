# test_bank.py
from bank import withdraw

def test_withdraw() -> None:
    assert withdraw(60) == 40
