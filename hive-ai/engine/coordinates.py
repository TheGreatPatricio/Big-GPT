"""Axial-coordinate helpers for a hex grid."""
DIRECTIONS = ((1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1))
def neighbors(coord: tuple[int,int]) -> tuple[tuple[int,int], ...]:
    q,r=coord
    return tuple((q+dq,r+dr) for dq,dr in DIRECTIONS)
