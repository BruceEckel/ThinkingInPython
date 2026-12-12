# Solutions 47, "7. Retrying the wrong failure": retry() sleeps
# after every failed attempt, the last one included.
from dataclasses import field
from datetime import timedelta
from typing import override
from newswire import SHELF, WEATHER
from record import record
from research import Encyclopedia, Feed, research
from stateless import as_type, catch, retry, run, supply
from stateless.functions import RetryError
from stateless.schedule import recurs, spaced
from stateless.time import Time

@record(slots=False)
class Counting(Time):
    waited: list[float] = field(default_factory=list)
    @override
    async def sleep(self, seconds: float) -> None:
        self.waited.append(seconds)

clock = Counting()
three = recurs(3, spaced(timedelta(milliseconds=1)))
caught = catch(RetryError)(retry(three)(research))
env = supply(as_type(Feed)(WEATHER), as_type(Encyclopedia)(SHELF), as_type(Time)(clock))
out = run(env(caught)())
print(type(out).__name__, "sleeps:", len(clock.waited))
