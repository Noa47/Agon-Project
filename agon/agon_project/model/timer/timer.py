import time
import threading
SECONDS = 60
class Timer:
    def __init__(self, time_per_player_minutes=10):
        self.time_remaining = {
            'white': time_per_player_minutes * 60,
            'black': time_per_player_minutes * 60
        }
        self.current_turn = 'white'
        self.game_over = False
        self.lock = threading.Lock()  # Add a lock for thread safety
    

    def start_timer(self):
        """
        When called, it will start the timer's countdown of the current player until it reaches 0.
        Every second the remaining time of the current player is reduced
        Has to be called from a thread to keep running in the background
        """
        while self.time_remaining[self.current_turn] >= 0 :
            self.time_remaining[self.current_turn] -= 1
            time.sleep(1)
        print("times up !")

        print(self.return_loser() + "lost")

    def start_timer_thread(self):
        """
        Starts the timer in a separate thread.
        """
        timer_thread = threading.Thread(target=self.start_timer)
        timer_thread.start()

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

    def return_loser(self):
        """
        Returns the string of the players whose time ran out
        If called before the game is over, returns None
        """
        if self.time_remaining['white'] == 0 :
            return 'white'
        elif self.time_remaining['black'] == 0 :
            return 'black'
        return None

    def get_time(self, player):
        """
        Returns the remaining time for the specified player in seconds.
        """
        return self.time_remaining.get(player, None)