from Bitboard import Bitboard
from Moves.MoveHistory import MoveHistory
from Moves.Move import Move
from Moves.Position import Position
from Pieces.Piece import Piece
from Pieces.Queen import Queen
from Pieces.Guard import Guard


class Player:
    def __init__(self, _guards : Bitboard , _queen : Bitboard, _moves : MoveHistory = [] ):
        """
        Instanciates a player with an empty move hisotry by default
        """
        self.guards = _guards
        self.queen = _queen
        self.moves = _moves
        self.moves = _moves

    def update_bitboards_from_move(self, piece : Piece, move : Move) -> None:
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

    def add_move_to_history(move : Move) -> None: 
        """
        Pushes the move that was used to update the player's bitboard to move history stack.
        """
        raise NotImplementedError
    
    def get_move_history(self) -> MoveHistory:
        return self.moves
    
    def get_controlled_cells(self) -> list[Position]:
        """
        Calculates from the bitboards of guards & queen, the cells controlled by the player
        A controlled cell is a cell that is placed in between two pieces of the same color.
        Used to calculate enemey captured pieces.
        """
        raise NotImplementedError

    def get_piece_at(self, pos : Position) -> Piece:
        """
        Returns the piece at a given position, if it exists
        """
        if self.guards.get_bit(pos.to_int()):
            return Piece(pos, self, False)
        elif self.queen.get_bit(pos.to_int()):
            return Queen(pos, self, False)
        else :
            return None
            
    def get_legal_moves(captured_pieces : list[Piece]) -> list[Move]:
        """
        From the list of captured pieces, returns the possibles moves that can be played
        If there is a captured piece, the legals moves has to be from the cells which the piece is one
        Else, any piece can be moved according to the current state of the board
        """
        raise NotImplementedError

    def has_won(self) -> bool:
        """
        nah, i'd win
        """
        raise NotImplementedError