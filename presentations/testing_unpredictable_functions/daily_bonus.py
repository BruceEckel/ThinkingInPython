# daily_bonus.py
import random
from datetime import date
import mysql.connector

class UnknownPlayer(Exception):
    pass

class AlreadyClaimed(Exception):
    pass

def connect():
    return mysql.connector.connect(
        user="game", password="secret", database="game")

def last_claim(player_id: int) -> date | None:
    with connect() as db, db.cursor() as cursor:
        cursor.execute(
            "SELECT last_claim FROM players"
            " WHERE id = %s", (player_id,))
        row = cursor.fetchone()
    if row is None:
        raise UnknownPlayer(player_id)
    return row[0]

def award(player_id: int, bonus: int, day: date) -> None:
    with connect() as db, db.cursor() as cursor:
        cursor.execute(
            "UPDATE players"
            " SET points = points + %s, last_claim = %s"
            " WHERE id = %s", (bonus, day, player_id))
        db.commit()

def claim_bonus(player_id: int) -> int:
    claimed = last_claim(player_id)
    today = date.today()
    if claimed == today:
        raise AlreadyClaimed(player_id)
    bonus = random.randint(1, 100)
    award(player_id, bonus, today)
    return bonus

if __name__ == "__main__":
    print(claim_bonus(1))
    print(claim_bonus(1))
