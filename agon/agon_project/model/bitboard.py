"""
This module provides a compact and efficient storage of a square game board,
as well as an enumeration of directions to manipulate it as if it was hexagonal.
"""
from enum import Enum
from agon_project.constants import COLS, MAX, MIN


class Direction(Enum):
    """
    An enum representing all 6 direction axis of the hexagonal board.
    The board smallest value is in the Southwest-most corner, and the highest value
    is in the Northeast-most corner. This means that the North and East directions increase
    a given index of the bitboard, and the South and West directions decrease the index.
    """
    SOUTHWEST = -(COLS + 1)
    SOUTHEAST = -COLS
    WEST = -1
    EAST = 1
    NORTHWEST = COLS
    NORTHEAST = COLS + 1

class Bitboard:
    """
    A bitboard representing a game board. The value of the bit at each index is either 0 or 1.
    A value of 0 represents an empty board cell.
    A value of 1 represents a non-empty board cell (occupied by a piece, for example).

    :param deprecated_data: The integer representation of the bitboard.
    :type deprecated_data: int
    :param data: A list of all indices set to 1, defaults to [].
    :type data: list[int], optional
    
    :raises ValueError: One of the index is out of the bounds of the board.
    :raises TypeError: The argument is neither a list of integers, or an integer.
    """
    def __init__(self, data : list[int] = 0):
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
        Sets the bit at index to 1.
        The index must be positive and less than 121.
        Doesn't change the bitboard if the bit is already 1.

        :param index: The index of the bitboard cell to set to 1
        :type index: int

        :raise ValueError: The index is out of the bounds of the bitboard
        """
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 121 included")
        self.bits |= (1 << index)

    def get_bit(self, index: int) -> int:
        """
        Returns the value of the bit at given index. 
        The index must be positive and less than 121.
        
        :param index: The index of a bitboard cell
        :type index: int

        :raise ValueError: The index is out of the bounds of the bitboard

        :return: The value of the bitboard at the index.
            This value is either 0 or 1
        :rtype: int
        """
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 121 included")
        return (self.bits >> index) & 1

    def clear_bit(self, index: int) -> None:
        """
        Sets the bit at given index to 0.
        The index must be positive and less than 121.
        Doesn't change the bitboard if the bit is already 0.

        :param index: The index of the bitboard cell to set to 1
        :type index: int

        :raise ValueError: The index is out of the bounds of the bitboard
        """
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 121 included")
        self.bits &= ~(1 << index)

    def and_op(self, other: "Bitboard") -> "Bitboard":
        """
        Performs an intersection between this bitboard and the bitboard passed as argument.
        The intersection of two bitboards is the bitwise AND between each bit of both bitboards,
        that is the bits that are in both bitboards.
        Neither the original bitboard or the one passed as argument are modified.

        :param other: The bitboard to perform the intersection with
        :type other: :class:`agon_project.model.bitboard.Bitboard`

        :return: The bitboard containing the intersection
        :rtype: :class:`agon_project.model.bitboard.Bitboard`
        """
        return Bitboard(self.bits & other.bits)

    def or_op(self, other: "Bitboard") -> "Bitboard":
        """
        Performs an union between this bitboard and the bitboard passed as argument.
        The union of two bitboards is the bitwise OR between each bit of both bitboards,
        that is the bits that are in either bitboards.
        Neither the original bitboard or the one passed as argument are modified.

        :param other: The bitboard to perform the union with
        :type other: :class:`agon_project.model.bitboard.Bitboard`

        :return: The bitboard containing the union
        :rtype: :class:`agon_project.model.bitboard.Bitboard`
        """
        return Bitboard(self.bits | other.bits)

    def xor_op(self, other: "Bitboard") -> "Bitboard":
        """
        Performs an XOR operation between this bitboard and the bitboard passed as argument.
        The XOR operation of two bitboards is the bitwise XOR between each bit of both bitboards,
        that is the bits that are in either bitboards, but not both at the same time.
        Neither the original bitboard or the one passed as argument are modified.

        :param other: The bitboard to perform the union with
        :type other: :class:`agon_project.model.bitboard.Bitboard`

        :return: The bitboard containing the XOR operation
        :rtype: :class:`agon_project.model.bitboard.Bitboard`
        """
        return Bitboard(self.bits ^ other.bits)

    def not_op(self) -> "Bitboard":
        """
        Performs the complement of this bitboard.
        The complement of a bitboard is defined as flipping every bit of this bitboard.
        This bitboard is not modified by the operation.

        :return: The bitboard containing the complement
        :rtype: :class:`agon_project.model.bitboard.Bitboard`
        """
        # The ~ operator doesn't work in this case due to the lack of signed integers in python
        return Bitboard((1 << MAX) - 1 - self.bits)

    def lshift_op(self, shifts : int) -> "Bitboard":
        """
        Shifts every bit of this bitboard to the left by 'shifts'.
        On-bits that would be outside of the bitboard after this operation
        are lost.
        This bitboard is not modified by the operation.

        :param shifts: The number of shifts to the left
        :type shifts: int
        
        :return: The bitboard containing the leftshift result
        :rtype: :class:`agon_project.model.bitboard.Bitboard`
        """
        return Bitboard( ((self.bits << shifts) & ((1 << MAX) - 1)))

    def rshift_op(self, shifts : int) -> "Bitboard":
        """
        Shifts every bit of this bitboard to the right by 'shifts'.
        On-bits that would be outside of the bitboard after this operation
        are lost.
        This bitboard is not modified by the operation.

        :param shifts: The number of shifts to the right
        :type shifts: int
        
        :return: The bitboard containing the rightshift result
        :rtype: :class:`agon_project.model.bitboard.Bitboard`
        """
        return Bitboard( self.bits >> shifts)

    def shift_direction(self, direction : Direction) -> "Bitboard":
        """
        Shifts every bit of this bitboard in the given direction.
        If the direction is negative, a righshift is applied. Otherwise, a leftshift
        is applied.
        On-bits that would be outside of the bitboard after this operation
        are lost.
        This bitboard is not modified by the operation.

        :param direction: The hexagonal direction to shift
        :type direction: :class:`agon_project.model.bitboard.Direction`
        
        :return: The bitboard containing the rightshift result
        :rtype: :class:`agon_project.model.bitboard.Bitboard`
        """
        if direction.value < 0:
            return self.rshift_op(-direction.value)
        return self.lshift_op(direction.value)

    def dilation_all_directions(self) -> "Bitboard":
        """
        Returns the result of bit expansion of the bitboard to all 6 hexagonal directions.
        The dilation is the union of the current bitboard, and the current bitboard shifted in
        each direction.
        On-bits that would be outside of the bitboard after this operation
        are lost.
        This bitboard is not modified by the operation.

        :return: The bitboard containing the dilation
        :rtype: :class:`agon_project.model.bitboard.Bitboard`
        """
        # It is the logical OR of the current bitboard + 6 directions.
        return Bitboard(self.bits
                        | (self.bits >> 1)
                        | (self.bits << 1)
                        | (self.bits >> COLS)
                        | (self.bits << COLS)
                        | (self.bits >> (COLS + 1))
                        | (self.bits << (COLS + 1)))

    def to_int_list(self) -> list[int]:
        """
        Returns a list of every index of set bits inside the bitboard.

        :return: The list of every on-bit
        :rtype: list[int]
        """
        indices = []
        for index in range(MAX):
            if self.get_bit(index):
                indices.append(index)
        return indices
