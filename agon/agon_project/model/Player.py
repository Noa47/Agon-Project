from agon_project.model.Bitboard import Bitboard
from agon_project.model.Moves import MoveHistory, Move, Position
from agon_project.model.Masks import *
from agon_project.model.Pieces import Piece, Guard, Queen

class Player:
    def __init__(self, guards : list[int] , queen : list[int], moves : MoveHistory = [] ):
        self.guards = Bitboard(guards)
        self.queen = Bitboard(queen)
        self.moves = moves
        self.current_piece = None
    
    def get_pieces(self) -> list[Piece.Piece]:
        """
        Returns all the pieces of the player
        """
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
        Is the source of the move valid ? : 
            - Is there a piece at the source position ?
            - Is there another piece that is forced to move first? 
        Check the destination of the move :
            - Is the destination position of the move inside the piece's legal moves ?
        """
        return self.check_src_position(Move.get_src()) and self.check_dst_position(Move.get_dst())
        

    def check_dst_position(self, pos : Position) -> bool:
        """
        Check if the destination position is valid
        Assumes the Position is in bounds of the board AND in the playable
        Requires the dst position to be an empty cell
        Requires the dst position to be in the legal moves of the piece
        """
        pass

    def check_src_position(self, pos : Position) -> bool:
        """
        Check if the source position is valid
        """
        # Is the position 
        pass

    def move_piece_to_dst_position(self, piece : Piece, move : Move) -> None:
        """
        Moves a piece to a new position
        Assumes the destination position is valid (legal)
        Updates the corresponding bitboards too
        """
        if isinstance(piece, Queen):
            self.queen.clear_bit(piece.get_position().to_int())
            self.queen.set_bit(move.get_dst().to_int())
        elif isinstance(piece, Guard):
            self.guards.clear_bit(piece.get_position().to_int())
            self.guards.set_bit(move.get_dst().to_int())
