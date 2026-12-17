# test_interview.py
import pytest
from interview_generator import Answer, interview

def test_interview() -> None:
    conversation = interview()
    assert next(conversation) == "name"
    assert conversation.send(Answer("Ann")) == "town"
    assert conversation.send(Answer("Oz")) == "friend"
    with pytest.raises(StopIteration) as caught:
        conversation.send(Answer("Bob"))
    assert caught.value.value == "Ann of Oz, friend Bob"
