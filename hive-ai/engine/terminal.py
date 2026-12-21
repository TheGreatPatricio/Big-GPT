"""Terminal condition helpers."""
from .state import GameState
def outcome(state: GameState):
    return state.winner
