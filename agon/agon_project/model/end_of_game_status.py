from enum import Enum, auto

class Winner(Enum):
    WHITE = 0
    BLACK = 1
    DRAW = 2
    NONE = 3

    def __eq__(self, value):
        if isinstance(value, Winner):
            return self.value == value.value
        return False

class EndgameCondition(Enum):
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

class EndOfGameStatus:
    def __init__(self, winner : Winner, condition : EndgameCondition) -> 'EndOfGameStatus':
        """"""
        self.winner = winner
        self.condition = condition

    def get_winner(self) -> Winner:
        return self.winner

    def get_endgame_condition(self) -> EndgameCondition:
        return self.condition

    def is_over(self) -> bool:
        return (self.winner != Winner.NONE
                and self.condition != EndgameCondition.GAME_STILL_IN_PROGRESS)

    def __eq__(self, value):
        if isinstance(value, EndOfGameStatus):
            return (self.winner == value.get_winner()
                    and self.condition == value.get_endgame_condition())
        return False
