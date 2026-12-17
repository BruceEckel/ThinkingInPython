# exercise_2_input.py
from collections.abc import Generator
from typing import NewType

Question = NewType("Question", str)
Answer = NewType("Answer", str)
Result = NewType("Result", str)

def interview() -> Generator[Question, Answer, Result]:
    name: Answer = yield Question("name")
    town: Answer = yield Question("town")
    friend: Answer = yield Question("friend")
    return Result(f"{name} of {town}, friend {friend}")

def drive_input(
    conversation: Generator[Question, Answer, Result]
) -> Result:
    try:
        request = next(conversation)
        while True:
            reply = Answer(input(f"{request}? "))
            request = conversation.send(reply)
    except StopIteration as stop:
        return stop.value

print(drive_input(interview()))
