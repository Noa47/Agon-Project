import pytest
import time
from agon_project.model.timer import Timer

AMOUNT_OF_SECONDS = 10

@pytest.fixture
def timer():
    """
    Fixture to create a Timer instance for testing.
    """
    return Timer(seconds=AMOUNT_OF_SECONDS)  # Use a short timer for testing

def test_initial_state(timer):
    """
    Test the initial state of the Timer.
    """
    assert timer.time_remaining['white'] == AMOUNT_OF_SECONDS
    assert timer.time_remaining['black'] == AMOUNT_OF_SECONDS
    assert timer.current_turn == 'white'
    assert not timer._game_over
    assert timer.timer_thread is None  # No thread should be running initially

def test_start_timer_thread(timer):
    """
    Test that the timer starts and counts down correctly.
    """
    assert timer.time_remaining['white'] == AMOUNT_OF_SECONDS
    timer.start_timer_thread()
    assert timer.timer_thread is not None  # A thread should be running
    time.sleep(2)  # Wait for 2 seconds
    assert timer.time_remaining['white'] < AMOUNT_OF_SECONDS
    timer._game_over = True  # Stop the timer

def test_switch_turn(timer):
    """
    Test that switching turns works correctly.
    """
    assert timer.current_turn == 'white'
    timer.switch_turn()
    assert timer.current_turn == 'black'
    timer.switch_turn()
    assert timer.current_turn == 'white'

def test_restart(timer):
    """
    Test that the timer restarts correctly.
    """
    timer.start_timer_thread()
    time.sleep(2)  # Let the timer run for 2 seconds
    timer.switch_turn()
    assert timer.current_turn == 'black'
    assert timer.timer_thread is not None
    timer.restart()
    assert timer.time_remaining['white'] == AMOUNT_OF_SECONDS
    assert timer.time_remaining['black'] == AMOUNT_OF_SECONDS
    assert timer.current_turn == 'white'
    assert timer.timer_thread is None
    assert not timer._game_over

def test_get_winner(timer):
    """
    Test that the correct winner is returned when a player's time runs out.
    """
    timer.time_remaining['white'] = 0
    assert timer.get_winner() == ['BLACK', 'TIMEOUT']
    timer.time_remaining['white'] = AMOUNT_OF_SECONDS
    timer.time_remaining['black'] = 0
    assert timer.get_winner() == [ 'WHITE', 'TIMEOUT']
    timer.time_remaining['white'] = AMOUNT_OF_SECONDS
    timer.time_remaining['black'] = AMOUNT_OF_SECONDS
    assert timer.get_winner() == ['NONE', 'GAME_STILL_IN_PROGRESS']

def test_get_time(timer):
    """
    Test that the correct time is returned for each player.
    """
    assert timer.get_time('white') == AMOUNT_OF_SECONDS
    assert timer.get_time('black') == AMOUNT_OF_SECONDS
    with pytest.raises(ValueError):
        timer.get_time('invalid_player')

def test_single_thread(timer):
    """
    Test that only one thread is created when starting the timer multiple times.
    """
    timer.start_timer_thread()
    first_thread = timer.timer_thread
    timer.start_timer_thread()  # Attempt to start another thread
    assert first_thread == timer.timer_thread
    timer._game_over = True  # Stop the timer

