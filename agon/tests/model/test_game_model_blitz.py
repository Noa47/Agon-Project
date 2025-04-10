from agon_project.model.color import Color
from agon_project.model.board import Board
from agon_project.model.game_model_blitz import GameModelBlitz
from agon_project.model.game_status import EndgameCondition, Winner
import time
import pytest

# Following is a game state where white reached victory after making a move. Current turn has to be set to black
GAME_WHITE_WON = "#####______####__XX_q_###________##_X_______#____OO________OQO________OO____#__X__X___##___X____###_______####______#####" 

def test_instanciation():
    # Am we making an object of the correct class?
    model = GameModelBlitz.make_default_model(1)
    assert isinstance(model, GameModelBlitz)

def test_timer_runs_when_blitz_model_created():
    model = GameModelBlitz.make_default_model(10) # 10 Seconds timer
    assert model.timer.get_time('white') ==  10 
    assert model.timer.last_action_time is not None # Check that last action time is instanciated

def test_change_player_positive():
    # Does calling the model's change player method also changes the clock?
    model = GameModelBlitz.make_default_model()
    assert model.current_player == Color.WHITE
    assert model.timer.current_turn == "white"
    model.change_player()
    assert model.current_player == Color.BLACK
    assert model.timer.current_turn == 'black'

def test_is_game_over_time():
    # Does the game end when the time runs out?
    model = GameModelBlitz.make_default_model(1) # 1 seconds timer
    assert model.timer.get_time('white') == 1
    time.sleep(1.1) # Wait for the timer to run out
    model.change_player()
    assert model.timer.get_time('white') <= 0
    assert model.is_game_over() is True

def test_is_game_over_from_piece_position():
    board = Board.initialise_from_string(GAME_WHITE_WON)
    # is game over works when we specify correctly the turn of the current player in the constructor
    model = GameModelBlitz(board, time_in_seconds=100, current_player=Color.BLACK)
    assert model.is_game_over() is True
    assert model.timer.is_game_over() is False

def test_restart_game():
    b = Board.initialise_from_string(GAME_WHITE_WON)
    m = GameModelBlitz(b, 100, Color.BLACK)
    assert m.is_game_over() is True
    assert m.timer.current_turn == 'black'

    # After restarting the game the state of the model should change
    m.restart_game()
    assert m.is_game_over() is False
    assert m.timer.current_turn == "white"


def test_get_winner():
    # Controlled throne reached while there is still time
    board = Board.initialise_from_string(GAME_WHITE_WON)
    model = GameModelBlitz(board, 100, Color.BLACK)
    assert model.is_game_over() is True
    expected_result = [Winner.WHITE.name, EndgameCondition.CONTROLLED_THRONE.name]
    assert model.get_winner() == expected_result

    # There is still time and controlled throne not reached
    model.restart_game()
    assert model.get_winner() == []

    # Out of time and controlled throne not reached
    model.timer.time_remaining['white'] = 0
    assert model.timer.is_game_over() is True
    assert model.is_game_over() is True
    expected_result = [Winner.BLACK.name, EndgameCondition.TIMEOUT.name]
    assert model.get_winner() == expected_result

    # Out of time and player reached controlled throne
    model.timer.time_remaining['white'] = -5

def test_edge_case_get_winner():
    # white reached victory but too late, no more time, so black should win by timeout
    board = Board.initialise_from_string(GAME_WHITE_WON)
    winning_game = GameModelBlitz(board, 100, Color.BLACK)
    winning_game.timer.time_remaining['white'] = -5
    assert winning_game.is_game_over() is True
    expected_result = [Winner.BLACK.name, EndgameCondition.TIMEOUT.name]
    assert winning_game.get_winner() == expected_result

    # same thing for black ? 
    board2 = Board.initialise_from_string('#####O_____####_______###________##______O__#_O__XX_OO_Q___XqX________XX____#_________##______O_###_______####______#####')
    game_black_wins = GameModelBlitz(board2, 1, Color.WHITE)
    game_black_wins.timer.time_remaining['black'] = -6
    assert game_black_wins.is_game_over() is True
    expected_result = [Winner.WHITE.name, EndgameCondition.TIMEOUT.name]
    assert game_black_wins.get_winner() == expected_result
    