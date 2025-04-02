from enum import Enum

class Color(Enum):
    """An enum that represents the color of the pieces on a board.
    Valid colors are WHITE and BLACK."""
    WHITE = 0
    BLACK = 1

    def opposite(self):
        """Returns the opposite color of the argument
        (e.g.: White returns black, and vice-versa)"""
        if self == Color.WHITE:
            return Color.BLACK
        return Color.WHITE

    def to_string(self):
        """Returns the string code representation of the color
        (O for white, X for black)"""
        if self == Color.WHITE :
            return "O"
        return "X"
    
print(str(Color.WHITE))
