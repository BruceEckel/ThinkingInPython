# bank_demo.py
from bank import InsufficientFunds, withdraw

for _ in range(2):
    try:
        outcome = str(withdraw(60))
    except (InsufficientFunds, FileNotFoundError) as e:
        outcome = type(e).__name__
    print(f"withdraw(60) -> {outcome}")
