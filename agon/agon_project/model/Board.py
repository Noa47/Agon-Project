from Pieces.Piece import Piece
from Moves.Move import Move, Position
from Bitboard import Bitboard

class Board:
    def __init__(self, _queens_bb : Bitboard [2], _guards_bb : Bitboard [2]):
        """
        Instantiates a new board with two list of two bitboards each.
        The first list contains the bitboards for each player's queen. The second list contains
        the bitboards for each player's guards.
        """
        self.queens_bitboards = _queens_bb
        self.guards_bitboards = _guards_bb

    def get_queen_position(self, color) -> Piece:
        """
        Returns the Piece representing the player passed as argument's queen.
        """
        raise NotImplementedError
    
    def get_guards_positions(self, color) -> list[Piece]:
        """
        Returns a list of Piece representing each guard on the board belonging to the player passed as argument.
        """
        raise NotImplementedError
    
    def get_captured_pieces_positions(self, color) -> list[Piece]:
        """
        Returns a list of all captured pieces for the player passed as argument.
        """
        raise NotImplementedError
        

    def get_controlled_cells_positions(self, color) -> list[Position]:
        """
        Returns a list of all cells controlled by the player passed as argument.
        A controlled cell is a cell surrounded on two opposite sides by the player's pieces.
        """
        raise NotImplementedError

    def distance_from_center(self, pos) -> int:
        """
        Returns the distance between the current cell and the center of the board.
        """
        raise NotImplementedError
    
    def move_piece(self, move : Move) -> None:
        """
        Apply a move to the bitboards.
        """
        raise NotImplementedError