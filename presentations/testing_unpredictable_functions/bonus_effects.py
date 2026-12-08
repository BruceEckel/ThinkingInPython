# bonus_effects.py
import random
from datetime import date
from typing import reveal_type
import daily_bonus
from daily_bonus import AlreadyClaimed, UnknownPlayer
from stateless import Depend, Need, need, throws

class Clock:
    def today(self) -> date:
        return date.today()

class Dice:
    def roll(self, sides: int) -> int:
        return random.randint(1, sides)

class Players:
    def last_claim(self, player_id: int) -> date | None:
        return daily_bonus.last_claim(player_id)
    def award(
        self, player_id: int, bonus: int, day: date
    ) -> None:
        daily_bonus.award(player_id, bonus, day)

@throws(UnknownPlayer, AlreadyClaimed)
def claim_bonus(
    player_id: int,
) -> Depend[Need[Players] | Need[Clock] | Need[Dice], int]:
    players = yield from need(Players)
    clock = yield from need(Clock)
    dice = yield from need(Dice)
    claimed = players.last_claim(player_id)
    today = clock.today()
    if claimed == today:
        raise AlreadyClaimed(player_id)
    bonus = dice.roll(100)
    players.award(player_id, bonus, today)
    return bonus

if __name__ == "__main__":
    reveal_type(claim_bonus)
