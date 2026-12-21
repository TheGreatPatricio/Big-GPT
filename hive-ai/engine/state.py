"""Canonical state definitions (implementation grows incrementally)."""
from dataclasses import dataclass, field
from typing import Literal

Side = Literal["white", "black"]
Coord = tuple[int, int]

@dataclass(frozen=True)
class Piece:
    side: Side
    kind: str

@dataclass
class GameState:
    turn: Side = "white"
    cells: dict[Coord, list[Piece]] = field(default_factory=dict)
    placed: dict[Side, int] = field(default_factory=lambda: {"white": 0, "black": 0})
    inventory: dict[Side, dict[str, int]] = field(default_factory=dict)
    winner: Side | Literal["draw"] | None = None
    ply: int = 0
