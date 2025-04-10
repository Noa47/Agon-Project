"""Test module for the agon_project.model.board module"""
#pylint: disable=no-self-use
import pytest

from agon_project.model.board import Board
from agon_project.model.moves.position import Position
from agon_project.constants import (UNPLAYABLE_CELLS, PLAYABLE_CELLS, WHITE_QUEEN, BLACK_QUEEN,
                                    WHITE_GUARDS, BLACK_GUARDS, DEFAULT_BOARD_STR)
from agon_project.model.color import Color

class TestBoardConstructor:
    """Test class for the constructor of the Board class."""
    # Positive tests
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

    # Negative tests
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

    def test_constructor_invalid_oob_positions_guards(self):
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

    def test_constructor_invalid_transition_bit_positions_white_guards(self):
        """Tests if trying to create a board while passing a white guard position
        out of bound fails."""
        with pytest.raises(ValueError):
            white_queen = Position(5, 0)
            black_queen = Position(5, 10)
            white_guards = [Position(0, 2),
                            Position(3, 5),
                            Position(8, 10),
                            Position(9, 2)]
            black_guards = []

            Board(white_queen, black_queen, white_guards, black_guards)

    def test_constructor_invalid_transition_bit_positions_black_guards(self):
        """Tests if trying to create a board while passing a black guard position
        out of bound fails."""
        with pytest.raises(ValueError):
            white_queen = Position(5, 0)
            black_queen = Position(5, 10)
            white_guards = []
            black_guards = [Position(4, 7),
                            Position(3, 3),
                            Position(8, 10),
                            Position(0, 6)]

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
        """Tests if trying to create a board where the black queen is on the same position
        as a black guard fails."""
        with pytest.raises(Exception):
            white_queen = Position(5, 0)
            black_queen = Position(5, 10)

            white_guards = [Position(0, 4),
                            Position(1, 0),]
            black_guards = [Position(5, 10),
                            Position(1, 6),]

            Board(white_queen, black_queen, white_guards, black_guards)

    def test_constructor_invalid_duplicate_position_white_guard_on_black_guard(self):
        """Tests if trying to create a board where a white guard is on the same position
        as a black guard fails."""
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
    # Positive tests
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
    """Test class for the get_guards_positions method of the Board class."""
    # Positive tests
    def test_get_guards_positions_white(self):
        """Tests if the function gives the correct result on the white guards of the
        default agon board setup."""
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
        """Tests if the function gives the correct result on the black guards of the
        default agon board setup."""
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
    """Test class for the get_captured_pieces_positions method of the Board class."""
    # Positive tests
    def test_captured_pieces_positions(self):
        """Tests if using the method on a board with a single capture yields the expected result."""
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
        """Tests if using the method on a board with multiple captures by the same player yields
        the expected result."""
        white_queen = Position(5, 5)
        black_queen = Position(4, 3)
        white_guards = [Position(3, 3), Position(5, 3)]
        black_guards = [Position(5, 4)]

        expected_result = sorted([Position(4, 3), Position(5, 4)])
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert not b.get_captured_pieces_positions(Color.WHITE)
        assert sorted(b.get_captured_pieces_positions(Color.BLACK)) == expected_result

    def test_captured_pieces_positions_multiple_captures_both_players(self):
        """Tests if using the method on a board with multiple captures by both players
        yields the expected result."""
        white_queen = Position(0, 1)
        black_queen = Position(0, 2)
        white_guards = [Position(0, 3),
                        Position(2, 3),
                        Position(3, 4)]
        black_guards = [Position(2, 2),
                        Position(2, 4),
                        Position(4, 4)]
        expected_result_white = sorted([Position(2, 3), Position(3, 4)])
        expected_result_black = sorted([Position(0, 2)])
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert sorted(b.get_captured_pieces_positions(Color.WHITE)) == expected_result_white
        assert sorted(b.get_captured_pieces_positions(Color.BLACK)) == expected_result_black

    def test_captured_pieces_positions_no_capture(self):
        """Tests if using the method on a board with no capture, but where positions might
        be mistaken as such yields the correct result."""
        white_queen = Position(5, 3)
        black_queen = Position(3, 5)
        white_guards = [Position(5, 5), Position(6, 6)]
        black_guards = [Position(6, 4), Position(6, 5)]
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert not b.get_captured_pieces_positions(Color.WHITE)
        assert not b.get_captured_pieces_positions(Color.BLACK)

class TestBoardGetControlledCellsPositions:
    """Test class for the get_controlled_cells_positions method of the Board class."""
    # Positive tests
    def test_controlled_cells_positions(self):
        """Tests if the get_controlled_cells_positions method of the Board class yields
        the correct result on a simple situation where each player controls one square."""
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

    def test_controlled_cells_position_two_directions(self):
        """Tests if a square surrounded in a couple of direction by two same color pieces,
        but one of the couple direction is not controlling while the other is
        still considers the cell as controlled."""
        white_queen = Position(8, 5)
        black_queen = Position(7, 3)
        white_guards = [Position(7, 4),
                        Position(7, 6),
                        Position(6, 5)]
        black_guards = []
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert b.get_controlled_cells_positions(Color.WHITE) == [Position(7, 5)]
        assert not b.get_controlled_cells_positions(Color.BLACK)

    def test_controlled_cells_positions_no_cell(self):
        """Tests if using the method on a board with no controlled square, but where positions might
        be mistaken as such yields the correct result."""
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
    """Test class for the distance_from_center method of the Board class."""
    # Positive tests
    def test_distance_from_center_one(self):
        """Tests if the method yields the correct result when applied to a position
        one square away from the center."""
        assert Board.distance_from_center(Position(4, 4)) == 1

    def test_distance_from_center_two(self):
        """Tests if the method yields the correct result when applied to a position
        two squares away from the center."""
        assert Board.distance_from_center(Position(7, 6)) == 2

    def test_distance_from_center_three(self):
        """Tests if the method yields the correct result when applied to a position
        three squares away from the center."""
        assert Board.distance_from_center(Position(6, 3)) == 3

    def test_distance_from_center_four(self):
        """"Tests if the method yields the correct result when applied to a position
        four squares away from the center."""
        assert Board.distance_from_center(Position(9, 8)) == 4

    def test_distance_from_center_five(self):
        """Tests if the method yields the correct result when applied to a position
        five squares away from the center."""
        assert Board.distance_from_center(Position(2, 7)) == 5

    def test_distance_from_center_zero(self):
        """Tests if the method yields the correct result when applied to the center itself."""
        assert Board.distance_from_center(Position(5, 5)) == 0

    # Negative tests
    def test_distance_from_center_oob(self):
        """Tests if using the method on an out of bound position fails."""
        with pytest.raises(ValueError):
            Board.distance_from_center(Position(8, 2))

class TestBoardMovePiece:
    """Test class for the move_piece method of the Board class"""
    # Positive tests
    def test_move_piece_white_queen(self):
        """Tests if using the method on the white queen yields the expected result."""
        b = Board(Position(5, 0), Position(5, 10), [], [])
        b.move_piece(Position(5, 0), Position(5, 1), Color.WHITE)
        assert b.get_queen_position(Color.WHITE) == Position(5, 1)
        assert b.get_queen_position(Color.BLACK) == Position(5, 10)

    def test_move_piece_white_guard(self):
        """Tests if using the method on a white guard yields the expected result."""
        b = Board(Position(5, 0), Position(5, 10), [Position(8, 7)], [Position(3, 4)])
        b.move_piece(Position(8, 7), Position(8, 8), Color.WHITE)
        assert b.get_queen_position(Color.WHITE) == Position(5, 0)
        assert b.get_queen_position(Color.BLACK) == Position(5, 10)
        assert b.get_guards_positions(Color.WHITE) == [Position(8, 8)]
        assert b.get_guards_positions(Color.BLACK) == [Position(3, 4)]

class TestBoardIsPieceOfCorrectColor:
    """Test class for the is_piece_of_correct_color method of the Board class."""
    # Positive tests
    def test_piece_of_correct_color_white_queen(self):
        """Tests if using the method on the white queen returns true if asked if the piece is white,
        and false if asked if the piece is black"""
        b = Board(Position(5, 0), Position(5, 10), [], [])
        assert b.is_piece_of_correct_color(Position(5, 0), Color.WHITE)
        assert not b.is_piece_of_correct_color(Position(5, 0), Color.BLACK)

    def test_piece_of_correct_color_black_queen(self):
        """Tests if using the method on the black queen returns false if asked
        if the piece is white, and true if asked if the piece is black"""
        b = Board(Position(5, 0), Position(5, 10), [], [])
        assert b.is_piece_of_correct_color(Position(5, 10), Color.BLACK)
        assert not b.is_piece_of_correct_color(Position(5, 10), Color.WHITE)

class TestBoardIsCellEmpty:
    """Test class for the is_cell_empty method of the Board class."""
    # Positive tests
    def test_is_cell_empty_queens(self):
        """Tests if using the method on queens returns false."""
        white_queen = Position(0, 4)
        black_queen = Position(0, 2)
        b = Board(white_queen, black_queen)

        assert not b.is_cell_empty(white_queen)
        assert not b.is_cell_empty(black_queen)

    def test_is_cell_empty_no_piece(self):
        """Tests if using the method on an empty square returns true."""
        white_queen = Position(0, 4)
        black_queen = Position(0, 2)
        b = Board(white_queen, black_queen)

        assert b.is_cell_empty(Position(0,3))

    # Negative tests
    def test_empty_cell_on_wall(self):
        """Tests if using the method on out of bound positions fails."""
        # Detects exceptions when the given position is on the wall
        b = Board(Position(5, 0), Position(5, 10))
        for i in UNPLAYABLE_CELLS:
            with pytest.raises(ValueError):
                b.is_cell_empty(Position.from_int(i))

class TestBoardIsFinalPosition:
    """Test class for the is_final_position method of the Board class."""
    def test_white_win(self):
        """Tests if the method gives the correct result if white is in a winning position"""
        white_queen = Position(5, 5)
        black_queen = Position(5, 10)
        white_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4),
                        Position(6, 5)]
        b = Board(white_queen, black_queen, white_guards, [])

        assert b.is_final_position(Color.WHITE).is_over()
        assert not b.is_final_position(Color.BLACK).is_over()

    def test_black_win(self):
        """Tests if the method gives the correct result if black is in a winning position"""
        white_queen = Position(5, 0)
        black_queen = Position(5, 5)
        black_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4),
                        Position(6, 5)]
        b = Board(white_queen, black_queen, [], black_guards)

        assert not b.is_final_position(Color.WHITE).is_over()
        assert b.is_final_position(Color.BLACK).is_over()

    def test_black_queen_center_draw(self):
        """Tests if the method gives the correct result if the game is a draw,
        with white's queen in the center of the board."""
        white_queen = Position(5, 0)
        black_queen = Position(5, 5)
        white_guards = [Position(4, 4),
                        Position(4, 5)]
        black_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(5, 4),
                        Position(6, 5)]
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert b.is_final_position(Color.WHITE).is_over()
        assert b.is_final_position(Color.BLACK).is_over()

    def test_white_queen_center_draw(self):
        """Tests if the method gives the correct result if the game is a draw,
        with black's queen in the center of the board."""
        white_queen = Position(5, 5)
        black_queen = Position(5, 10)
        white_guards = [Position(6, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4)
                        ]
        black_guards = [Position(6, 5),
                        Position(5, 6)]
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert b.is_final_position(Color.WHITE).is_over()
        assert b.is_final_position(Color.BLACK).is_over()

    def test_white_loss(self):
        """Tests if the method gives the correct result if white surrounded the center square
        with their guards, but without their queen in the center"""
        white_queen = Position(5, 0)
        black_queen = Position(0, 0)
        white_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4),
                        Position(6, 5)]
        b = Board(white_queen, black_queen, white_guards, [])

        assert b.is_final_position(Color.WHITE).is_over()
        assert not b.is_final_position(Color.BLACK).is_over()

    def test_black_loss(self):
        """Tests if the method gives the correct result if black surrounded the center square
        with their guards, but without their queen in the center"""
        white_queen = Position(5, 0)
        black_queen = Position(5, 10)
        black_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4),
                        Position(6, 5)]
        b = Board(white_queen, black_queen, [], black_guards)

        assert not b.is_final_position(Color.WHITE).is_over()
        assert b.is_final_position(Color.BLACK).is_over()

    def test_not_final(self):
        """Tests if the method gives the correct result if the game is not over"""
        white_queen = Position(5, 0)
        black_queen = Position(5, 10)
        white_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4),
                        ]
        black_guards = [Position(6, 5)]
        b = Board(white_queen, black_queen, white_guards, black_guards)

        assert not b.is_final_position(Color.WHITE).is_over()
        assert not b.is_final_position(Color.BLACK).is_over()

class TestBoardInitializeFromString:
    """Test class for the initialize_from_string method of the Board class"""
    def test_initialize_from_string_default_board(self):
        """Tests the initialize_from_string method on the default board string"""
        board = Board.initialise_from_string(DEFAULT_BOARD_STR)
        assert board.get_queen_position(Color.WHITE).to_int() == WHITE_QUEEN
        assert board.get_queen_position(Color.BLACK).to_int() == BLACK_QUEEN
        assert list(map(Position.to_int, board.get_guards_positions(Color.WHITE))) == WHITE_GUARDS
        assert list(map(Position.to_int, board.get_guards_positions(Color.BLACK))) == BLACK_GUARDS

    def test_initialize_from_string_invalid_too_short(self):
        """Tests if the initialize_from_string method throws an exception if the string
        used is too short"""
        with pytest.raises(ValueError):
            Board.initialise_from_string("#####_X__O_####O_____X###________##X")

    def test_initialize_from_string_invalid_too_long(self):
        """Tests if the initialize_from_string method throws an exception if the string
        used is too short"""
        long_string = DEFAULT_BOARD_STR + "___O_######"
        with pytest.raises(ValueError):
            Board.initialise_from_string(long_string)

    def test_initialize_from_string_invalid_no_queen(self):
        """Tests if the initialize_from_string method throws an exception if the string
        used doesn't have any queen"""
        no_white_queen_string = DEFAULT_BOARD_STR.replace("Q", "_")
        no_black_queen_string = DEFAULT_BOARD_STR.replace("q", "_")
        with pytest.raises(ValueError):
            Board.initialise_from_string(no_white_queen_string)
        with pytest.raises(ValueError):
            Board.initialise_from_string(no_black_queen_string)

    def test_initialize_from_string_invalid_missplaced_oob_cell(self):
        """Tests if the initialize_from_string method throws an exception if the string
        used has an OOB cell character ('#') on an on-board cell"""
        missplaced_oob_string = DEFAULT_BOARD_STR.replace('_', '#', 1)
        with pytest.raises(ValueError):
            Board.initialise_from_string(missplaced_oob_string)

    def test_initialize_from_string_invalid_oob_character(self):
        """Tests if the initialize_from_string method throws an exception if the string
        used has an empty cell character ('_') or a piece character outside of the board"""
        empty_cell_oob_string = DEFAULT_BOARD_STR.replace('#', '_', 1)
        guard_oob_string = DEFAULT_BOARD_STR.replace('#', 'X', 1)
        with pytest.raises(ValueError):
            Board.initialise_from_string(empty_cell_oob_string)
        with pytest.raises(ValueError):
            Board.initialise_from_string(guard_oob_string)

    def test_initialize_from_string_invalid_multiple_queens(self):
        """Tests if the initialize_from_string method throws an exception if the string
        used has multiple queens"""
        double_white_queen = DEFAULT_BOARD_STR.replace('O', 'Q', 1)
        double_black_queen = DEFAULT_BOARD_STR.replace('_', 'q', 1)
        with pytest.raises(ValueError):
            Board.initialise_from_string(double_white_queen)
        with pytest.raises(ValueError):
            Board.initialise_from_string(double_black_queen)

    def test_initialize_from_string_invalid_character(self):
        """Tests if the initialize_from_string method throws an exception if the string
        used has an invalid character"""
        invalid_string = DEFAULT_BOARD_STR.replace('_', 'f', 5)
        with pytest.raises(ValueError):
            Board.initialise_from_string(invalid_string)

class TestIsWall:
    """Test class for the is_wall method of the Board class"""
    def test_is_wall_true(self):
        """Tests if the is_wall method returns True on every unplayable cell"""
        b = Board.initialise_from_string(DEFAULT_BOARD_STR)
        for cell in UNPLAYABLE_CELLS:
            assert b.is_wall(Position.from_int(cell))

    def test_is_wall_false(self):
        """Tests if the is_wall method returns False on every playable cell"""
        b = Board.initialise_from_string(DEFAULT_BOARD_STR)
        for cell in PLAYABLE_CELLS:
            assert not b.is_wall(Position.from_int(cell))

class TestGetPieceAt:
    """Test class for the get_piece_at method of the Board class"""
    def test_get_piece_at_white_queen(self):
        """Tests if the get_piece_at method returns the character 'Q' when called
        on a position with a white queen"""
        b = Board.initialise_from_string(DEFAULT_BOARD_STR)
        white_queen_pos = Position.from_int(WHITE_QUEEN)
        assert b.get_piece_at(white_queen_pos) == 'Q'

    def test_get_piece_at_black_queen(self):
        """Tests if the get_piece_at method returns the character 'q' when called
        on a position with a black queen"""
        b = Board.initialise_from_string(DEFAULT_BOARD_STR)
        black_queen_pos = Position.from_int(BLACK_QUEEN)
        assert b.get_piece_at(black_queen_pos) == 'q'

    def test_get_piece_at_white_guard(self):
        """Tests if the get_piece_at method returns the character 'O' when called
        on a position with a white guard"""
        b = Board.initialise_from_string(DEFAULT_BOARD_STR)
        white_guard_pos = Position.from_int(WHITE_GUARDS[0])
        assert b.get_piece_at(white_guard_pos) == 'O'

    def test_get_piece_at_black_guard(self):
        """Tests if the get_piece_at method returns the character 'X' when called
        on a position with a black guard"""
        b = Board.initialise_from_string(DEFAULT_BOARD_STR)
        black_guard_pos = Position.from_int(BLACK_GUARDS[0])
        assert b.get_piece_at(black_guard_pos) == 'X'

    def test_get_piece_at_empty(self):
        """Tests if the get_piece_at method returns the character '_' when called
        on a position with no piece"""
        b = Board.initialise_from_string(DEFAULT_BOARD_STR)
        center_pos = Position.from_int(60)
        assert b.get_piece_at(center_pos) == '_'
