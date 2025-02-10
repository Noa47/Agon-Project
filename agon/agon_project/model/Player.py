from agon_project.model.Bitboard import Bitboard
from agon_project.model.Moves import MoveHistory, Move, Position
from agon_project.model.Masks import *
from agon_project.model.Pieces import Piece, Guard, Queen

class Player:
    def __init__(self, guards : list[int] , queen : list[int], moves : MoveHistory = [] ):
        self.guards = Bitboard(guards)
        self.queen = Bitboard(queen)
        self.moves = moves
    
    def get_guards(self) -> list[Guard.Guard]:
        pass

    def get_queen(self) -> Queen.Queen:
        pass

    def get_move_history(self) -> MoveHistory:
        return self.moves
    
    def get_controlled_cells(self) -> list[Position.Position]:
        return [Position(0)]

    def piece_at(self, pos : Position) -> Piece.Piece:
        """
        Returns the piece at a given position, if it exists
        """
        if self.guards.get_bit(pos.to_int()):
            return Piece(pos, self, False)
        elif self.queen.get_bit(pos.to_int()):
            return Queen(pos, self, False)
        else :
            return None
        
    def check_move(self, piece, Move) -> bool:
        """
        Check if a move is legal
        """
        pass

    def check_dst_position(self, pos : Position) -> bool:
        """
        Check if the destination position is valid
        """
        pass

    def check_src_position(self, pos : Position) -> bool:
        """
        Check if the source position is valid
        """
        # Is the position 

    def move_piece_to_dst_position(self, piece : Piece, pos : Position) -> None:
        """
        Moves a piece to a new position
        Updates the corresponding bitboards too
        """
        piece.set_position(pos)
        if isinstance(piece, Queen):
            self.queen.clear_bit(piece.get_position().to_int())
            self.queen.set_bit(pos.to_int())
        elif isinstance(piece, Guard):
            self.guards.clear_bit(piece.get_position().to_int())
            self.guards.set_bit(pos.to_int())
