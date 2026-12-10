# reset.py
from bank import BALANCE

BALANCE.write_text("100")
print(f"{BALANCE} holds {BALANCE.read_text()}")
