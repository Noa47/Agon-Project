import pytest

from agon_project.model.moves.position import Position
from agon_project.model.constants import COLS, MAX

def test_default_constructor():
    # Positive tests
    test_cases = [(0, 0), (1, 2), (3, 4), (COLS-1, COLS-1)]
    for row, col in test_cases:
        pos = Position(row, col)
        assert pos.col == col and pos.row == row
    # Negative tests
    with pytest.raises(ValueError):
        Position(-1, 0)
    with pytest.raises(ValueError):
        Position(0, -1)
    with pytest.raises(ValueError):
        Position(COLS, 0)
    with pytest.raises(ValueError):
        Position(0, COLS)

def test_constructor_from_int():
    # The from int should work just as the normal constructor
    test_cases = [0, 10, 20, 120]
    test_cases_in_2D = [(0,0), (0,10), (1, 9), (10,10)]
    for value, (row, col) in zip(test_cases, test_cases_in_2D):
        pos_int = Position.from_int(value)
        pos_2D = Position(row, col)
        assert pos_int.col == col and pos_int.row == row
        assert pos_2D.col == col and pos_2D.row == row
    