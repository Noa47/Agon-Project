MAX = 127
MIN = 0

class Bitboard:
    """
    Abstracts the manipulation of bitboards
    """
    def __init__(self):
        """
        Instanciate an empty bitboard object
        """
        self.bits = 0

    def set_bit(self, index: int) -> None:
        """
        Sets the bit at index to 1. Index must be positive and < 127
        """
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 127 included")
        self.bits |= (1 << index)

    def set_bits_from_list(self, indexes: list) -> None:
        """
        Sets the bits of the current bitboard object from a list of integers
        Assumes all elements of the index list is between 0 and 127 included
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
        return Bitboard(~self.bits)

    def lshift_op(self, index : int) -> "Bitboard":
        """
        Perform the LEFTSHIFT operation on the current bitboard
        """
        return Bitboard( self.bits << index)
    
    def rshift_op(self, index : int) -> "Bitboard":
        "Rright shift bin op"
        return Bitboard( self.bits >> index)
    
    def __repr__(self) -> str:
        """Return a string representation of the bitboard as a binary string."""
        return bin(self.bits)
