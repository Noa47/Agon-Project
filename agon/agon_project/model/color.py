from enum import Enum
class Color(Enum):
    WHITE = 0
    BLACK = 1

    def opposite(self):
        if self == Color.WHITE:
            return Color.BLACK
        return Color.WHITE