# memoize_failure.py
from flaky import Crashed, Database, save_user
from stateless import catch, memoize, run, supply

env = supply(Database(failures=9))
memo_first = env(catch(Crashed)(memoize(save_user)))
print(run(memo_first("Morty")))  # [1]
#: attempt 1
#: database crashed
print(run(memo_first("Morty")))  # [2]
#: None
memo_last = memoize(catch(Crashed)(env(save_user)))
print(run(memo_last("Morty")))  # [3]
#: attempt 2
#: database crashed
print(run(memo_last("Morty")))  # [4]
#: database crashed
