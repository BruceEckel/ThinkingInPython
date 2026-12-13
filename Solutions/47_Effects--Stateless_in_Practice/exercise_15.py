# exercise_15.py
from datetime import timedelta
from feeds import EMPTY, SHELF, STOCKS, DeadWire
from research import (Encyclopedia, Feed, NoArticle,
                      NotInteresting, Unavailable, research)
from stateless import (Effect, Need, catch, retry, run,
                       supply)
from stateless.functions import RetryError
from stateless.schedule import recurs, spaced
from stateless.time import Time

three = recurs(3, spaced(timedelta(milliseconds=1)))

def screened() -> Effect[
    Need[Feed] | Need[Encyclopedia], Unavailable, str
]:
    caught = catch(NotInteresting, NoArticle)
    found = yield from caught(research)()
    match found:
        case NotInteresting():
            return "nothing worth researching"
        case NoArticle():
            return "no article on that topic"
        case _:
            return found

retried = catch(RetryError)(retry(three)(screened))

def run_screened(
    feed: Feed, book: Encyclopedia
) -> str | RetryError:
    return run(supply(feed, book, Time())(retried)())

print(run_screened(STOCKS, EMPTY))
#: feed: fetching
#: library: looking up stock market
#: no article on that topic
dead = run_screened(DeadWire(), SHELF)
match dead:
    case RetryError():
        print([type(e).__name__ for e in dead.args[0]])
#: ['Unavailable', 'Unavailable', 'Unavailable']
