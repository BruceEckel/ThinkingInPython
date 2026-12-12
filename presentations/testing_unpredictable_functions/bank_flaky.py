# bank_flaky.py
from datetime import timedelta
from typing import override
from bank_effects import Account, withdraw
from stateless import as_type, retry, run, supply, throws
from stateless.schedule import recurs, spaced
from stateless.time import Time

class FlakyAccount(Account):
    def __init__(self) -> None:
        self.reads = 0
    @override
    def read(self) -> int:
        self.reads += 1
        if self.reads == 1:
            print("read: server down")
            raise ConnectionError("server down")
        print("read 100")
        return 100
    @override
    def write(self, balance: int) -> None:
        print(f"wrote {balance}")

withdraw_remote = throws(ConnectionError)(withdraw)
patient = retry(recurs(3, spaced(timedelta(seconds=1))))
account = as_type(Account)(FlakyAccount())
supplied = supply(account, Time())
print(run(supplied(patient(withdraw_remote))(60)))
