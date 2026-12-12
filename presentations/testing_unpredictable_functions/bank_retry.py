# bank_retry.py
from datetime import timedelta
from typing import override
from bank_effects import Account, withdraw
from stateless import as_type, retry, run, supply
from stateless.schedule import recurs, spaced
from stateless.time import Time

class PendingDeposit(Account):
    def __init__(self) -> None:
        self.reads = [50, 100]
    @override
    def read(self) -> int:
        balance = self.reads.pop(0)
        print(f"read {balance}")
        return balance
    @override
    def write(self, balance: int) -> None:
        print(f"wrote {balance}")

patient = retry(recurs(3, spaced(timedelta(seconds=1))))
account = as_type(Account)(PendingDeposit())
supplied = supply(account, Time())
print(run(supplied(patient(withdraw))(60)))
