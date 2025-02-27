from agon_project.model.moves.position import Position
class Move:
    def __init__(self, source : Position, destination : Position):
        self.src = source
        self.dst = destination

    def get_src(self) -> Position:
        return self.src
        
    def get_dst(self) -> Position:
        return self.dst
    
