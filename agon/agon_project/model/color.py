"""
This module provides an enumeration to represent the color of a piece on a game board
"""
from enum import Enum

class Color(Enum):
    """
    An enum that represents the color of the pieces on a board.
    Valid colors are WHITE and BLACK.
    """
    WHITE = 0
    BLACK = 1

    def opposite(self) -> 'Color':
        """
        Returns the opposite of this color (e.g.: White returns black, and vice-versa)

        :return: The opposite of this color
        :rtype: :class:`agon_project.model.color.Color`
        """
        if self == Color.WHITE:
            return Color.BLACK
        return Color.WHITE

    def __str__(self) -> str:
        """Returns the string code representation of the color
        (O for white, X for black)"""
        if self == Color.WHITE :
            return "O"
        return "X"
    
print(str(Color.WHITE))
