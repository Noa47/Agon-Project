from ..Bitboard import COLS

class Position:
    def __init__(self, _row : int, _col : int):
        self.row = _row
        self.col = _col

    def to_int(self) -> int:
        return self.row * COLS + self.col
    
    def get_row(self) -> int:
        return self.row
    
    def get_col(self) -> int:
        return self.col