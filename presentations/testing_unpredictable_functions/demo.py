# demo.py
from daily_bonus import (AlreadyClaimed, UnknownPlayer,
                         claim_bonus)

for _ in range(2):
    try:
        outcome = str(claim_bonus(1))
    except (UnknownPlayer, AlreadyClaimed) as e:
        outcome = type(e).__name__
    print(f"claim_bonus(1) -> {outcome}")
