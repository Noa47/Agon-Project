""""""

import pytest

from agon_project.model.Board import Board
from agon_project.model.Moves.Position import Position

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

        b = Board([white_queen, black_queen], [white_guards, black_guards])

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

        b = Board([white_queen, black_queen], [white_guards, black_guards])

        
        

        assert b.guards[0].to_int_list() == list(map(Position.to_int, white_guards))
        assert b.guards[1].to_int_list() == list(map(Position.to_int, black_guards))
