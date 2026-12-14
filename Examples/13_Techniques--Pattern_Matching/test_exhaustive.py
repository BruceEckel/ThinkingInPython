# test_exhaustive.py
from exhaustive import Circle, Square, area

def test_area_of_each_shape() -> None:
    assert round(area(Circle(3.0)), 4) == 28.2743
    assert area(Square(3.0)) == 9.0
