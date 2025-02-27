from agon_project.model.moves.move import Move
from agon_project.model.color import Color
from agon_project.model.board import Board
from agon_project.model.moves.position import Position
from agon_project.model.constants import *
from agon_project.model.game_model import GameModel

def test_get_current_player():
    pos1 = Position(0,0)
    pos2 = Position(0,2)
    b = Board(pos1, pos2)
    model = GameModel(b)
    actual_cur_player = model.get_current_player()
    expected_cur_player = Color.WHITE
    assert actual_cur_player == expected_cur_player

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
