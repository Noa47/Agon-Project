import pytest
import time
from agon_project.model.timer import Timer

DELTA = 10
SLEEP_DURATION = 0.2

@pytest.fixture
def timer():
    """
    Fixture to create a Timer instance for testing.
    """
    return Timer(seconds=DELTA)  # Use a short timer for testing

def test_initial_state(timer):
    """
    Test the initial state of the Timer.
    """
    assert timer.time_limit == DELTA 
    assert timer.time_remaining['white'] == DELTA
    assert timer.time_remaining['black'] == DELTA
    assert timer.current_turn == 'white'
    assert timer.last_action_time is None
    

def test_start_timer(timer):
    """
    Test that the timer starts and counts down correctly.
    """
    timer.start_timer()
    start = time.time()
    time.sleep(SLEEP_DURATION)  # Wait for a bit
    timer.switch_turn()
    end = time.time()
    # White should have decremented
    assert timer.time_remaining['white'] ==  DELTA- round(end - start, 1)
    # Black is unchanged
    assert timer.time_remaining['black'] == DELTA

def test_switch_turn(timer):
    """
    Test that switching turns works correctly.
    """
    timer.start_timer()
    assert timer.current_turn == 'white'
    timer.switch_turn()
    assert timer.current_turn == 'black'
    time.sleep(SLEEP_DURATION)
    timer.switch_turn()
    assert timer.current_turn == 'white'

def test_restart(timer):
    """
    Test that the timer restarts correctly.
    """
    timer.start_timer()
    assert timer.current_turn == 'white'
    assert timer.time_remaining['white'] == DELTA
    assert timer.time_remaining['black'] == DELTA
    time.sleep(SLEEP_DURATION)  
    timer.switch_turn()
    assert timer.current_turn == 'black'
    assert timer.time_remaining['white'] != DELTA
    time.sleep(0.1)
    timer.switch_turn()
    assert timer.current_turn == 'white'
    assert timer.time_remaining['black'] != DELTA
    timer.restart()
    assert timer.current_turn == 'white'
    assert timer.time_remaining['white'] == DELTA
    assert timer.time_remaining['black'] == DELTA

def test_get_winner(timer):
    """
    Test that the correct winner is returned when a player's time runs out.
    """
    timer.time_remaining['white'] = 0
    assert timer.get_winner() == ['BLACK', 'TIMEOUT']
    timer.time_remaining['white'] = DELTA
    timer.time_remaining['black'] = 0
    assert timer.get_winner() == [ 'WHITE', 'TIMEOUT']
    timer.time_remaining['white'] = DELTA
    timer.time_remaining['black'] = DELTA
    assert timer.get_winner() == ['NONE', 'GAME_STILL_IN_PROGRESS']

def test_get_time(timer):
    """
    Test that the correct time is returned for each player.
    """
    assert timer.get_time('white') == DELTA
    assert timer.get_time('black') == DELTA
    with pytest.raises(ValueError):
        timer.get_time('invalid_player')
    timer.start_timer()
    time.sleep(SLEEP_DURATION)
    timer.switch_turn()
    assert timer.get_time('white') == DELTA - SLEEP_DURATION


def test_is_game_over(timer):
    """
    Test that the game over condition is checked correctly.
    """
    assert not timer.is_game_over()
    timer.time_remaining['white'] = 0
    assert timer.is_game_over()
    timer.time_remaining['white'] = DELTA
    timer.time_remaining['black'] = 0
    assert timer.is_game_over()
