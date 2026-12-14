# test_birth_date.py
from collections.abc import Callable
import pytest
from birth_date import BirthDate, Day, Month, Year
from validation import TypeFailure

def test_lookup_finds_the_month() -> None:
    bd = BirthDate(Month(7), Day(8), Year(1957))
    assert bd.month is Month.JULY

@pytest.mark.parametrize("month_n, last", [
    (2, 28),
    (4, 30),
    (7, 31),
    (12, 31),
])
def test_last_day_of_month_is_legal(month_n: int,
                                    last: int) -> None:
    month = Month(month_n)
    assert month.max_days == last
    # No TypeFailure
    BirthDate(month, Day(last), Year(2020))

@pytest.mark.parametrize("month_n, day_n", [
    (2, 31),
    (4, 31),
    (9, 31),
])
def test_day_past_end_of_month(month_n: int,
                               day_n: int) -> None:
    assert Month(month_n).max_days < day_n
    with pytest.raises(TypeFailure):
        BirthDate(Month(month_n), Day(day_n), Year(2020))

def test_low_ends_of_the_ranges_are_legal() -> None:
    assert Day(1).n == 1
    assert Year(1901).n == 1901

@pytest.mark.parametrize("make, bad", [
    (Day, 0),
    (Day, 32),
    (Year, 1900),
    (Year, 9999),
])
def test_day_or_year_out_of_range(
    make: Callable[[int], object], bad: int
) -> None:
    with pytest.raises(TypeFailure):
        make(bad)

@pytest.mark.parametrize("bad", [0, 13, -1])
def test_month_number_outside_twelve(bad: int) -> None:
    with pytest.raises(ValueError):
        Month(bad)
