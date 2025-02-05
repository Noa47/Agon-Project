MAX = 127
MIN = 0
COLS = 11 # The size of our square bitboard. Also the size of the largest column
class Bitboard:
    """
    Abstracts the manipulation of bitboards
    """
    def __init__(self, value = 0):
        """
        Instanciate an empty bitboard object
        """
        self.bits = value

    def set_bit(self, index: int) -> None:
        """
        Sets the bit at index to 1. Index must be positive and < 127
        """
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 127 included")
        self.bits |= (1 << index)

    def set_bits_from_list(self, indexes: list[int]) -> None:
        """
        Sets the bits of the current bitboard object from a list of integers
        Assumes all elements of the index list is between 0 and 127 included
        Will be used to set up our board game based on a configuration file
        for instance : default game will have indexes = [1, 10, 40, 50]
        The bits in the given lits will be set and can be used to represent our pieces.
        """
        if  any (index < MIN or index > MAX for index in indexes):
            raise ValueError("Invalid bit index range given in argument. Range : 0 - 127")
        for index in indexes:
            self.bits |= (1 << index)

    def get_bit(self, index: int) -> int:
        """Returns the value of the bit at given index. 
        Assumes given value is in bounds of the board ( 0 - 127)"""
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 127 included")
        return (self.bits >> index) & 1

    def clear_bit(self, index: int) -> None:
        """
        Sets the bit at given index to 0
        """
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 127 included")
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
        return Bitboard( self.bits << index)
    
    def rshift_op(self, index : int) -> "Bitboard":
        "Rright shift bin op"
        return Bitboard( self.bits >> index)


    def dilation_e(self) -> "Bitboard":
        """
        Returns the result of expansion of on-bits to the east direction
        """
        return Bitboard(self.bits | (self.bits >> 1))
    
    def dilation_w(self) -> "Bitboard":
        """
        Returns the result of bit expansion to west direction
        """
        return Bitboard(self.bits | (self.bits) << 1)

    def dilation_n(self) -> "Bitboard":
        """
        Dilation to north
        """
        return Bitboard(self.bits | (self.bits >> COLS))
    
    def dilation_s(self) -> "Bitboard":
        """
        Dilation to south
        """
        return Bitboard(self.bits | (self.bits << COLS))
    
    def dilation_ne(self) -> "Bitboard":
        """
        Returns the result of bit expansion to north-east direction
        """
        return Bitboard(self.bits | (self.bits >> COLS + 1) ) # rightsfhit bc the coordinates are from top to bottom
    
    def dilation_sw(self) -> "Bitboard":
        """
        Returns the result of bit expansion to south-west direction
        """
        return Bitboard(self.bits | (self.bits << COLS - 1))
    
    def dilation_all_directions(self) -> "Bitboard":
        """
        Returns the result of bit expansion to all 6 directions of a hexagonal square
        """
        # It is the logical OR of the current bitboard + 6 directions.
        return Bitboard(self.bits | (self.bits >> 1) | (self.bits << 1) | (self.bits >> COLS) | (self.bits << COLS) | (self.bits >> (COLS + 1)) | (self.bits << (COLS - 1)))
    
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
        return bin(self.bits)
