from Bitboard import COLS

class Position:
    def __init__(self, x : int, y : int):
        self.row = x
        self.col = y

    def to_int(self) -> int:
        return self.row * COLS + self.col
    
    def get_row(self) -> int:
        return self.row
    
    def get_col(self) -> int:
        return self.col