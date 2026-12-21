"""Game state transition placeholder."""
from .state import GameState
def apply_action(state: GameState, action: dict) -> GameState:
    raise NotImplementedError("Implement copy-safe state transitions")
