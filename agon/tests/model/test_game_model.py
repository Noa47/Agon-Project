import pytest
from unittest.mock import Mock, patch
from agon_project.model.GameModel import GameModel
from agon_project.model.Color import Color
from agon_project.model.Moves.Move import Move
from agon_project.model.Board import Board

@pytest.fixture
def game_model():
    mock_board = Mock()
    # Define all required methods
    mock_board.is_wall = Mock()
    mock_board.is_empty = Mock()
    mock_board.get_piece = Mock()
    mock_board.move_piece = Mock()
    mock_board.is_piece_of_correct_color = Mock()
    return GameModel(mock_board)

def test_constructor(game_model):
    assert game_model.current_player == Color.WHITE
    assert isinstance(game_model.board, Mock)

def test_change_player(game_model):
    game_model.change_player()
    assert game_model.current_player == Color.BLACK
    game_model.change_player()
    assert game_model.current_player == Color.WHITE

def test_get_current_player(game_model):
    assert game_model.get_current_player() == Color.WHITE
    game_model.change_player()
    assert game_model.get_current_player() == Color.BLACK

def test_is_game_over(game_model):
    assert game_model.is_game_over() == False

def test_validate_move(game_model):
    move = Mock(spec=Move)
    move.get_src.return_value = (1, 1)
    move.get_dst.return_value = (2, 2)

    # Test valid move
    game_model.board.is_piece_of_correct_color.return_value = True
    game_model.board.is_empty.return_value = True
    assert game_model.validate_move(move) == True

    # Test incorrect color
    game_model.board.is_piece_of_correct_color.return_value = False
    assert game_model.validate_move(move) == False

    # Test same src and dst
    move.get_src.return_value = (2, 2)
    move.get_dst.return_value = (2, 2)
    game_model.board.is_piece_of_correct_color.return_value = True
    assert game_model.validate_move(move) == False

    # Test non-empty destination
    move.get_src.return_value = (1, 1)
    move.get_dst.return_value = (3, 3)
    game_model.board.is_piece_of_correct_color.return_value = True
    game_model.board.is_empty.return_value = False
    assert game_model.validate_move(move) == False

def test_apply_move(game_model):
    move = Mock(spec=Move)
    move.get_src.return_value = (1, 1)
    move.get_dst.return_value = (2, 2)

    game_model.apply_move(move)
    game_model.board.move_piece.assert_called_once_with((1, 1), (2, 2), game_model.current_player)

def test_convert_move(game_model):
    with pytest.raises(NotImplementedError):
        game_model.convert_move("e2e4")

def test_get_board(game_model):
    # Setup mock board responses
    game_model.board.is_wall.side_effect = lambda pos: pos == (0, 0)
    game_model.board.is_empty.side_effect = lambda pos: pos in {(1, 1), (5, 5)}

    # Define mock pieces
    mock_queen = Mock()
    mock_queen.name = "Queen"
    mock_queen.color = Color.WHITE

    mock_guard = Mock()
    mock_guard.name = "Guard"
    mock_guard.color = Color.BLACK

    mock_pawn = Mock()
    mock_pawn.name = "Pawn"
    mock_pawn.color = Color.WHITE

    # Return None for positions not explicitly defined
    game_model.board.get_piece.side_effect = lambda pos: {
        (2, 2): mock_queen,
        (3, 3): mock_guard,
        (4, 4): mock_pawn
    }.get(pos, Mock(name="Unknown", color=Color.WHITE)) # Default mock

    board_str = game_model.get_board()

    # Check specific positions
    assert board_str[0] == '#'   # Wall at (0,0)
    assert board_str[11*1 + 1] == '_'   # Empty at (1,1)
    assert board_str[11*2 + 2] == 'Q'   # White Queen at (2,2)
    assert board_str[11*3 + 3] == 'O'   # Black Guard at (3,3)
    assert board_str[11*4 + 4] == '?'   # "Pawn" is not a recognized type, so falls to '?'