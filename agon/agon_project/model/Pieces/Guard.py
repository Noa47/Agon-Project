from agon_project.model.Pieces.Piece import Piece
from agon_project.model.Moves.Position import Position
class Guard (Piece):
    def __init__(self, pos, player, captured = False):
        super().__init__(pos, player, captured)
    
    def legal_moves(self) -> list[Position]:
        #TODO: Implement legal_moves for Guard
        raise NotImplementedError
        pass