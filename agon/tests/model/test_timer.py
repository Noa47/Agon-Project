import pytest
import time
from agon_project.model.timer import Timer

@pytest.fixture
def timer():
    """
    Fixture to create a Timer instance for testing.
    """
    return Timer(time_per_player_seconds=5)  # Use a short timer for testing

def test_initial_state(timer):
    """
    Test the initial state of the Timer.
    """
    assert timer.time_remaining['white'] == 5
    assert timer.time_remaining['black'] == 5
    assert timer.current_turn == 'white'
    assert not timer._game_over

def test_start_timer_thread(timer):
    """
    Test that the timer starts and counts down correctly.
    """
    assert timer.timer_thread is None  # No thread should be running initially
    assert timer.time_remaining['white'] == 5
    timer.start_timer_thread()
    time.sleep(2)  # Wait for 2 seconds
    assert timer.time_remaining['white'] < 5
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
    timer.restart()
    assert timer.time_remaining['white'] == 5
    assert timer.time_remaining['black'] == 5
    assert timer.current_turn == 'white'
    assert not timer._game_over

def test_get_winner(timer):
    """
    Test that the correct winner is returned when a player's time runs out.
    """
    timer.time_remaining['white'] = 0
    assert timer.get_winner() == ['BLACK', 'TIMEOUT']
    timer.time_remaining['white'] = 5
    timer.time_remaining['black'] = 0
    assert timer.get_winner() == [ 'WHITE', 'TIMEOUT']
    timer.time_remaining['white'] = 5
    timer.time_remaining['black'] = 5
    assert timer.get_winner() == ['NONE', 'GAME_STILL_IN_PROGRESS']

def test_get_time(timer):
    """
    Test that the correct time is returned for each player.
    """
    assert timer.get_time('white') == 5
    assert timer.get_time('black') == 5
    assert timer.get_time('invalid_player') is None

def test_single_thread(timer):
    """
    Test that only one thread is created when starting the timer multiple times.
    """
    timer.start_timer_thread()
    first_thread = timer.timer_thread
    timer.start_timer_thread()  # Attempt to start another thread
    assert first_thread == timer.timer_thread
    timer._game_over = True  # Stop the timer

