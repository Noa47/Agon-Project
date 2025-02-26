"""Test module for the agon_project.model.board module"""

from enum import Enum
import pytest

from agon_project.model.Board import Board
from agon_project.model.Moves.Position import Position
from agon_project.model.Constants import UNPLAYABLE_CELLS, PLAYABLE_CELLS
from agon_project.model.Constants import MAX
# Remove then import
class Color(Enum):
    WHITE = 0
    BLACK = 1

    def opposite(self):
        if self == Color.WHITE:
            return Color.BLACK
        return Color.WHITE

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

    # Tests négatifs
    def test_constructor_invalid_oob_positions_queen(self):
        """Tests if trying to create a board while passing an out-of-bound queen position fails."""
        with pytest.raises(ValueError):
            white_queen = Position(5, 0)
            black_queen = Position(20, 4)

            white_guards = [Position(0, 4),
                            Position(1, 0),]
            black_guards = [Position(0, 1),
                            Position(1, 6),]

            Board(white_queen, black_queen, white_guards, black_guards)

    def test_constructor_invalid_oob_positions_white_guards(self):
        """Tests if trying to create a board while passing an out-of-bound
        white guard position fails."""
        with pytest.raises(ValueError):
            white_queen = Position(5, 0)
            black_queen = Position(5, 10)

            white_guards = [Position(0, 7),
                            Position(-1, 0),]
            black_guards = [Position(0, 1),
                            Position(3, 6),]

            Board(white_queen, black_queen, white_guards, black_guards)

    def test_constructor_invalid_oob_positions_black_guards(self):
        """Tests if trying to create a board while passing an out-of-bound
        white guard position fails."""
        with pytest.raises(ValueError):
            white_queen = Position(5, 0)
            black_queen = Position(5, 10)

            white_guards = [Position(0, 5),
                            Position(1, 0),]
            black_guards = [Position(18, 1),
                            Position(3, 6),]

            Board(white_queen, black_queen, white_guards, black_guards)

    def test_constructor_invalid_transition_bit_positions(self):
        """Tests if trying to create a board while passing a position on a transition bit fails."""
        with pytest.raises(ValueError):
            Board(Position(0, 1), Position(0, 9), [], [])

    def test_constructor_invalid_duplicate_position_queens(self):
        """Tests if trying to create a board where the same position appears twice in
        different sub-boards (which would result in two different pieces overlapping) fails."""
        with pytest.raises(Exception):
            white_queen = Position(5, 0)
            black_queen = Position(5, 0)

            white_guards = [Position(0, 4),
                            Position(1, 0),]
            black_guards = [Position(0, 1),
                            Position(3, 6),]

            Board(white_queen, black_queen, white_guards, black_guards)

    def test_constructor_invalid_duplicate_position_black_queen_on_guard(self):
        """"""
        with pytest.raises(Exception):
            white_queen = Position(5, 0)
            black_queen = Position(5, 10)

            white_guards = [Position(0, 4),
                            Position(1, 0),]
            black_guards = [Position(5, 10),
                            Position(1, 6),]

            Board(white_queen, black_queen, white_guards, black_guards)

    def test_constructor_invalid_duplicate_position_white_guard_on_black_guard(self):
        """"""
        with pytest.raises(Exception):
            white_queen = Position(5, 0)
            black_queen = Position(5, 10)

            white_guards = [Position(0, 4),
                            Position(1, 0),
                            Position(3, 5)]
            black_guards = [Position(10, 10),
                            Position(3, 5),
                            Position(8, 7)]

            Board(white_queen, black_queen, white_guards, black_guards)

class TestBoardGetQueenPosition:
    """Test class for the get_queen_position method of the board class."""

    def test_get_queen_position_white(self):
        """Tests if getting the position of a white queen works as expected."""
        white_queen = Position(5, 1)
        black_queen = Position(10, 10)
        b = Board(white_queen, black_queen, [], [])

        assert b.get_queen_position(Color.WHITE) == white_queen

    def test_get_queen_position_black(self):
        """Tests if getting the position of a black queen works as expected."""
        white_queen = Position(8, 3)
        black_queen = Position(2, 4)
        b = Board(white_queen, black_queen, [], [])

        assert b.get_queen_position(Color.BLACK) == black_queen

class TestBoardGetGuardsPositions:
    """"""
    def test_get_guards_positions_white(self):
        white_queen = Position(7, 8)
        black_queen = Position(6, 3)
        white_guards = [Position(0, 4),
                        Position(1, 0),
                        Position(3, 8),
                        Position(7, 10),
                        Position(9, 4),
                        Position(10, 9)]

        b = Board(white_queen, black_queen, white_guards, [])

        for white_guard_pos in b.get_guards_positions(Color.WHITE):
            assert white_guard_pos in white_guards

    def test_get_guards_positions_black(self):
        """"""
        white_queen = Position(7, 8)
        black_queen = Position(6, 3)
        black_guards = [Position(2, 7),
                        Position(9, 9),
                        Position(5, 6),
                        Position(7, 10),
                        Position(5, 4),
                        Position(10, 5)]

        b = Board(white_queen, black_queen, [], black_guards)

        for black_guard_pos in b.get_guards_positions(Color.BLACK):
            assert black_guard_pos in black_guards

class TestBoardCapturedPiecesPositions:
    """"""
    # Tests positifs
    def test_captured_pieces_positions(self):
        """"""
        white_queen = Position(2, 2)
        black_queen = Position(4, 5)
        white_guards = [Position(4, 4),
                        Position(7, 6),
                        Position(7, 8)]
        black_guards = [Position(3, 3),
                        Position(6, 7),
                        Position(9, 5)]

        expected_result = sorted([Position(3, 3)])
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert not b.get_captured_pieces_positions(Color.WHITE)
        assert sorted(b.get_captured_pieces_positions(Color.BLACK)) == expected_result

    def test_captured_pieces_positions_multiple_captures(self):
        """"""
        white_queen = Position(5, 5)
        black_queen = Position(4, 3)
        white_guards = [Position(3, 3), Position(5, 3)]
        black_guards = [Position(5, 4)]

        expected_result = sorted([Position(4, 3), Position(5, 4)])
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert not b.get_captured_pieces_positions(Color.WHITE)
        assert sorted(b.get_captured_pieces_positions(Color.BLACK)) == expected_result

    def test_captured_pieces_positions_white(self):
        pass

    def test_captured_pieces_positions_black(self):
        pass

    def test_captured_pieces_positions_no_capture(self):
        """"""
        white_queen = Position(5, 3)
        black_queen = Position(3, 5)
        white_guards = [Position(5, 5), Position(6, 6)]
        black_guards = [Position(6, 4), Position(6, 5)]
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert not b.get_captured_pieces_positions(Color.WHITE)
        assert not b.get_captured_pieces_positions(Color.BLACK)

    # Tests négatifs

class TestBoardGetControlledCellsPositions:
    """"""
    def test_controlled_cells_positions(self):
        """"""
        white_queen = Position(2, 4)
        black_queen = Position(5, 3)
        white_guards = [Position(4, 4)]
        black_guards = [Position(7, 5)]
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert b.get_controlled_cells_positions(Color.WHITE) == [Position(3, 4)]
        assert b.get_controlled_cells_positions(Color.BLACK) == [Position(6, 4)]

    def test_controlled_cells_positions_capturable_piece_do_not_control(self):
        """Tests if a square surrounded in both direction by two same color pieces,
        but with an enemy move on that square resulting in one of those two pieces being captured
        is NOT considered as controlled.
        """
        white_queen = Position(2, 4)
        black_queen = Position(1, 4)
        white_guards = [Position(4, 4)]
        black_guards = [Position(0, 1)]
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert not b.get_controlled_cells_positions(Color.WHITE)

    def test_controlled_cells_positions_captured_piece_do_not_control(self):
        """Tests if a square surrounded in both direction by two same color pieces,
        but with one of them being captured is NOT considered as controlled.
        """
        white_queen = Position(2, 4)
        black_queen = Position(4, 3)
        white_guards = [Position(4, 4)]
        black_guards = [Position(4, 5)]
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert not b.get_controlled_cells_positions(Color.WHITE)
        assert b.get_controlled_cells_positions(Color.BLACK) == [Position(4, 4)]

    def test_controlled_cells_positions_no_cell(self):
        """"""
        white_queen = Position(2, 2)
        black_queen = Position(1, 5)
        white_guards = [Position(3, 5),
                        Position(5, 10),
                        Position(6, 9),
                        Position(5, 10)]
        black_guards = [Position(3, 3),
                        Position(4, 8),
                        Position(7, 8),
                        Position(8, 3)]
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert not b.get_controlled_cells_positions(Color.WHITE)
        assert not b.get_controlled_cells_positions(Color.BLACK)

class TestBoardDistanceFromCenter:
    """"""
    # Tests positifs
    def test_distance_from_center_one(self):
        """"""
        assert Board.distance_from_center(Position(4, 4)) == 1

    def test_distance_from_center_two(self):
        """"""
        assert Board.distance_from_center(Position(7, 6)) == 2

    def test_distance_from_center_three(self):
        """"""
        assert Board.distance_from_center(Position(6, 3)) == 3

    def test_distance_from_center_four(self):
        """"""
        assert Board.distance_from_center(Position(9, 8)) == 4

    def test_distance_from_center_five(self):
        """"""
        assert Board.distance_from_center(Position(2, 7)) == 5

    def test_distance_from_center_zero(self):
        """"""
        assert Board.distance_from_center(Position(5, 5)) == 0

    # Tests négatifs
    def test_distance_from_center_oob(self):
        """"""
        with pytest.raises(ValueError):
            Board.distance_from_center(Position(8, 11))

class TestBoardMovePiece:
    def test_move_piece(self):
        b = Board(Position(5, 0), Position(5, 10), [], [])
        b.move_piece(Position(5, 0), Position(5, 1), Color.WHITE)
        assert b.get_queen_position(Color.WHITE) == Position(5, 1)
        assert b.get_queen_position(Color.BLACK) == Position(5, 10)

    def test_move_piece_guard(self):
        b = Board(Position(5, 0), Position(5, 10), [Position(8, 7)], [Position(3, 4)])
        b.move_piece(Position(8, 7), Position(8, 8), Color.WHITE)
        assert b.get_queen_position(Color.WHITE) == Position(5, 0)
        assert b.get_queen_position(Color.BLACK) == Position(5, 10)
        assert b.get_guards_positions(Color.WHITE) == [Position(8, 8)]
        assert b.get_guards_positions(Color.BLACK) == [Position(3, 4)]
class TestBoardCheckPieceColor:
    def test_piece_of_correct_color(self):
        b = Board(Position(5, 0), Position(5, 10), [], [])
        assert b.is_piece_of_correct_color(Position(5, 0), Color.WHITE)
        assert not b.is_piece_of_correct_color(Position(5, 0), Color.BLACK)

class TestBoardIsEmpty:
    
    def test_empty_cell_on_playable_area(self):
        # DReturns false if there is a piece
        pos1 = Position(0, 4)
        pos2 = Position(0, 2)
        
        b = Board(pos1, pos2)
        
        assert not b.is_cell_empty(pos1) 
        assert not b.is_cell_empty(pos2)

        # Returns true on empty cell
        assert b.is_cell_empty(Position(0,3))

    def test_empty_cell_on_wall(self):
        # Detects exceptions when the given position is on the wall
        b = Board(Position(5, 0), Position(5, 10))
        for i in UNPLAYABLE_CELLS:
            with pytest.raises(ValueError):
                b.is_cell_empty(Position.from_int(i))

        
   
