"""This module provides a simple timer for the blitz (timed) version of the
GameModel of the Agon game"""
import time
from agon_project.model.game_status import EndgameCondition, Winner
class Timer:
    """
    This class serves as as a countdown mechanism for the blitz mode of our Agon game.
    Call start_timer_thread to begin the default countdown (starting with white first)
    Calling change_turn will pause the current player's clock and
    the other's player clock will start
    The clock ticks until it reaches 0
    """
    def __init__(self, seconds : float = 600, turn = 'white'):
        """
        Constructor takes the amount of seconds as an argument for
        the coundown of both players clocks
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
        self.last_action_time = None

    def start_timer(self):
        """
        Updates the current time to the current time
        """
        self.last_action_time = time.time()

    def is_game_over(self):
        """
        Returns true if one of the two players time has reached 0
        """
        if self.time_remaining['white'] <= 0 or self.time_remaining['black'] <= 0:
            return True
        return False

    def switch_turn(self) -> None:
        """
        Subtract the time that was spent for to make the move, then Change the player
        """
        self.time_remaining[self.current_turn] -= round(time.time() - self.last_action_time, 1)
        self.current_turn = 'black' if self.current_turn == 'white' else 'white'
        self.last_action_time = time.time()

    def get_winner(self) -> list[str]:
        """
        :return: A list containing the winner and the endgame condition
        :rtype: list[str]
        """
        if self.time_remaining['white'] <= 0 :
            return [Winner.BLACK.name, EndgameCondition.TIMEOUT.name]
        if self.time_remaining['black'] <= 0 :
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
        self.time_remaining = {
            'white': self.time_limit,
            'black': self.time_limit
        }
        self.current_turn = 'white'
        self.last_action_time = time.time()
