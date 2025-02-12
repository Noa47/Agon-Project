from agon_project.model.Moves.Position import Position
from agon_project.model.Players.Player import Player

class Piece:
    def __init__(self, pos : Position, player : Player, captured : bool = False):
        self.pos = pos
        self.player = player
        self.captured = captured
    
    def get_position(self) -> Position:
        return self.pos
    
    def get_player(self) -> Player:
        return self.player
    
    def get_captured(self) -> bool:
        return self.captured
    
    def set_captured(self, captured : bool):
        self.captured = captured
    
    def legal_destinations(self) -> list[Position]:
        """
        From it's source position & the captured flag & the piece type, calculates the legal positions that the piece can go to.
        The subclasses piece and queen have to override this 
        """
        raise NotImplementedError