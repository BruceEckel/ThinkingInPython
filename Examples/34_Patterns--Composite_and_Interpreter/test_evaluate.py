# test_evaluate.py
import pytest
from evaluate import evaluate
from expr import Num, Var

def test_literal_and_variable() -> None:
    assert evaluate(Num(42), {}) == 42
    assert evaluate(Var("x"), {"x": 3}) == 3

def test_one_tree_many_environments() -> None:
    perimeter = 2 * (Var("w") + Var("h"))
    assert evaluate(perimeter, {"w": 2, "h": 3}) == 10
    assert evaluate(perimeter, {"w": 10, "h": 10}) == 40

def test_unbound_variable_raises_key_error() -> None:
    with pytest.raises(KeyError, match="y"):
        evaluate(Var("y"), {"x": 1})
