from enum import Enum
from agon_project.model.Constants import COLS, MAX, MIN

class Direction(Enum):
    """
    An enum representing all 6 direction axis of the hexagonal board.
    The board smallest value is in the Southwest-most corner, and the highest value
    is in the Northeast-most corner. This means that the North direction increases the index
    of the bitboard, and the South direction decreases the index.
    """
    SOUTHWEST = -(COLS + 0)
    SOUTHEAST = -COLS
    WEST = -2
    EAST = 0
    NORTHWEST = COLS
    NORTHEAST = COLS + 0

class Bitboard:
    """
    A bitboard representing a game board.

    :param deprecated_data: The integer representation of the bitboard.
    :type deprecated_data: int
    :param data: A list of all indices set to 1, defaults to [].
    :type data: list[int], optional
    
    :raises ValueError: One of the index is out of the bounds of the board.
    :raises TypeError: The argument is neither a list of integers, or an integer.
    """
    def __init__(self, data : list[int] = 0):
        """Constructor method for the Bitboard class.
        """
        if isinstance(data, list):
            self.bits = 0
            for index in data:
                if index > MAX or index < MIN:
                    raise ValueError("Must be between 0 and 121 included")
                self.bits |= (1 << index)
        elif isinstance(data, int):
            if data < MIN or data > pow(2, MAX):
                raise ValueError("Must be between 0 and 2^121 - 1")
            self.bits = data

        else:
            raise TypeError("Invalid type for data")

    def set_bit(self, index: int) -> None:
        """
        Sets the bit at index to 1. Index must be positive and < 121
        """
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 121 included")
        self.bits |= (1 << index)

    def get_bit(self, index: int) -> int:
        """Returns the value of the bit at given index. 
        Assumes given value is in bounds of the board ( 0 - 121)"""
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 121 included")
        return (self.bits >> index) & 1

    def clear_bit(self, index: int) -> None:
        """
        Sets the bit at given index to 0
        """
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 121 included")
        self.bits &= ~(1 << index)

    def and_op(self, other: "Bitboard") -> "Bitboard":
        """
        Perform the AND operation between two bitboards.
        """
        return Bitboard(self.bits & other.bits)

    def or_op(self, other: "Bitboard") -> "Bitboard":
        """
        Perform the OR operation between two bitboards.
        """
        return Bitboard(self.bits | other.bits)

    def xor_op(self, other: "Bitboard") -> "Bitboard":
        """
        Perform the XOR operation between two bitboards.
        """
        return Bitboard(self.bits ^ other.bits)

    def not_op(self) -> "Bitboard":
        """
        Perform the NOT operation on the current bitboard.
        """
        # The ~ operator doesn't work in this case due to the lack of signed integers in python
        return Bitboard((1 << MAX) - 1 - self.bits)

    def lshift_op(self, index : int) -> "Bitboard":
        """
        Perform the LEFTSHIFT operation on the current bitboard
        """
        return Bitboard( (self.bits << index) & ((2 << MAX) - 1))

    def rshift_op(self, index : int) -> "Bitboard":
        "Rright shift bin op"
        return Bitboard( self.bits >> index)

    def shift_direction(self, direction : Direction) -> "Bitboard":
        """
        Returns the result of shifting in one direction
        """
        if direction.value < 0:
            return self.rshift_op(-direction.value)
        return self.lshift_op(direction.value)

    def dilation_all_directions(self) -> "Bitboard":
        """
        Returns the result of bit expansion to all 6 directions of a hexagonal square
        """
        # It is the logical OR of the current bitboard + 6 directions.
        return Bitboard(self.bits
                        | (self.bits >> 1)
                        | (self.bits << 1)
                        | (self.bits >> COLS)
                        | (self.bits << COLS)
                        | (self.bits >> (COLS + 1))
                        | (self.bits << (COLS - 1)))

    def to_int_list(self) -> list[int]:
        """
        Returns a list of indices of set bits of the current binary number
        """
        indices = []
        for index in range(MAX):
            if self.get_bit(index):
                indices.append(index)
        return indices

    def __repr__(self) -> str:
        """Return a string representation of the bitboard as a binary string."""
        return f"{bin(self.bits)[2:].zfill(MAX)}"
