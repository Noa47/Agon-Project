"""Test module for the agon_project.model.board module"""

import pytest
from enum import Enum

from agon_project.model.Board import Board
from agon_project.model.Moves.Position import Position

# Remove then import
class Color(Enum):
    WHITE = 0
    BLACK = 1

class TestBoardConstructor:
    """Test class for the constructor of the Board class."""
    def test_constructor_queens(self):
        """Tests if initializing a board using the standart agon board setup
        places the queens in the correct spots."""
        white_queen = Position(5, 0)
        black_queen = Position(5, 10)

        white_guards = [Position(0, 4),
                        Position(1, 0),
                        Position(3, 8),
                        Position(7, 10),
                        Position(9, 4),
                        Position(10, 9)]
        black_guards = [Position(0, 1),
                        Position(1, 6),
                        Position(3, 0),
                        Position(7, 2),
                        Position(9, 10),
                        Position(10, 6)]

        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert b.queens[0].to_int_list() == [white_queen.to_int()]
        assert b.queens[1].to_int_list() == [black_queen.to_int()]

    def test_constructor_guards(self):
        """Tests if initializing a board using the standart agon board setup
        places the guards in the correct spots."""
        white_queen = Position(5, 0)
        black_queen = Position(5, 10)

        white_guards = [Position(0, 4),
                        Position(1, 0),
                        Position(3, 8),
                       Position(7, 10),
                        Position(9, 4),
                       Position(10, 9)]
        black_guards = [Position(0, 1),
                        Position(1, 6),
                        Position(3, 0),
                        Position(7, 2),
                       Position(9, 10),
                       Position(10, 6)]

        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert b.guards[0].to_int_list() == list(map(Position.to_int, white_guards))
        assert b.guards[1].to_int_list() == list(map(Position.to_int, black_guards))

    def test_constructor_empty(self):
        """Tests if creating a board without passing parameters creates an empty board."""
        b = Board()

        assert not b.queens[0].to_int_list() and not b.queens[1].to_int_list()
        assert not b.guards[0].to_int_list() and not b.guards[1].to_int_list()

    # Tests négatifs
    def test_constructor_invalid_positions(self):
        """Tests if trying to create a board while passing an out-of-bound position fails."""
        with pytest.raises(ValueError):
            white_queen = Position(5, 0)
            black_queen = Position(20, 4)

            white_guards = [Position(0, 4),
                        Position(1, 0),]
            black_guards = [Position(0, 1),
                        Position(1, 6),]

            Board(white_queen, black_queen, white_guards, black_guards)

    def test_constructor_invalid_duplicate_position(self):
        """Tests if trying to create a board where the same position appears twice fails."""
        with pytest.raises(Exception):
            white_queen = Position(5, 0)
            black_queen = Position(5, 0)

            white_guards = [Position(0, 4),
                        Position(1, 0),]
            black_guards = [Position(0, 1),
                        Position(1, 6),]

            Board(white_queen, black_queen, white_guards, black_guards)

class TestBoardGetQueenPosition:
    """"""

    def test_get_queen_position_white(self):
        """"""
        white_queen = Position(5, 1)
        black_queen = Position(10, 0)
        b = Board(white_queen, black_queen, [], [])

        assert (b.get_queen_position(Color.WHITE).col == white_queen.col
            and b.get_queen_position(Color.WHITE).row == white_queen.row)

    def test_get_queen_position_black(self):
        """"""
        white_queen = Position(8, 3)
        black_queen = Position(2, 4)
        b = Board(white_queen, black_queen, [], [])

        assert (b.get_queen_position(Color.BLACK).col == black_queen.col
            and b.get_queen_position(Color.BLACK).row == black_queen.row)

