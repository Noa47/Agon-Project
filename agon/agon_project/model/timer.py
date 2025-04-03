import time
import threading
from agon_project.model.game_status import EndgameCondition, Winner
class Timer:
    """
    This class serves as as a countdown mechanism for the blitz mode of our Agon game.
    Call start_timer_thread to begin the default countdown (starting with white first)
    Calling change_turn will pause the current player's clock and the other's player clock will start
    The clock ticks until it reaches 0
    The countdown is run on a separate thread
    """
    def __init__(self, seconds=600, turn = 'white'):
        """
        Constructor takes the amount of seconds as an argument for the coundown of both players clocks
        Using seconds in the timer class instead of minutes allow for faster testing

        :param seconds: amount of seconds for the countdown
        :param current_turn: the player the timer should start with
        """
        self.time_limit = seconds
        self.time_remaining = {
            'white': seconds,
            'black': seconds
        }
        self.current_turn = turn
        self._game_over = False
        self.lock = threading.Lock()  # Add a lock for thread safety
        self.timer_thread = None  # Track the timer thread

    def is_game_over(self):
        """
        Returns true if one of the two players time has reached 0
        """
        if self.time_remaining['white'] <= 0 or self.time_remaining['black'] <= 0:
            return True
        return False

    def start_timer(self) -> None:
        """
        When called, it will start the timer's countdown of the current player until it reaches 0.
        Every second the remaining time of the current player is reduced.
        """
        self.timer_thread = threading.current_thread()  # Store the current thread reference
        while not self._game_over and self.time_remaining[self.current_turn] > 0:
            with self.lock:
                self.time_remaining[self.current_turn] -= 1
            time.sleep(1)
        self._game_over = True
        self.timer_thread = None  # Reset the thread reference when done
        return

    def start_timer_thread(self) -> None:
        """
        Starts the timer in a separate thread
        """
        with self.lock:
            if self.timer_thread is None or not self.timer_thread.is_alive():
                self.timer_thread = threading.Thread(target=self.start_timer)
                self.timer_thread.daemon = True  # Allows the thread to exit when the program exits
                self.timer_thread.start()
            else:
                print("Timer is already running.")

    def switch_turn(self) -> None:
        """
        Pauses the timer that is currently running, starts the other player's timer
        """
        with self.lock:
            self.current_turn = 'black' if self.current_turn == 'white' else 'white'

    def get_winner(self) -> list[str]:
        """
        :return: A list containing the winner and the endgame condition
        :rtype: list[str]
        """
        if self.time_remaining['white'] == 0 :
            return [Winner.BLACK.name, EndgameCondition.TIMEOUT.name]
        elif self.time_remaining['black'] == 0 :
            return [Winner.WHITE.name, EndgameCondition.TIMEOUT.name]
        return [Winner.NONE.name, EndgameCondition.GAME_STILL_IN_PROGRESS.name]

    def get_time(self, player : str) -> int:
        """
        :param player: The player whose remaining time to return
        :type player: str
        :raises ValueError: If the player is not 'white' or 'black'
        :return: The remaining time in seconds for the specified player
        """
        if player not in ['white', 'black']:
            raise ValueError("Player must be 'white' or 'black'")
        return self.time_remaining.get(player, None)
    
    def restart(self) -> None:
        """
        Resets the timer to the default settings and ensures no existing thread is running.
        After calling restart, call thread_start again because it resets the thread reference
        """
        with self.lock:
            self._game_over = True  # Stop any running timer
            self.timer_thread.join()  # Wait for the thread to finish
            self.time_remaining = {
                'white': self.time_limit,
                'black': self.time_limit
            }
            self.current_turn = 'white'
            self._game_over = False
            self.timer_thread = None  # Reset the thread reference

