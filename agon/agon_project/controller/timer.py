import time
import threading
SECONDS = 60
class Timer:
    """
    This class serves as as a countdown mechanism for the blitz mode of our Agon game.
    Call start_timer_thread to begin the default countdown (starting with white first)
    Calling change_turn will pause the current player's clock and the other's player clock will start
    The clock ticks until it reaches 0
    The countdown is run on a separate thread. 
    """
    def __init__(self, time_per_player_seconds=600):
        """
        Constructor takes the amount of seconds as an argument for the coundown of both players clocks
        """
        self.time_limit = time_per_player_seconds
        self.time_remaining = {
            'white': time_per_player_seconds,
            'black': time_per_player_seconds
        }
        self.current_turn = 'white'
        self.game_over = False
        self.lock = threading.Lock()  # Add a lock for thread safety
        self.timer_thread = None  # Track the timer thread

    def __start_timer(self):
        """
        When called, it will start the timer's countdown of the current player until it reaches 0.
        Every second the remaining time of the current player is reduced.
        """
        while not self.game_over and self.time_remaining[self.current_turn] > 0:
            with self.lock:
                self.time_remaining[self.current_turn] -= 1
            time.sleep(1)
        self.game_over = True
        self.timer_thread = None  # Reset the thread reference when done
        return

    def start_timer_thread(self):
        """
        Starts the timer in a separate thread if no thread is already running.
        """
        with self.lock:
            if self.timer_thread is None or not self.timer_thread.is_alive():
                self.timer_thread = threading.Thread(target=self.__start_timer)
                self.timer_thread.setDaemon(True)  # Allows the thread to exit when the program exits
                self.timer_thread.start()
            else:
                print("Timer is already running.")

    def display_time(self):
        """
        Displays the remaining time for both players in minutes and seconds.
        """
        white_minutes, white_seconds = divmod(self.time_remaining['white'], 60)
        black_minutes, black_seconds = divmod(self.time_remaining['black'], 60)
        print(f"White: {white_minutes}m {white_seconds}s | Black: {black_minutes}m {black_seconds}s")
    
    def switch_turn(self):
        """
        Switches the turn to the other player.
        """
        with self.lock:
            self.current_turn = 'black' if self.current_turn == 'white' else 'white'

    def return_winner(self) -> str:
        """
        Returns the string of the players who won because opponent ran out of time
        If no timer has ran out yet, returns None
        """
        if self.time_remaining['white'] == 0 :
            return 'black'
        elif self.time_remaining['black'] == 0 :
            return 'white'
        return None

    def get_time(self, player):
        """
        Returns the remaining time for the specified player in seconds.
        player = "white" or "black"
        """
        return self.time_remaining.get(player, None)
    
    def restart(self):
        """
        Resets the timer to the default settings and ensures no existing thread is running.
        """
        with self.lock:
            self.game_over = True  # Stop any running timer
            if self.timer_thread is not None and self.timer_thread.is_alive():
                self.timer_thread.join()  # Wait for the thread to finish
            self.time_remaining = {
                'white': self.time_limit,
                'black': self.time_limit
            }
            self.current_turn = 'white'
            self.game_over = False
            self.timer_thread = None  # Reset the thread reference

