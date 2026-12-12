# retry_screened.py
from datetime import timedelta
from newswire import SHELF, WEATHER
from research import (Encyclopedia, Feed, NoArticle,
                      NotInteresting, Unavailable, research)
from stateless import (Effect, Need, as_type, catch, retry,
                       run, supply)
from stateless.functions import RetryError
from stateless.schedule import recurs, spaced
from stateless.time import Time

three = recurs(3, spaced(timedelta(milliseconds=1)))
env = supply(as_type(Feed)(WEATHER),
             as_type(Encyclopedia)(SHELF), Time())
naive = retry(three)(catch(NotInteresting)(research))
outcome = run(env(catch(RetryError)(naive))())
#: feed: fetching
#: feed: fetching
#: feed: fetching
match outcome:
    case RetryError():
        print([type(e).__name__ for e in outcome.args[0]])
#: ['NotInteresting', 'NotInteresting', 'NotInteresting']

def screened() -> Effect[
    Need[Feed] | Need[Encyclopedia],
    Unavailable | NoArticle,
    str,
]:
    found = yield from catch(NotInteresting)(research)()
    if isinstance(found, NotInteresting):
        return "nothing worth researching"
    return found

print(run(env(retry(three)(screened))()))
#: feed: fetching
#: nothing worth researching
