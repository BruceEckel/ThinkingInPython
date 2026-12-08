# test_bonus_effects.py
from dataclasses import dataclass, field
from datetime import date
from typing import override
import pytest
from bonus_effects import Clock, Dice, Players, claim_bonus
from daily_bonus import AlreadyClaimed, UnknownPlayer
from stateless import as_type, run, supply

DAY = date(2027, 5, 14)

class FixedClock(Clock):
    @override
    def today(self) -> date:
        return DAY

class LoadedDice(Dice):
    @override
    def roll(self, sides: int) -> int:
        return 42

@dataclass
class FakePlayers(Players):
    claims: dict[int, date | None] = field(
        default_factory=lambda: {1: None})
    points: dict[int, int] = field(
        default_factory=lambda: {1: 0})
    @override
    def last_claim(self, player_id: int) -> date | None:
        if player_id not in self.claims:
            raise UnknownPlayer(player_id)
        return self.claims[player_id]
    @override
    def award(
        self, player_id: int, bonus: int, day: date
    ) -> None:
        self.points[player_id] += bonus
        self.claims[player_id] = day

def claim(players: FakePlayers, player_id: int) -> int:
    supplied = supply(
        as_type(Players)(players),
        as_type(Clock)(FixedClock()),
        as_type(Dice)(LoadedDice()),
    )
    return run(supplied(claim_bonus)(player_id))

def test_claim_awards_the_roll() -> None:
    players = FakePlayers()
    assert claim(players, 1) == 42
    assert players.points == {1: 42}
    assert players.claims == {1: DAY}

def test_second_claim_same_day_fails() -> None:
    players = FakePlayers()
    claim(players, 1)
    with pytest.raises(AlreadyClaimed):
        claim(players, 1)
    assert players.points == {1: 42}

def test_unknown_player_fails() -> None:
    with pytest.raises(UnknownPlayer):
        claim(FakePlayers(), 99)
