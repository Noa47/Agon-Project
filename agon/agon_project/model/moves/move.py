"""
This module provides a representation of a piece move on a square game board.
"""
from agon_project.model.moves.position import Position

class Move:
    """
    An object representing a piece move on a board game.
    A move is defined by its starting position, and its target position.
    
    :param source: The starting position of the move
    :type source: :class:`agon_project.model.moves.position.Position`
    :param destination: The end position of the move
    :type destinatin: :class:`agon_project.model.moves.position.Position`
    """
    def __init__(self, source : Position, destination : Position):
        self.src = source
        self.dst = destination

    def get_src(self) -> Position:
        """
        Returns the source position of the Move.
        
        :return: The start position of the piece move
        :rtype: :class:`agon_project.model.moves.position.Position`
        """
        return self.src

    def get_dst(self) -> Position:
        """
        Returns the destination position of the Move.
        
        :return: The end position of the piece move
        :rtype: :class:`agon_project.model.moves.position.Position`
        """
        return self.dst

    def __str__(self) -> str:
        """
        Returns a Manoury representation of the move.
        A Manoury representation of a move is the concatenation of the ABA-Pro
        representations of the starting and end positions of a piece, separated by a '-'.
        Example: "b5-b6"
        
        :return: The Manoury representation of the move
        :rtype: str
        """
        rows = "abcdefghijk"

        return (rows[self.get_src().get_row()]          # Source row
                + str(self.get_src().get_col() + 1)     # Source col
                + "-"
                + rows[self.get_dst().get_row()]        # Dest row
                + str(self.get_dst().get_col() + 1))    # Dest col

    @staticmethod
    def from_string(move_string : str) -> 'Move':
        """
        Creates a Move from a string representation.
        The string must be two position values in ABA-Pro
        notation separated by a whitespace character.

        An ABA-Pro notation position consists of a letter, representing the row of the board cell,
        followed by a base-10 number, representig the column of the board cell.
        The letter must be in lowercase, and the resulting position must be within the bounds of
        the board.
        Example: "a1 b2"

        :param move_string: The ABA-Pro notation string representation of the move.
        :type move_string: str

        :raises IndexError: String doesn't have two positions separated by a whitespace character
        :raises ValueError: The ABA-Pro notation is incorrect, or out of the bounds of the board

        :return: The corresponding move representation.
        :rtype: :class:`agon_project.model.moves.position.Position`
        """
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
