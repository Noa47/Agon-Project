from agon_project.model.Constants import NUM_COLUMNS

class Position:
    def __init__(self, _row : int, _col : int):
        self.row = _row
        self.col = _col

    @classmethod
    def from_int(cls, value : int):
        """
        Returns a Position object from an integer value
        """
        return Position(value // NUM_COLUMNS, value % NUM_COLUMNS)

    def to_int(self) -> int:
        return self.row * NUM_COLUMNS + self.col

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
