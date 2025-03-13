from agon_project.model.moves.position import Position

class Move:
    """A class that represents a piece move on a board game.
    A move is defined by its starting position, and its target position."""
    def __init__(self, source : Position, destination : Position):
        self.src = source
        self.dst = destination

    def get_src(self) -> Position:
        """Returns the source position of the Move."""
        return self.src

    def get_dst(self) -> Position:
        """Returns the destination position of the Move."""
        return self.dst
