from agon_project.model.Bitboard import Bitboard
from .Moves.Position import Position


class Board:
    def __init__(self, _queens_positions = None, _guards_positions = None):
        """
        Instantiates a new board with two list of two bitboards each.
        The first list contains the bitboards for each player's queen. The second list contains
        the bitboards for each player's guards.
        """
        if _queens_positions is None:
            _queens_positions = [[], []]
        if _guards_positions is None:
            _guards_positions = [[], []]

        white_queens = []
        for white_queens_pos in _queens_positions[0]:
            white_queens.append(white_queens_pos.to_int())

        black_queens = []
        for black_queens_pos in _queens_positions[1]:
            black_queens.append(black_queens_pos.to_int())

        self.queens = [Bitboard(white_queens), Bitboard(black_queens)]

        white_guards = []
        for white_guard_pos in _guards_positions[0]:
            white_guards.append(white_guard_pos.to_int())

        black_guards = []
        for black_guard_pos in _guards_positions[1]:
            black_guards.append(black_guard_pos.to_int())

        self.guards = [Bitboard(white_guards), Bitboard(black_guards)]

    def get_queen_position(self, color) -> Position:
        """
        Returns the Piece representing the player passed as argument's queen.
        """
        raise NotImplementedError

    def get_guards_positions(self, color) -> list[Position]:
        """
        Returns a list of Piece representing each guard on the board belonging
        to the player passed as argument.
        """
        raise NotImplementedError

    def get_captured_pieces_positions(self, color):
        """
        Returns a list of all captured pieces for the player passed as argument.
        """
        raise NotImplementedError


    def get_controlled_cells_positions(self, color) -> list[Position]:
        """
        Returns a list of all cells controlled by the player passed as argument.
        A controlled cell is a cell surrounded on two opposite sides by the player's pieces.
        """
        raise NotImplementedError

    def distance_from_center(self, pos) -> int:
        """
        Returns the distance between the current cell and the center of the board.
        """
        raise NotImplementedError

    def move_piece(self, move) -> None:
        """
        Apply a move to the bitboards.
        """
        raise NotImplementedError
