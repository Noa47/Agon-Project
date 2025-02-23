from enum import Enum

MAX = 121
MIN = 0
COLS = 11 # The size of our square bitboard. Also the size of the largest column

class Direction(Enum):
    """
    Represents all 6 possible different movement directions for our hexagonal board
    """
    SOUTHWEST = -(COLS + 1)
    SOUTHEAST = -COLS
    WEST = -1
    EAST = 1
    NORTHWEST = COLS
    NORTHEAST = COLS + 1

class Bitboard:
    """
    Abstracts the manipulation of bitboards
    """
    def __init__(self, data : list[int] = 0):
        """
        Instanciate an empty bitboard object by default.
        Creates a bitboard with the bits at the given indices set to 1.
        Takes a list of integers as input
        Ensures that the indices are within the bounds of the board (0 - 121)
        @Deprecated : The base10 parameter is used to create a bitboard from a base 10 number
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

    def dilation(self, direction : Direction) -> "Bitboard":
        """
        Returns the result of bit expansion to one direction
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
