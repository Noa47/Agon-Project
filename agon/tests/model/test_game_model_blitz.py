from agon_project.model.moves.move import Move
from agon_project.model.color import Color
from agon_project.model.board import Board
from agon_project.model.moves.position import Position
from agon_project.constants import (WHITE_QUEEN, BLACK_QUEEN, WHITE_GUARDS,
                                    BLACK_GUARDS, DEFAULT_BOARD_STR)
from agon_project.model.game_model_blitz import GameModelBlitz
from agon_project.model.game_model import GameModel
from agon_project.model.game_status import EndgameCondition, Winner

from agon_project.model.timer import Timer
import pytest
import time


GAME_WINNING_STR = "#####______####__XX_q_###________##_X_______#____OO________OQO________OO____#__X__X___##___X____###_______####______#####"

def test_instanciation():
    # Am we making an object of the correct class?
    model = GameModelBlitz.make_model(1)
    assert isinstance(model, GameModelBlitz)

def test_timer_runs_when_blitz_model_created():
    model = GameModelBlitz.make_model(10) # 10 Seconds timer
    assert model.timer.get_time('white') ==  10 # 
    model.start_countdown()
    time.sleep(1)
    assert model.timer.get_time('white') != 10
    assert model.timer.get_time('black') == 10


def test_change_player_positive():
    # Does calling the model's change player method also changes the clock?
    model = GameModelBlitz.make_model()
    assert model.current_player == Color.WHITE
    assert model.timer.current_turn == "white"
    model.change_player()
    assert model.current_player == Color.BLACK
    assert model.timer.current_turn == 'black'

def test_is_game_over_time():
    # When time is passed, should encounter game over
    model = GameModelBlitz.make_model(time_limit_seconds=1) 
    model.start_countdown()
    time.sleep(2)
    assert model.timer.is_game_over() is True
    assert model.is_game_over() is True

    # when given a game that is won, even if there still is time, should be game over

def test_is_game_over_from_piece_position():
    board = Board.initialise_from_string(GAME_WINNING_STR)
    # is game over works when we specify correctly the turn of the current player in the constructor
    model = GameModelBlitz(board, time_in_seconds=100, current_player=Color.BLACK)
    assert model.is_game_over() is True
    assert model.timer.is_game_over() is False

def test_restart_game():
    b = Board.initialise_from_string(GAME_WINNING_STR)
    m = GameModelBlitz(b, 100, Color.BLACK)
    assert m.is_game_over() is True
    assert m.timer.current_turn == 'black'

    # After restarting the game the state of the model should change
    m.restart_game()
    assert m.is_game_over() is False
    assert m.timer.current_turn == "white"


def test_get_winner():
    # Controlled throne reached while there is still time
    board = Board.initialise_from_string(GAME_WINNING_STR)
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