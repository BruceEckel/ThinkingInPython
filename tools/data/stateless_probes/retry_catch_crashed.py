# Chapter 47, "What Retry Does to the Signature": retry() adds
# Need[Time] | Async; catch(Crashed)(retried) checks but lets the
# RetryError escape run(); catch(RetryError) is the right handler.
from datetime import timedelta
from typing import reveal_type
from flaky import Crashed, Database, save_user
from stateless import catch, retry, run, supply
from stateless.functions import RetryError
from stateless.schedule import recurs, spaced
from stateless.time import Time

three = recurs(3, spaced(timedelta(milliseconds=1)))
retried = retry(three)(save_user)
wrong = catch(Crashed)(retried)
right = catch(RetryError)(retried)
if __name__ == "__main__":
    reveal_type(retried)
    reveal_type(wrong)
    try:
        run(supply(Database(failures=9))(retried)("Morty"))  # no Time()
    except Exception as e:
        print("no Time at runtime:", type(e).__name__, e)
    try:
        out = run(supply(Database(failures=9), Time())(wrong)("Morty"))
        print("wrong returned", repr(out))
    except RetryError as e:
        print("RetryError escaped run():", len(e.args[0]))
    out2 = run(supply(Database(failures=9), Time())(right)("Morty"))
    try:
        print(out2.errors)  # type: ignore
    except AttributeError as e:
        print("AttributeError:", e)
