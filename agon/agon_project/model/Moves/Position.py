from agon_project.model.Constants import COLS, MIN, MAX

class Position:
    def __init__(self, _row : int, _col : int):
        if _row >= COLS or _col >= COLS or _row < MIN or _col < MIN:
            raise ValueError("Cannot give args that exceed the max size of the board")
        self.row = _row
        self.col = _col

    @classmethod
    def from_int(cls, value : int):
        """
        Returns a Position object from an integer value
        """
        if value >= MAX or value < MIN:
            raise ValueError("Given argument must be in range 0-120 included")
        return Position(value // COLS, value % COLS)

    def to_int(self) -> int:
        return self.row * COLS + self.col

    def get_row(self) -> int:
        return self.row

    def get_col(self) -> int:
        return self.col

    def __eq__(self, value):
        if isinstance(value, Position):
            return self.col == value.col and self.row == value.row
        return False

    def __lt__(self, value):
        return self.to_int() < value.to_int()
