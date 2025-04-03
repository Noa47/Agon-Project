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
    def __init__(self, time_per_player_seconds=600, current_turn = 'white'):
        """
        Constructor takes the amount of seconds as an argument for the coundown of both players clocks
        Using seconds in the timer class instead of minutes allow for faster testing
        """
        self.time_limit = time_per_player_seconds
        self.time_remaining = {
            'white': time_per_player_seconds,
            'black': time_per_player_seconds
        }
        self.current_turn = current_turn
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

    def __start_timer(self):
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

    def start_timer_thread(self):
        """
        Starts the timer in a separate thread if no thread is already running.
        """
        with self.lock:
            if self.timer_thread is None or not self.timer_thread.is_alive():
                self.timer_thread = threading.Thread(target=self.__start_timer)
                self.timer_thread.daemon = True  # Allows the thread to exit when the program exits
                self.timer_thread.start()
            else:
                print("Timer is already running.")

    def switch_turn(self):
        """
        Pauses the timer that is currently running, starts the other timer
        """
        with self.lock:
            self.current_turn = 'black' if self.current_turn == 'white' else 'white'

    def get_winner(self) -> list[str]:
        """
        Follwing the format of the GameStatus class, returns the winner of the game
        and the endgame condition that was reached.
        """
        if self.time_remaining['white'] == 0 :
            return [Winner.BLACK.name, EndgameCondition.TIMEOUT.name]
        elif self.time_remaining['black'] == 0 :
            return [Winner.WHITE.name, EndgameCondition.TIMEOUT.name]
        return [Winner.NONE.name, EndgameCondition.GAME_STILL_IN_PROGRESS.name]

    def get_time(self, player):
        """
        Returns the remaining seconds for the specified player in seconds.
        player = "white" or "black"
        """
        return self.time_remaining.get(player, None)
    
    def restart(self):
        """
        Resets the timer to the default settings and ensures no existing thread is running.
        After calling restart, call thread_start again because it resets the thread reference
        """
        with self.lock:
            self._game_over = True  # Stop any running timer
            if self.timer_thread is not None:
                self.timer_thread.join()  # Wait for the thread to finish
            self.time_remaining = {
                'white': self.time_limit,
                'black': self.time_limit
            }
            self.current_turn = 'white'
            self._game_over = False
            self.timer_thread = None  # Reset the thread reference

