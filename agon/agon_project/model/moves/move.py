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

    def to_string(self) -> str:
        """Returns the string representation of the Move."""
        rows = "abcdefghijk"

        return (rows[self.get_src().get_row()]          # Source row
                + str(self.get_src().get_col() + 1)     # Source col
                + "-"
                + rows[self.get_dst().get_row()]        # Dest row
                + str(self.get_dst().get_col() + 1))    # Dest col

    @staticmethod
    def from_string(move_string : str) -> 'Move':
        """Creates a Move from a string representation."""
        # move is form "a1 a10"

        split_string = move_string.split()
        src_str, dst_str = split_string[0], split_string[1]

        # Convert letter to number using ord
        src_row = ord(src_str[0]) - ord('a')
        src_col = int(src_str[1:]) - 1

        dst_row = ord(dst_str[0]) - ord('a')
        dst_col = int(dst_str[1:]) - 1

        src = Position(src_row, src_col)
        dst = Position(dst_row, dst_col)
        return Move(src, dst)
