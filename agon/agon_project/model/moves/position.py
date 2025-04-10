"""
This module provides a two dimensional representation of a position
on a square game board.
"""
from agon_project.constants import COLS, MIN, MAX

class Position:
    """
    An object representing a 2D coordinates position on a square board.
    Both the row and the column index value must be between 0 and COLS (excluded).
    The position on an hexagonal board, like in the game of Agon,
    can be infered from this object.
    
    :param row: The row index of the board position
    :type row: int
    :param col: The column index of the board position
    :type col: int
    
    :raises ValueError: At least one of the index is out of the bounds of the board
    """
    def __init__(self, row : int, col : int):
        if row >= COLS or col >= COLS or row < MIN or col < MIN:
            raise ValueError("Cannot give args that exceed the max size of the board")
        self.row = row
        self.col = col

    @classmethod
    def from_int(cls, value : int) -> 'Position':
        """
        Returns a Position object from a single row-major integer value representation.
        This position must be between 0 and COLS*COLS (excluded)

        :param value: The one-dimensional index row-major representation
        :type value: int

        :raises ValueError: The index is out of the bounds of the board

        :return: The 2D position of the value passed as parameter
        :rtype: :class:`agon_project.model.moves.position.Position`
        """
        if value >= MAX or value < MIN:
            raise ValueError("Given argument must be in range 0-120 included")
        return Position(value // COLS, value % COLS)

    def to_int(self) -> int:
        """
        Returns the integer representation of the position in a row-major ordering

        :return: The row-major representation of the position
        :rtype: int
        """
        return self.row * COLS + self.col

    def get_row(self) -> int:
        """
        Returns the row index of the position, between 0 and COLS (excluded)
        
        :return: Row index
        :rtype: int
        """
        return self.row

    def get_col(self) -> int:
        """
        Returns the column index of the position, between 0 and COLS (excluded)
        
        :return: Column index
        :rtype: int
        """
        return self.col

    def __eq__(self, value) -> bool:
        if isinstance(value, Position):
            return self.col == value.col and self.row == value.row
        return False

    def __lt__(self, value: 'Position') -> bool:
        if isinstance(value, Position):
            return self.to_int() < value.to_int()
        raise TypeError("'<' not supported between instances of"
                        + f"'{self.__class__.__name__}' and '{value.__class__.__name__}'")

    def __hash__(self) -> int:
        return hash(self.row, self.col)
