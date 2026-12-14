# test_repeat_class.py
import pytest
from repeat_class import repeat

@pytest.mark.parametrize("times", [3, 1])
def test_repeat_call_count(times: int) -> None:
    calls: list[str] = []

    @repeat(times=times)
    def record() -> int:
        calls.append("call")
        return len(calls)

    # The wrapper returns the last call's result
    assert record() == times
    assert len(calls) == times

@pytest.mark.parametrize("times", [0, -1])
def test_repeat_rejects_times_below_one(times: int) -> None:
    with pytest.raises(ValueError):
        repeat(times=times)
