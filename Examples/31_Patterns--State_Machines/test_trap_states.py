# test_trap_states.py
from mouse import Mouse
from mouse_moves import MOVES
from state_machine import StateMachine, run_all
from trap_states import TrapState

def test_eight_moves_catch_and_the_ninth_resets() -> None:
    trap = StateMachine(TrapState.WAITING)
    run_all(trap, MOVES[:-1])
    assert trap.current_state is TrapState.HOLDING
    trap.step(MOVES[-1])
    assert trap.current_state is TrapState.WAITING

def test_every_state_answers_every_move() -> None:
    for state in TrapState:
        for move in Mouse:
            assert state.next(move) in TrapState
