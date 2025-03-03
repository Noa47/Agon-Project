from agon_project.model.moves.move import Move
from agon_project.model.color import Color
from agon_project.model.board import Board
from agon_project.model.moves.position import Position
from agon_project.constants import *
from agon_project.model.game_model import GameModel

def test_get_current_player():
    pos1 = Position(0,0)
    pos2 = Position(0,2)
    b = Board(pos1, pos2)
    model = GameModel(b)
    actual_cur_player = model.get_current_player()
    expected_cur_player = Color.WHITE
    assert actual_cur_player == expected_cur_player

class TestGetMoveHistory:
    """Tests the get_move_history method of the Board class"""
    # Positive tests
    def test_get_move_history(self):
        """Tests if using the method after playing a few moves gives the correct result."""
        gm = GameModel.make_default_model()
        gm.apply_move(Move(Position(5, 0), Position(5, 1)))
        gm.apply_move(Move(Position(1, 7), Position(0, 6)))
        expected_result = {0 : "O f1-f2 X b7-b6"}

        assert gm.get_move_history() == expected_result

    def test_get_move_history_empty(self):
        """Tests if using the method while no move has been played returns an empty dictionary."""
        gm = GameModel.make_default_model()
        assert not gm.get_move_history()

    def test_get_move_history_odd_amount_of_moves(self):
        """Tests if using the method after an odd amount of moves has been played 
        (e.g.: both players played a few turns, then the method is called after white played
        but black didn't yet) gives the correct result."""
        gm = GameModel.make_default_model()
        gm.apply_move(Move(Position(7, 10), Position(7, 9)))
        gm.apply_move(Move(Position(10, 6), Position(9, 5)))

        gm.apply_move(Move(Position(7, 9), Position(6, 8)))
        expected_result = {
            0 : "O h11-h10 X k7-j6",
            1 : "O h10-j9"
        }

        assert gm.get_move_history() == expected_result

    def test_get_move_history_after_capture_reposition(self):
        """Tests if using the method after a capture piece has been repositioned
        gives the correct result."""
        white_queen = Position(2, 2)
        black_queen = Position(2, 4)
        white_guards = [Position(2, 5)]
        black_guards = []
        b = Board(white_queen, black_queen, white_guards, black_guards)
        gm = GameModel(b)

        gm.apply_move(Move(Position(2, 2), Position(2, 3)))
        gm.apply_move(Move(Position(2, 4), Position(8, 7)))
        expected_result = {0 : "O c4-c5 X c6-i6"}

        assert gm.get_move_history() == expected_result

def test_change_player():
    pos1 = Position(0,0)
    pos2 = Position(0,2)
    b = Board(pos1, pos2)
    model = GameModel(b)

    model.change_player()
    assert model.current_player == Color.BLACK

def test_is_game_over():
    #TODO
    pass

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
    pass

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
