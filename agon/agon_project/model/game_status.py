"""
This module provides classes and enums to represent the status of a board game at
any given turn.
This status includes who is the winner of the game (if any), and what is the win condition
that was reached (if any).
"""
from enum import Enum, auto

class Winner(Enum):
    """An enumeration representing the winner of a board game at a given point."""
    WHITE = 0
    BLACK = 1
    DRAW = 2
    NONE = 3

    def __eq__(self, value):
        if isinstance(value, Winner):
            return self.value == value.value
        return False

    def __hash__(self):
        return hash(self.value)

class EndgameCondition(Enum):
    """An enumeration representing the win condition of a board game at a given point."""
    CONTROLLED_THRONE = auto()
    SURROUNDED_EMPTY_THRONE = auto()
    DRAWING_POSITION = auto()
    FORFEIT = auto()
    TIMEOUT = auto()
    GAME_STILL_IN_PROGRESS = auto()

    def __eq__(self, value):
        if isinstance(value, EndgameCondition):
            return self.value == value.value
        return False

    def __hash__(self):
        return hash(self.value)

class GameStatus:
    """
    A class representing the status of a board game at a given point.
    The status is composed of the current winner of the game (may be none), and the
    win condition that was reached (may be still in progress).
    Raises an error if incoherent or inconsistent arguments are provided (for example, winner being
    set as white, while the endgame condition states that the game is in progress).

    :param winner: The Winner of the game
    :type winner: :class:`agon_project.model.game_status.Winner`
    :param condition: The end of game condition that has been reached
    :type condition: :class:`agon_project.model.game_status.EndgameCondition`

    :raise ValueError: Inconsistent arguments have been provided
    """
    def __init__(self, winner : Winner, condition : EndgameCondition) -> 'GameStatus':
        """"""
        if (winner == Winner.NONE and condition != EndgameCondition.GAME_STILL_IN_PROGRESS
            or winner != Winner.NONE and condition == EndgameCondition.GAME_STILL_IN_PROGRESS):
            raise ValueError("Inconsistent arguments")
        if (winner == Winner.DRAW and condition != EndgameCondition.DRAWING_POSITION
            or winner != Winner.DRAW and condition == EndgameCondition.DRAWING_POSITION):
            raise ValueError("Inconsistent arguments")
        self.winner = winner
        self.condition = condition

    def get_winner(self) -> Winner:
        """
        Returns the winner of the game status
        
        :return: The current winner of the game
        :rtype: :class:`agon_project.model.game_status.Winner`
        """
        return self.winner

    def get_endgame_condition(self) -> EndgameCondition:
        """
        Returns the end of game condition of the game status
        
        :return: The current end of game condition of the game
        :rtype: :class:`agon_project.model.game_status.EndgameCondition`
        """
        return self.condition

    def is_over(self) -> bool:
        """
        Returns a boolean value representing whether the game status indicates the game is over
        or not.
        Returns True if the Winner is not NONE and the EndgameCondition is
        not GAME_STILL_IN_PROGRESS, returns False otherwise.
        
        :return: True if the game is over from this status, False otherwise
        :rtype: bool
        """
        return (self.winner != Winner.NONE
                and self.condition != EndgameCondition.GAME_STILL_IN_PROGRESS)

    def __eq__(self, value):
        if isinstance(value, GameStatus):
            return (self.winner == value.get_winner()
                    and self.condition == value.get_endgame_condition())
        return False

    def __hash__(self):
        return hash(self.winner, self.condition)
