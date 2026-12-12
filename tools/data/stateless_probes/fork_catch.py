# Chapter 47, "6. `fork()` drops the error channel": wait() raises
# a forked failure again, past catch(); fork(catch_all(bad)) returns it.
from concurrent.futures import Executor, ThreadPoolExecutor
from typing import reveal_type
from stateless import (Async, Depend, Need, Try, as_type, catch,
                       fork, run, supply, throw, wait)
from stateless.effect import catch_all

class Boom(Exception):
    pass

def bad(n: int) -> Try[Boom, int]:
    yield from throw(Boom(n))
    return 0

forked_bad = fork(bad)
safe = fork(catch_all(bad))

def go() -> Depend[Need[Executor] | Async, int]:
    task = yield from forked_bad(1)
    value = yield from wait(task)
    return value

def go_safe() -> Depend[Need[Executor] | Async, int | Boom]:
    task = yield from safe(2)
    value = yield from wait(task)
    reveal_type(value)
    return value

caught_go = catch(Boom)(go)  # type: ignore[arg-type]
all_go = catch_all(go)
if __name__ == "__main__":
    reveal_type(safe)
    reveal_type(caught_go)
    reveal_type(all_go)
    with ThreadPoolExecutor(max_workers=1) as pool:
        ex = supply(as_type(Executor)(pool))
        for name, prog in (("catch(Boom)(go)", caught_go), ("catch_all(go)", all_go)):
            try:
                print(name, "returned", repr(run(ex(prog)())))
            except Boom as e:
                print(name, "-> Boom escaped run():", e)
        print("go_safe returned", repr(run(ex(go_safe)())))
