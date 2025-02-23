from agon_project.model.Constants import COLS, MAX, MIN
class Position:
    def __init__(self, v1: int, v2: int = None):
        """
        Initialize a Position object.

        Parameters:
        v1 (int): If v2 is None, v1 should be an integer between MIN and MAX-1 inclusive.
                  If v2 is provided, v1 should be an integer representing the row.
        v2 (int, optional): An integer representing the column. Defaults to None.

        Raises:
        ValueError: If v1 is out of range when v2 is None, or if v1 or v2 exceed COLS.
        """
        self.row, self.col = (v1 // COLS, v1 % COLS) if v2 is None else (v1, v2)
        if v2 is None:
            if v1 >= MAX or v1 < MIN:
                raise ValueError(f"Value must be between {MIN} and {MAX - 1}, inclusive.")
        else:
            if v1 >= COLS or v2 >= COLS:
                if v1 >= COLS or v2 >= COLS:
                    raise ValueError(f"Values must be between 0 and {COLS - 1}, inclusive.")

    def to_int(self) -> int:
        return self.row * COLS + self.col
    
    def get_row(self) -> int:
        return self.row
    
    def get_col(self) -> int:
        return self.col
    
    def to_string(self) -> str:
        return f"{chr(self.row + 65)}{self.col}"
    
        