from agon_project.model.Moves.Move import Move
from agon_project.model.Color import Color
from agon_project.model.Board import Board
from agon_project.model.Moves.Position import Position
from agon_project.model.Constants import *
from agon_project.model.GameModel import GameModel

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

def test_get_board():
    # simple test
    model = GameModel(Board(Position(0,0), Position(10,10)))
    str = model.get_board()
    assert str[0] == "Q" # white queen
    assert str[-1] == "q" # black queen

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
    for i in WHITE_GUARDS:
        assert board_as_string[i] == "X" # white guards
    for i in BLACK_GUARDS:
        assert board_as_string[i] == "O" # guards
    for i in UNPLAYABLE_CELLS:
        assert board_as_string[i] == "#"
    assert board_as_string[WHITE_QUEEN] == "Q"
    assert board_as_string[BLACK_QUEEN] == "q"

