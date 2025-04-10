"""Test module for the agon_project.model.board module"""
#pylint: disable=no-self-use
import pytest
from agon_project.model.moves.move import Move
from agon_project.model.color import Color
from agon_project.model.board import Board
from agon_project.model.moves.position import Position
from agon_project.constants import (WHITE_QUEEN, BLACK_QUEEN, WHITE_GUARDS,
                                    BLACK_GUARDS, DEFAULT_BOARD_STR)
from agon_project.model.game_model import GameModel
from agon_project.model.game_status import EndgameCondition, Winner

def test_get_current_player():
    pos1 = Position(0,0)
    pos2 = Position(0,2)
    board = Board(pos1, pos2)
    model = GameModel(board)
    actual_cur_player = model.get_current_player()
    expected_cur_player = str(Color.WHITE)
    assert actual_cur_player == expected_cur_player

class TestGetWinner:
    """Tests the get_winner method of the GameModel class"""

    def test_get_winner_white_win(self):
        """Tests if the game is considered over if white is in a winning position."""
        white_queen = Position(5, 5)
        black_queen = Position(5, 10)
        white_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4),
                        Position(6, 5)]
        board = Board(white_queen, black_queen, white_guards, [])
        game_model = GameModel(board, Color.BLACK)

        assert game_model.is_game_over()

        expected_result = [Winner.WHITE.name, EndgameCondition.CONTROLLED_THRONE.name]
        assert game_model.get_winner() == expected_result

    def test_get_winner_black_win(self):
        """Tests if the game is considered over if black is in a winning position."""
        white_queen = Position(5, 0)
        black_queen = Position(5, 5)
        black_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4),
                        Position(6, 5)]
        board = Board(white_queen, black_queen, [], black_guards)
        game_model = GameModel(board, Color.WHITE)

        assert game_model.is_game_over()
        expected_result = [Winner.BLACK.name, EndgameCondition.CONTROLLED_THRONE.name]
        assert game_model.get_winner() == expected_result

    def test_get_winner_draw_white_move(self):
        """Tests if the game is considered over after white plays a drawing move."""
        white_queen = Position(5, 0)
        black_queen = Position(5, 5)
        white_guards = [Position(4, 4),
                        Position(4, 5)]
        black_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(5, 4),
                        Position(6, 5)]
        board = Board(white_queen, black_queen, white_guards, black_guards)
        game_model = GameModel(board, Color.BLACK)

        assert game_model.is_game_over()
        expected_result = [Winner.DRAW.name, EndgameCondition.DRAWING_POSITION.name]
        assert game_model.get_winner() == expected_result

    def test_get_winner_draw_black_move(self):
        """Tests if the game is considered over after black plays a drawing move."""
        white_queen = Position(5, 5)
        black_queen = Position(5, 10)
        white_guards = [Position(6, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4)]
        black_guards = [Position(6, 5),
                        Position(5, 6)]
        board = Board(white_queen, black_queen, white_guards, black_guards)
        game_model = GameModel(board, Color.WHITE)

        assert game_model.is_game_over()
        expected_result = [Winner.DRAW.name, EndgameCondition.DRAWING_POSITION.name]
        assert game_model.get_winner() == expected_result

    def test_get_winner_white_losing_move(self):
        """Tests if the game is considered over if white is in a losing position."""
        white_queen = Position(5, 0)
        black_queen = Position(0, 0)
        white_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4),
                        Position(6, 5)]
        board = Board(white_queen, black_queen, white_guards, [])
        game_model = GameModel(board, Color.BLACK)

        assert game_model.is_game_over()
        expected_result = [Winner.BLACK.name, EndgameCondition.SURROUNDED_EMPTY_THRONE.name]
        assert game_model.get_winner() == expected_result

    def test_get_winner_black_losing_move(self):
        """Tests if the game is considered over if black is in a losing position."""
        white_queen = Position(5, 0)
        black_queen = Position(5, 10)
        black_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4),
                        Position(6, 5)]
        board = Board(white_queen, black_queen, [], black_guards)
        game_model = GameModel(board, Color.WHITE)

        assert game_model.is_game_over()
        expected_result = [Winner.WHITE.name, EndgameCondition.SURROUNDED_EMPTY_THRONE.name]
        assert game_model.get_winner() == expected_result

    def test_get_winner_false(self):
        """Tests if the game is not considered over when not in an end position."""
        white_queen = Position(5, 0)
        black_queen = Position(5, 10)
        white_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5),
                        Position(4, 4),
                        Position(5, 4),
                        ]
        black_guards = [Position(6, 5)]
        board = Board(white_queen, black_queen, white_guards, black_guards)
        game_model = GameModel(board, Color.WHITE)

        assert not game_model.is_game_over()
        assert not game_model.get_winner()

    def test_get_winner_false_center_surrounded_no_queen(self):
        """Tests if the game is not considered over when the center hex is
        surrounded by pieces of different colors, but without a queen on the center hex."""
        white_queen = Position(5, 0)
        black_queen = Position(0, 0)
        white_guards = [Position(6, 6),
                        Position(5, 6),
                        Position(4, 5)]
        black_guards = [Position(4, 4),
                        Position(5, 4),
                        Position(6, 5)]
        board = Board(white_queen, black_queen, white_guards, black_guards)
        game_model = GameModel(board, Color.WHITE)

        assert not game_model.is_game_over()
        assert not game_model.get_winner()

class TestValidateMove:
    """Tests the validate_move method of the GameModel class"""
    # General rules
    def test_validate_move_valid_from_default_position(self):
        """Tests if the method returns true on a valid move from the default
        board setup of Agon."""
        game_model = GameModel.make_default_model()
        assert game_model.validate_move(Move.from_string("f1 f2"))

    def test_validate_move_invalid_from_default_position(self):
        """Tests if the method returns false on an invalid move from the default
        board setup of Agon."""
        game_model = GameModel.make_default_model()
        assert not game_model.validate_move(Move.from_string("a2 b2"))

    def test_validate_move_invalid_source_empty(self):
        """Tests if the method returns false on a move from an empty hex."""
        game_model = GameModel.make_default_model()
        assert not game_model.validate_move(Move.from_string("f5 f6"))

    def test_validate_move_invalid_source_wrong_color(self):
        """Tests if the method returns false if a player tries to move an enemy piece."""
        game_model = GameModel(Board(
                        Position(5, 0),
                        Position(5, 10)), Color.BLACK)
        assert not game_model.validate_move(Move.from_string("f1 e1"))

    def test_validate_move_invalid_source_oob(self):
        """Tests if the method returns false on a move from an Out Of Board hex."""
        game_model = GameModel(Board(
                        Position(5, 0),
                        Position(5, 10)), Color.WHITE)
        assert not game_model.validate_move(Move.from_string("h2 h3"))

    def test_validate_move_invalid_dest_occupied(self):
        """Tests if the method returns false on a move to an occupied hex."""
        game_model = GameModel(Board(
                        Position(6, 10),
                        Position(5, 10)), Color.WHITE)
        assert not game_model.validate_move(Move.from_string("g11 f11"))

    def test_validate_move_invalid_dest_oob(self):
        """Tests if the method returns false on a move to an Out Of Board hex."""
        game_model = game_model = GameModel(Board(
                        Position(5, 0),
                        Position(5, 10)), Color.BLACK)
        assert not game_model.validate_move(Move.from_string("f11 e11"))

    def test_validate_move_invalid_same_source_and_dest(self):
        """Tests if the method returns false on a move from an hex to itself."""
        game_model = GameModel.make_default_model()
        assert not game_model.validate_move(Move.from_string("d9 d9"))

    def test_validate_move_valid_sideways_move(self):
        """Tests if the method returns true on a move on the same ring."""
        game_model = GameModel(Board(
                        Position(7, 3),
                        Position(6, 7), [], []), Color.BLACK)
        assert game_model.validate_move(Move.from_string("g8 h8"))
        game_model.change_player()
        assert game_model.validate_move(Move.from_string("h4 i5"))

    def test_validate_move_valid_forward_move(self):
        """Tests if the method returns true on a move toward the center."""
        game_model = GameModel(Board(
                        Position(7, 3),
                        Position(6, 7), [], []), Color.BLACK)
        assert game_model.validate_move(Move.from_string("g8 f7"))
        game_model.change_player()
        assert game_model.validate_move(Move.from_string("h4 h5"))

    def test_validate_move_invalid_backward_move(self):
        """Tests if the method returns false on a move away from the center."""
        game_model = GameModel(Board(
                        Position(3, 2),
                        Position(5, 8), [], []), Color.WHITE)
        assert not game_model.validate_move(Move.from_string("d3 d2"))
        game_model.change_player()
        assert not game_model.validate_move(Move.from_string("f9 g10"))

    def test_validate_move_invalid_distance(self):
        """Tests if the method returns false on a move larger than 1 hex."""
        game_model = GameModel.make_default_model()
        assert not game_model.validate_move(Move.from_string("j5 j7"))
        assert not game_model.validate_move(Move.from_string("d9 f3"))

    # Capture rules
    def test_validate_move_valid_captured_guard_reposition(self):
        """Tests if the method returns true on a valid captured guard reposition."""
        game_model = GameModel(Board(
                        Position(5, 0),
                        Position(7, 4),
                        [Position(7, 5)],
                        [Position(7, 6)]), Color.WHITE)
        assert game_model.validate_move(Move.from_string("h6 a1"))

    def test_validate_move_valid_captured_queen_reposition(self):
        """Tests if the method returns true on a valid captured queen reposition."""
        game_model = GameModel(Board(
                        Position(7, 5),
                        Position(7, 4),
                        [],
                        [Position(7, 6)]), Color.WHITE)
        assert game_model.validate_move(Move.from_string("h6 e8"))

    def test_validate_move_valid_multiple_guards_captured(self):
        """Tests if the method returns true on a valid captured guard reposition
        if there are multiple captured guards."""
        game_model = GameModel(Board(
                            Position(4, 2),
                            Position(5, 10),
                            [Position(4, 4), Position(4, 6)],
                            [Position(4, 3), Position(4, 5)]
                        ), Color.BLACK)
        assert game_model.validate_move(Move.from_string("e6 k8"))
        assert game_model.validate_move(Move.from_string("e4 h3"))

    def test_validate_move_invalid_guard_reposition(self):
        """Tests if the method returns false on an invalid captured guard reposition
        (not on the outer ring of the board)."""
        game_model = GameModel(Board(
                        Position(5, 0),
                        Position(7, 4),
                        [Position(7, 5)],
                        [Position(7, 6)]), Color.WHITE)
        assert not game_model.validate_move(Move.from_string("h6 c2"))

    def test_validate_move_invalid_not_captured_piece_selected(self):
        """Tests if the method returns false if a player tries to move an uncaptured piece
        while they have captured pieces."""
        game_model = GameModel(Board(
                            Position(4, 2),
                            Position(5, 10),
                            [Position(4, 4), Position(4, 6)],
                            [Position(4, 3), Position(4, 5)]
                        ), Color.BLACK)
        assert not game_model.validate_move(Move.from_string("f11 f10"))

    def test_validate_move_invalid_guard_move_while_queen_capture(self):
        """Tests if the method returns false if a player tries to move a captured guard
        while they have a captured queen."""
        game_model = GameModel(Board(
                            Position(4, 2),
                            Position(4, 3),
                            [Position(4, 4), Position(4, 6)],
                            [Position(5, 10), Position(4, 5)]
                        ), Color.BLACK)
        assert not game_model.validate_move(Move.from_string("e6 a1"))
        assert game_model.validate_move(Move.from_string("e4 g7"))

    # Misc rules
    def test_validate_move_invalid_move_on_controlled_hex(self):
        """Tests if the method returns false on a move to an hex controlled by the enemy player."""
        game_model = GameModel(Board(
                            Position(4, 2),
                            Position(4, 7),
                            [Position(4, 4), Position(4, 6)],
                            [Position(3, 3), Position(3, 4)]
                        ), Color.BLACK)
        assert not game_model.validate_move(Move.from_string("d4 e4"))
        assert game_model.validate_move(Move.from_string("d5 e6"))

    def test_validate_move_valid_queen_to_center_move(self):
        """Tests if the method returns true on a queen move to the center hex."""
        game_model = GameModel(Board(
                        Position(5, 4),
                        Position(6, 6)), Color.WHITE)
        assert game_model.validate_move(Move.from_string("f5 f6"))
        game_model.change_player()
        assert game_model.validate_move(Move.from_string("g7 f6"))

    def test_validate_move_invalid_guard_to_center_move(self):
        """Tests if the method returns false on a guard move to the center hex."""
        game_model = GameModel(Board(
                        Position(5, 0),
                        Position(5, 10),
                        [Position(5, 4)],
                        [Position(6, 6)]), Color.WHITE)
        assert not game_model.validate_move(Move.from_string("f5 f6"))
        game_model.change_player()
        assert not game_model.validate_move(Move.from_string("g7 f6"))

class TestGetMoveHistory:
    """Tests the get_move_history method of the GameModel class"""
    # Positive tests
    def test_get_move_history(self):
        """Tests if using the method after playing a few moves gives the correct result."""
        game_model = GameModel.make_default_model()
        game_model.apply_move(Move(Position(5, 0), Position(5, 1)))
        game_model.apply_move(Move(Position(1, 7), Position(0, 6)))
        expected_result = ["O f1-f2 X b8-a7"]

        assert game_model.get_move_history() == expected_result

    def test_get_move_history_empty(self):
        """Tests if using the method while no move has been played returns an empty dictionary."""
        game_model = GameModel.make_default_model()
        assert not game_model.get_move_history()

    def test_get_move_history_odd_amount_of_moves(self):
        """Tests if using the method after an odd amount of moves has been played
        (e.g.: both players played a few turns, then the method is called after white played
        but black didn't yet) gives the correct result."""
        game_model = GameModel.make_default_model()
        game_model.apply_move(Move(Position(7, 10), Position(7, 9)))
        game_model.apply_move(Move(Position(10, 6), Position(9, 5)))

        game_model.apply_move(Move(Position(7, 9), Position(6, 8)))
        expected_result = [
            "O h11-h10 X k7-j6",
            "O h10-g9"]

        assert game_model.get_move_history() == expected_result

    def test_get_move_history_after_capture_reposition(self):
        """Tests if using the method after a capture piece has been repositioned
        gives the correct result."""
        white_queen = Position(2, 2)
        black_queen = Position(2, 4)
        white_guards = [Position(2, 5)]
        black_guards = []
        board = Board(white_queen, black_queen, white_guards, black_guards)
        game_model = GameModel(board)

        game_model.apply_move(Move(Position(2, 2), Position(2, 3)))
        game_model.apply_move(Move(Position(2, 4), Position(8, 7)))
        expected_result = ["O c3-c4 X c5-i8"]

        assert game_model.get_move_history() == expected_result

def test_change_player():
    pos1 = Position(0,0)
    pos2 = Position(0,2)
    board = Board(pos1, pos2)
    model = GameModel(board)

    model.change_player()
    assert model.current_player == Color.BLACK

def test_convert_move():
    model = GameModel(Board(Position(0,0), Position(0,1)))
    move_str = "a1 a10"
    converted_move = model.convert_move(move_str)
    assert isinstance(converted_move, Move)
    assert converted_move.src == Position(0,0)
    assert converted_move.dst == Position(0,9)

def test_apply_move():
    pos1 = Position(0,3)
    pos2 = Position(0,0)
    target = Position(4,4)
    model = GameModel(Board(pos1, pos2))

    # Are the cells correclty occupied?
    assert model.board.is_cell_empty(pos1) is False
    assert model.board.is_cell_empty(pos2) is False

    move_to_apply = Move(pos1, target)
    model.apply_move(move_to_apply)

    # After moving the pos1 cell should be empty
    # The target should be occupied
    assert model.board.is_cell_empty(pos1) is True
    assert model.board.is_cell_empty(target) is False

class TestUndoRedo:
    """Test class for the undo and redo methods of the GameModel class"""
    # Positive tests
    def test_undo_no_move(self):
        """Tests if the method undo do not change the model if there is no move to cancel"""
        game_model = GameModel.make_default_model()
        expected_player = game_model.get_current_player()
        expected_board = game_model.get_board()
        expected_history = game_model.get_move_history()

        game_model.undo()
        assert game_model.get_current_player() == expected_player
        assert game_model.get_board() == expected_board
        assert game_model.get_move_history() == expected_history

    def test_redo_no_move(self):
        """Tests if the method redo do not change the model if there is no move to replay"""
        game_model = GameModel.make_default_model()
        expected_player = game_model.get_current_player()
        expected_board = game_model.get_board()
        expected_history = game_model.get_move_history()

        game_model.redo()
        assert game_model.get_current_player() == expected_player
        assert game_model.get_board() == expected_board
        assert game_model.get_move_history() == expected_history

    def test_undo_one_move(self):
        """Tests if the method undo successfuly cancels a single move that was played"""
        game_model = GameModel.make_default_model()
        expected_player = game_model.get_current_player()
        expected_board = game_model.get_board()
        expected_history = game_model.get_move_history()

        game_model.apply_move(Move.from_string("f1 f2"))
        game_model.undo()
        assert game_model.get_current_player() == expected_player
        assert game_model.get_board() == expected_board
        assert game_model.get_move_history() == expected_history

    def test_redo_one_move(self):
        """Tests if the method redo successfuly replays a single move that was played"""
        game_model = GameModel.make_default_model()
        game_model.apply_move(Move.from_string("f1 f2"))
        expected_player = game_model.get_current_player()
        expected_board = game_model.get_board()
        expected_history = game_model.get_move_history()

        game_model.undo()
        game_model.redo()
        assert game_model.get_current_player() == expected_player
        assert game_model.get_board() == expected_board
        assert game_model.get_move_history() == expected_history

    def test_undo_once_multiple_moves(self):
        """Tests if the method undo cancels a single move
        if used once after playing multiple moves"""
        game_model = GameModel.make_default_model()
        game_model.apply_move(Move.from_string("f1 f2"))
        expected_player = game_model.get_current_player()
        expected_board = game_model.get_board()
        expected_history = game_model.get_move_history()
        game_model.apply_move(Move.from_string("j11 i10"))

        game_model.undo()
        assert game_model.get_current_player() == expected_player
        assert game_model.get_board() == expected_board
        assert game_model.get_move_history() == expected_history

    def test_redo_once_multiple_moves(self):
        """Tests if the method redo replays a single move
        if used once after playing multiple moves"""
        game_model = GameModel.make_default_model()
        game_model.apply_move(Move.from_string("f1 f2"))
        expected_player = game_model.get_current_player()
        expected_board = game_model.get_board()
        expected_history = game_model.get_move_history()
        game_model.apply_move(Move.from_string("j11 i10"))

        game_model.undo()
        game_model.undo()
        game_model.redo()
        assert game_model.get_current_player() == expected_player
        assert game_model.get_board() == expected_board
        assert game_model.get_move_history() == expected_history

    def test_undo_multiple_moves(self):
        """Tests if the undo method is able to cancel all moves
        that were played since the start of the game if called enough"""

    def test_redo_multiple_moves(self):
        """Tests if the redo method is able to replays all moves
        that were undone since the last move played if called enough"""

    def test_undo_after_redo(self):
        """Tests if the undo method is able to cancle a move that was just
        replayed using redo"""
        game_model = GameModel.make_default_model()
        game_model.apply_move(Move.from_string("f1 f2"))
        expected_player = game_model.get_current_player()
        expected_board = game_model.get_board()
        expected_history = game_model.get_move_history()
        game_model.apply_move(Move.from_string("j11 i10"))

        game_model.undo()
        game_model.redo()
        game_model.undo()
        assert game_model.get_current_player() == expected_player
        assert game_model.get_board() == expected_board
        assert game_model.get_move_history() == expected_history

    def test_redo_move_played_after_undo(self):
        """Tests if the redo method doesn't change the state of the game
        if a move was played since the last call of undo"""
        game_model = GameModel.make_default_model()
        game_model.apply_move(Move.from_string("f1 f2"))
        game_model.apply_move(Move.from_string("j11 i10"))

        game_model.undo()
        game_model.apply_move(Move.from_string("h3 g3"))
        expected_player = game_model.get_current_player()
        expected_board = game_model.get_board()
        expected_history = game_model.get_move_history()
        game_model.redo()
        assert game_model.get_current_player() == expected_player
        assert game_model.get_board() == expected_board
        assert game_model.get_move_history() == expected_history


def test_get_board_full():
    # displaying the default board
    w_queen = Position.from_int(WHITE_QUEEN)
    b_queen = Position.from_int(BLACK_QUEEN)

    w_guards, b_guards = [], []
    for cell_id in WHITE_GUARDS:
        w_guards.append(Position.from_int(cell_id))
    for cell_id in BLACK_GUARDS:
        b_guards.append(Position.from_int(cell_id))

    default_board = Board(w_queen, b_queen, w_guards, b_guards)
    model = GameModel(default_board)

    board_as_string = model.get_board()
    assert board_as_string == DEFAULT_BOARD_STR

def test_get_board_simple():
    pos1 = Position(0,3)
    pos2 = Position(0,0)
    model = GameModel(Board(pos1, pos2))
    board_as_string = model.get_board()

    # the board should be a string of 121 characters
    assert len(board_as_string) == 121
    # the board should contain the two pieces
    assert board_as_string.count('Q') == 1
    assert board_as_string.count('q') == 1
    nb_pieces = 2
    nb_playable_cells = 91
    nb_walls = 121 - nb_playable_cells
    nb_empty_cells = nb_playable_cells - nb_pieces
    # the rest of the board should be empty
    assert board_as_string.count('_') == nb_empty_cells
    # count the nb of walls
    assert board_as_string.count('#') == nb_walls
    # check if the positions of the q and Q in the string are fit for the vue's specs
    assert board_as_string.index('Q') == 120 - 11 + 4

class TestLoadGame:
    """Test class for the load_game_from_file method of the GameModel class"""
    def test_load_game_default(self):
        """Test if method load_game_from_file creates a game model equal to the default game model
        if used on a save from the default game model"""
        default_gm = GameModel.make_default_model()
        gm_from_file = GameModel.load_game_from_file("tests/test_save_board_default.txt")
        assert gm_from_file.get_board() == default_gm.get_board()

    def test_load_game_different(self):
        """Tests if method load_game_from_file creates the correct game model if used on
        a save different from the default model"""
        gm_from_file = GameModel.load_game_from_file("tests/test_save.txt")
        expected_outcome = "#####_X__O_####O_____X###________##X_______O#__________"
        expected_outcome += "Q_________q__________#X_______O##________###_O____X####__X_O_#####"
        assert gm_from_file.get_board() == expected_outcome

    def test_load_game_history(self):
        """Tests if method load_game_from_file also load the game history when used on a save
        with a history"""
        gm_from_file = GameModel.load_game_from_file("tests/test_save_history.txt")
        expected_board = "#####_X__O_####O_____X###________##________O#_X_______X"
        expected_board += "Q_________q________O_#X________##________###_O_O__X####______#####"
        expected_history = ["O b1-b2 X a2-b3", "O a5-b5 X h3-g3", "O b5-b4 X b3-g11", "O d9-e9"]
        expected_player = "X"
        assert gm_from_file.get_board() == expected_board
        assert gm_from_file.get_move_history() == expected_history
        assert gm_from_file.get_current_player() == expected_player

    def test_load_game_history_invalid(self):
        """Tests if method load_game_from_file also load the game history correctly when
        used on a save with a history containing bad inputs"""
        gm_from_file = GameModel.load_game_from_file("tests/test_save_history_incorrect.txt")
        expected_board = "#####_X__O_####O_____X###________##________O#_X_______X"
        expected_board += "Q_________q________O_#X________##________###_O_O__X####______#####"
        expected_history = ["O b1-b2 X b5-b4", "O b3-g11"]
        expected_player = "X"
        assert gm_from_file.get_board() == expected_board
        assert gm_from_file.get_move_history() == expected_history
        assert gm_from_file.get_current_player() == expected_player

    def test_load_game_invalid(self):
        """Tests if method load_game_from_file raises an exception when used
        on a save with no reading privilege"""
        with pytest.raises(SystemExit):
            GameModel.load_game_from_file("agon_project/saves/test_save_privileges_too_high.txt")

    def test_load_game_no_file(self):
        """Tests if method load_game_from_file raises an exception when used on a
        save file that doesn't exist"""
        with pytest.raises(SystemExit):
            GameModel.load_game_from_file("aa")

class TestRestartGame:
    """Test class for the restart_game method of the GameModel class"""
    def test_restart_game_no_move(self):
        """Tests if method restart_game doesn't change a GameModel that hasn't been changed
        up until the method call"""
        game_model = GameModel.make_default_model()
        expected_board = game_model.get_board()
        expected_history = game_model.get_move_history()
        expected_player = game_model.get_current_player()
        game_model.restart_game()
        assert game_model.get_board() == expected_board
        assert game_model.get_move_history() == expected_history
        assert game_model.get_current_player() == expected_player

    def test_restart_game_multiple_moves(self):
        """Tests if method restart_game resets all part of the GameModel when called
        on a GameModel that was modified"""
        game_model = GameModel.make_default_model()
        expected_board = game_model.get_board()
        expected_history = game_model.get_move_history()
        expected_player = game_model.get_current_player()

        game_model.apply_move(Move.from_string("b1 b2"))
        game_model.apply_move(Move.from_string("h3 g3"))
        game_model.apply_move(Move.from_string("d9 e9"))

        game_model.restart_game()
        assert game_model.get_board() == expected_board
        assert game_model.get_move_history() == expected_history
        assert game_model.get_current_player() == expected_player

def test_get_hint():
    """Tests if get_hint returns something when used on the default GameModel"""
    game_model = GameModel.make_default_model()
    assert game_model.get_hint() != "No valid moves available"

def test_get_hint_no_move():
    """Tests if get_hint returns the correct string when used on a GameModel with no
    move for the current player"""
    game_model = GameModel(Board(Position(5, 5), Position(0, 1)))
    assert game_model.get_hint() == "No valid moves available"
