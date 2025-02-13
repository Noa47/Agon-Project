from Move import Move
class MoveHistory:
    def __init(self):
        self.moves = []
    
    def add_move(self, move: Move) -> None:
        self.moves.append(move)
    
    def pop_move(self) -> Move:
        return self.moves.pop()
    
    def peek_move(self) -> Move:
        return self.moves[-1]

    def get_moves(self) -> list[Move]:
        return self.moves