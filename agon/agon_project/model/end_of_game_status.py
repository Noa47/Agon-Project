from enum import Enum, auto

class Winner(Enum):
    WHITE = 0
    BLACK = 1
    DRAW = 2
    NONE = 3

class EndgameCondition(Enum):
    CONTROLLED_THRONE = auto()
    SURROUNDED_EMPTY_THRONE = auto()
    DRAWING_POSITION = auto()
    FORFEIT = auto()
    TIMEOUT = auto()
    GAME_STILL_IN_PROGRESS = auto()

class EndOfGameStatus:
    def __init__(self, winner : Winner, condition : EndgameCondition) -> 'EndOfGameStatus':
        """"""
        self.winner = winner
        self.condition = condition
    
    def get_winner(self) -> Winner:
        return self.winner
    
    def get_endgame_condition(self) -> EndgameCondition:
        return self.condition
